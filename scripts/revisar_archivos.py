"""Frena lo que este repositorio público nunca lleva: recursos de Roblox, claves, videos, audios y archivos pesados.
Mira todos los commits, no solo la última versión: algo subido y borrado después igual queda publicado.
Correr: python scripts/revisar_archivos.py
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMIT = 10 * 1024 * 1024
KINDS = {"recurso de Roblox": (".rbxm", ".rbxmx", ".rbxl", ".rbxlx", ".mesh"),
         "video": (".mp4", ".mov", ".webm", ".mkv", ".avi", ".m4v"),
         "audio": (".mp3", ".wav", ".ogg", ".m4a", ".flac", ".aac"),
         "clave": (".pem", ".key", ".pfx", ".p12")}
PRIVATE = {"keys.json", "youtube.json", "instagram.json", "channels.json", "prefs.json", ".env", ".dev.vars"}
MAGIC = [("recurso de Roblox", re.compile(rb"<roblox[!\s]")), ("recurso de Roblox", re.compile(rb"version \d\.\d\d\r?\n")),
         ("video", re.compile(rb".{4}ftyp", re.S)), ("video", re.compile(rb"\x1a\x45\xdf\xa3")),
         ("audio", re.compile(rb"ID3|OggS|fLaC|RIFF.{4}WAVE", re.S))]
SECRET = re.compile(rb"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----\s+[A-Za-z0-9+/=]{20}|sk-ant-[a-z0-9]+-[\w-]{20}|\bgh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{40}"
                    rb"|\bAIza[\w-]{35}|\bya29\.[\w-]{30}|\bGOCSPX-[\w-]{20}|\bAKIA[A-Z0-9]{16}\b|\bxox[bp]-[\w-]{20}|\bsk_live_\w{24}|ROBLOSECURITY\W+_\|WARNING")


def problem(path, data, size=None):
    """Por qué este archivo no puede entrar, o ''."""
    name = os.path.basename(path).lower()
    if (len(data) if size is None else size) > LIMIT: return "pesa más de 10 MB"
    if name in PRIVATE or name.startswith((".env.", ".dev.vars.")): return "archivo privado"
    for kind, ends in KINDS.items():
        if name.endswith(ends): return kind
    for kind, start in MAGIC:
        if start.match(data): return f"{kind} (con otra extensión)"
    return "tiene una clave adentro" if SECRET.search(data) else ""


def git(*args, **k): return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True, **k).stdout


def main():
    bad = []
    for line in git("rev-list", "--objects", "HEAD").decode("utf-8", "replace").splitlines():
        sha, _, path = line.partition(" ")
        if not path or git("cat-file", "-t", sha).strip() != b"blob": continue
        size = int(git("cat-file", "-s", sha))
        why = problem(path, b"" if size > LIMIT else git("cat-file", "blob", sha), size)
        if why: bad.append(f"{path} ({sha[:8]}): {why}")
    if bad: sys.exit("Estos archivos no pueden estar en el repositorio:\n  " + "\n  ".join(bad))
    print("Sin archivos prohibidos.")


if __name__ == "__main__": main()
