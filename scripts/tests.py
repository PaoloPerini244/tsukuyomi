"""Corre todos los tests, uno por uno, y muestra la salida de los que fallan.
Correr: python scripts/tests.py [nombre ...]
"""
import glob, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(names):
    tests = sorted(t for t in glob.glob(os.path.join(ROOT, "tests", "*.py")) if not os.path.basename(t).startswith("_"))
    if names: tests = [t for t in tests if os.path.basename(t)[:-3] in names]
    if not tests: sys.exit("No hay tests con ese nombre.")
    failed = []
    for t in tests:
        name, start = os.path.basename(t)[:-3], time.time()
        p = subprocess.run([sys.executable, t], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
        print(f"{'bien ' if p.returncode == 0 else 'FALLA'} {name} ({time.time() - start:.0f} s)", flush=True)
        if p.returncode: failed.append(name); print(p.stdout[-4000:], flush=True)
    print(f"{len(tests) - len(failed)} de {len(tests)} en verde")
    if failed: sys.exit("Fallaron: " + ", ".join(failed))


if __name__ == "__main__": main(sys.argv[1:])
