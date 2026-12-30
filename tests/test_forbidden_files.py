"""El control de archivos prohibidos frena lo que tiene que frenar y deja pasar el código.
Correr: python tests/test_forbidden_files.py
"""
import importlib.util, os
spec = importlib.util.spec_from_file_location("revisar", os.path.join(os.path.dirname(__file__), "..", "scripts", "revisar_archivos.py"))
revisar = importlib.util.module_from_spec(spec); spec.loader.exec_module(revisar)

for path, data in (("a/casa.rbxm", b""), ("casa.txt", b"<roblox!\x89\xff"), ("casa.xml", b'<roblox xmlns:xmime="x">'), ("v.MP4", b""), ("foto.png", b"\0\0\0\x18ftypmp42"),
                   ("m.dat", b"ID3\x04"), ("keys.json", b"{}"), (".env.local", b""), ("a.pem", b""), ("a.py", b'K = "gh' + b"p_" + b"a" * 36 + b'"'), ("a.js", b"AI" + b"za" + b"b" * 35)):
    assert revisar.problem(path, data), path
assert "10 MB" in revisar.problem("a.bin", b"", revisar.LIMIT + 1)
for path, data in (("app.py", b"import os\n"), ("ui/icon.png", b"\x89PNG\r\n"), ("README.md", b"Never commit keys.json"), ("f.woff2", b"wOF2")): assert not revisar.problem(path, data), path
print("FORBIDDEN_FILES_OK")
