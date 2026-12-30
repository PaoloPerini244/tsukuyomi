"""Lo que Claude puede hacer sin preguntar: una lista de lo permitido, no una de lo prohibido.
Correr: python tests/test_permissions.py
"""
import _path  # noqa: F401  va primero: encuentra la app
import os, tempfile
import automation, channels, config, sessions

ROOT = os.path.realpath(tempfile.mkdtemp(prefix="tk_perm_"))
config.SKILLS, config.VIDEOS, automation.MODES_FILE = (os.path.join(ROOT, n) for n in ("skills", "videos", "modes.json"))
CH = {"id": "demo", "name": "Demo", "layout": "generic", "skill": "demo-video", "cwd": os.path.join(config.VIDEOS, "demo")}
ENGINE = os.path.join(CH["cwd"], "_engine")
os.makedirs(ENGINE); os.makedirs(os.path.join(config.SKILLS, "demo-video"))
with open(os.path.join(ENGINE, "make.py"), "w", encoding="utf-8") as f: f.write("x = 1\n")
CH["commands"] = {"frame": "python _engine/make.py frame {ep} {t}", "final": "python _engine/make.py final {ep}"}
config.CHANNELS[:] = [CH]; config.CH.clear(); config.CH["demo"] = CH
assert set(channels.commands(CH)) == {"frame", "final"}


def talk(ep="fox"):
    s = sessions.Claude(CH, ep); s.sent = []
    s._send, s.emit = s.sent.append, lambda **k: None
    return s


def allowed(tool, ep="fox", **inp):
    s = talk(ep); s.pending = {"r": inp}
    return s._auto_perm("r", tool, inp)


here = lambda *p: os.path.join(CH["cwd"], *p)
bash = lambda command, ep="fox", **k: allowed("Bash", ep, command=command, **k)

# modo Revisión: es el de fábrica, y ahí todo espera al usuario
assert automation.mode_get("demo")["mode"] == "review"
assert not allowed("Read", file_path=here("fox", "a.txt")) and not bash("python _engine/make.py final fox")

for mode in ("mixed", "auto"):
    automation.mode_set("demo", mode, [])
    # sí: leer el canal y las skills, escribir en la carpeta del video y los comandos exactos del motor
    assert allowed("Read", file_path=here("_engine", "make.py")) and allowed("Read", file_path=os.path.join(config.SKILLS, "demo-video", "SKILL.md"))
    assert allowed("Write", file_path=here("fox", "script_v1.md")) and allowed("Edit", file_path=here("fox", "out", "a.json"))
    assert bash("python _engine/make.py final fox") and bash("python _engine/make.py frame fox 3.5")
    assert bash("python _engine/make.py final nuevo", ep=None)  # la conversación que todavía no tiene carpeta
    # no: otro video, el motor, la configuración, archivos de agentes, afuera del canal
    for p in (here("otro", "a.md"), here("_engine", "make.py"), here("engine.json"), here("fox", "_x", "a"), here("fox", ".claude", "settings.json"),
              here("fox", "CLAUDE.md"), here("fox", "..", "_engine", "make.py"), os.path.join(ROOT, "a.txt"), "//host/share/a", "fox/a.md"):
        assert not allowed("Write", file_path=p), p
    for p in (os.path.expanduser("~/.ssh/id_rsa"), os.path.join(config.ROOT, "keys.json"), "//host/share/a"): assert not allowed("Read", file_path=p), p
    # no: cualquier otro comando, ni uno bueno con algo pegado
    for c in ("rm -rf out", "git push origin main", "curl https://example.com", "python -c 'print(1)'", "python _engine/make.py final otro",
              "python _engine/make.py final fox extra", "python _engine/make.py final fox; rm -rf /", "python _engine/make.py final fox && ls",
              "python _engine/make.py final $(id)", "python _engine/make.py final `id`", "python _engine/make.py final fox\nls",
              "python _engine/make.py final fox > /tmp/a", "python _engine/make.py final ../fox", "X=1 python _engine/make.py final fox",
              "python _engine/make.py frame fox 1e9", "python _engine/make.py final 'fox", ""): assert not bash(c), c
    assert not bash("python _engine/make.py final fox", dangerouslyDisableSandbox=True)
    # no: internet, conectores ni herramientas desconocidas
    for tool in ("WebFetch", "WebSearch", "mcp__blender__execute_blender_code", "Task", "Nueva"): assert not allowed(tool, url="https://example.com"), tool
    assert not allowed("Write", ep="_style", file_path=here("_style", "a.md"))  # las conversaciones del canal siempre preguntan

# un enlace adentro del video no abre la puerta a otra carpeta
if os.name != "nt":
    os.makedirs(here("fox")); os.symlink(ENGINE, here("fox", "link"))
    assert not allowed("Write", file_path=here("fox", "link", "make.py"))

# las preguntas: en mixto las contesta el usuario; en automático se devuelven
automation.mode_set("demo", "mixed", []); assert not allowed("AskUserQuestion", questions=[])
automation.mode_set("demo", "auto", []); assert allowed("AskUserQuestion", questions=[])

# la sesión arranca pidiendo permiso para todo, aunque la configuración de la persona diga otra cosa
seen = {}
class Stop(Exception): pass
def popen(args, **k): seen.update(args=args, env=k.get("env") or {}); raise Stop
os.environ["ANTHROPIC_API_KEY"] = "no-es-una-clave"
sessions.subprocess.Popen, keep = popen, sessions.subprocess.Popen
try: talk()._start()
except Stop: pass
finally: sessions.subprocess.Popen = keep
a = seen["args"]
assert a[a.index("--permission-mode") + 1] == "manual" and "--dangerously-skip-permissions" not in a, a
assert "ANTHROPIC_API_KEY" not in seen["env"], "la clave que se cobra aparte llegó a la sesión"
print("PERMISSIONS_OK")
