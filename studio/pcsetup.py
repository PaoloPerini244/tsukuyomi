"""The Setup page: what this PC needs (programs, login, keys) and the button that installs each missing piece.
"""
import config, channels, sessions, system
import json, os, shutil, subprocess, sys, threading, time


def fresh_path():
    """Adds the PATH saved in the registry: started by the installer, the app inherits the PATH from before the
    installer added Claude Code and ffmpeg. Child processes (claude, ffmpeg) get it too.
    macOS and Linux: puts the app's own .venv first, so the `python` that engines and skills tell Claude to run exists
    (a Mac only has `python3`) and has the packages install.sh put there."""
    if os.name != "nt":
        if sys.prefix != sys.base_prefix:  # in a venv; a system Python's folder is on PATH already
            first = os.path.join(sys.prefix, "bin")
            os.environ["PATH"] = os.pathsep.join([first, *(d for d in os.environ.get("PATH", "").split(os.pathsep) if d and d != first)])
        return
    import winreg
    parts = [os.environ.get("PATH", "")]
    for root, key in ((winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"),
                      (winreg.HKEY_CURRENT_USER, "Environment")):
        try:
            with winreg.OpenKey(root, key) as k: parts.append(os.path.expandvars(winreg.QueryValueEx(k, "Path")[0]))
        except OSError: pass
    parts += [os.path.expanduser(r"~\.local\bin"), os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Links")]
    os.environ["PATH"] = os.pathsep.join(dict.fromkeys(d for p in parts for d in p.split(os.pathsep) if d))  # called again after each install: no repeats


# ---------- Configuração: what this PC needs, with a button for each missing piece ----------
AUTH = {"at": 0.0, "v": (False, "")}  # `claude auth status`, asked at most every 30 s
FIXES = {}  # step -> {"state": "running" | "ok" | "fail", "log": its failure line}
# the steps: "login", the keys of BREW_STEPS and "brew:<program>" for a program of channels.PROGRAMS, so a channel's own program installs from the page too
BREW_STEPS = {"ffmpeg": "ffmpeg", "ytdlp": "yt-dlp", "claude": "claude"}  # step -> system.install_hint name
INSTALLING = threading.Lock()  # one installer at a time: Homebrew fails when two copies run together


def claude_login():
    """(logged in, account email) of Claude Code on this PC."""
    if time.time() - AUTH["at"] < 30: return AUTH["v"]
    v = (False, "")
    if shutil.which("claude"):
        try:
            p = subprocess.run([sessions.claude_exe(), "auth", "status", "--json"], capture_output=True, text=True, timeout=20, creationflags=sessions.NOWIN)
            j = json.loads(p.stdout or "{}"); v = (bool(j.get("loggedIn")), str(j.get("email") or ""))
        except (OSError, ValueError, subprocess.TimeoutExpired): pass
    AUTH.update(at=time.time(), v=v)
    return v


def has_brew():
    return system.PLATFORM == "darwin" and bool(shutil.which("brew"))


def brew_cmd(step):
    """The Homebrew command of a step on a Mac that has it, else []. The program comes from our own lists, never from a pack."""
    name = step[5:] if step.startswith("brew:") else ""
    program = BREW_STEPS.get(step) or (name if channels.PROGRAMS.get(name, {}).get("winget") else "")
    return system.install_hint(program).split() if program and has_brew() else []


def run_fix(step):
    """One install step in the background; the page polls FIXES. "login" only opens Claude's login window."""
    if step == "login":  # in a terminal window, the browser opens on claude.ai
        system.new_console([sessions.claude_exe(), "auth", "login", "--claudeai"], "Claude login", os.path.expanduser("~"))
        FIXES[step] = {"state": "ok", "log": ""}; AUTH["at"] = 0
        return
    cmd = brew_cmd(step)
    if not cmd: raise ValueError("install it by hand: " + (system.install_hint(BREW_STEPS[step]) if step in BREW_STEPS else "unknown step"))
    if (FIXES.get(step) or {}).get("state") == "running": return
    FIXES[step] = {"state": "running", "log": ""}
    def go():
        try:
            with INSTALLING:  # NONINTERACTIVE: Homebrew never waits for an answer nobody sees
                p = subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=1800, creationflags=sessions.NOWIN,
                                   stdin=subprocess.DEVNULL, env={**os.environ, "NONINTERACTIVE": "1"})
            ok, out = p.returncode == 0, p.stdout + p.stderr
        except Exception as e: ok, out = False, f"{type(e).__name__}: {e}"  # any error ends the step, or its button spins forever
        fresh_path(); system.mac_path(); AUTH["at"] = 0
        fail = [l for l in out.splitlines() if "FAILED" in l or l.startswith(("ERROR:", "Error:"))]
        FIXES[step] = {"state": "ok" if ok else "fail", "log": (fail[-1] if fail else out.strip()[-300:]) if not ok else ""}
    threading.Thread(target=go, daemon=True).start()


def program_fix(name):
    """The run_fix step that installs this program, or "" (without Homebrew the page shows a command instead)."""
    h = channels.PROGRAMS.get(name, {})
    if has_brew(): return h.get("fix") or ("brew:" + name if h.get("winget") else "")
    return ""


def setup_state():
    """The Configuração page: the app's own tools, Claude's login and what each channel needs (programs, API keys)."""
    system.mac_path()  # Homebrew installed while the app was open
    have = lambda *p: all(shutil.which(x) for x in p)
    login, email = claude_login()
    button = has_brew()  # without one the page shows the brew/apt command (hint) instead
    tools = [{"id": "claude", "ok": have("claude"), "fix": "claude" if button else "", "need": True, "hint": system.install_hint("claude")},
             {"id": "login", "ok": login, "fix": "login", "need": True, "who": email},
             {"id": "ffmpeg", "ok": have("ffmpeg", "ffprobe"), "fix": "ffmpeg" if button else "", "need": True, "hint": system.install_hint("ffmpeg")},
             {"id": "ytdlp", "ok": have("yt-dlp"), "fix": "ytdlp" if button else "", "need": False, "hint": system.install_hint("yt-dlp")}]
    saved, chans = config.load_keys(), []
    for c in config.CHANNELS:
        n = channels.needs_of(c) if os.path.isdir(c["cwd"]) else None
        if n and (n["programs"] or n["env"]):
            progs = []
            for p in dict.fromkeys(n["programs"]):
                at, h = channels.find_program(p), channels.PROGRAMS.get(p, {})
                progs.append({"name": p, "ok": bool(at), "at": at if at and not shutil.which(p) else "",  # found outside PATH: say where
                              "fix": program_fix(p), "url": h.get("url", ""), **({"hint": system.install_hint(p)} if system.install_hint(p) else {})})
            chans.append({"id": c["id"], "name": c["name"], "programs": progs, "readme": bool(engine_readme(c)),
                          "keys": [{"name": e, "ok": bool(os.environ.get(e)), "saved": e in saved} for e in n["env"]]})
    return {"tools": tools, "channels": chans, "fixes": FIXES,
            "ok": all(t["ok"] for t in tools if t["need"]),
            "brew": has_brew() if system.PLATFORM == "darwin" else None}  # None: not a Mac


def engine_readme(c):
    """The channel engine's README (how to install what it needs), or ""."""
    for f in ("README.md", os.path.join("_engine", "README.md"), os.path.join("engine", "README.md")):
        if os.path.isfile(os.path.join(c["cwd"], f)): return os.path.join(c["cwd"], f)
    return ""


def key_names():
    """Every API key name some channel declares: the only names the page may set."""
    return {e for c in config.CHANNELS if os.path.isdir(c["cwd"]) for e in channels.needs_of(c)["env"]}
