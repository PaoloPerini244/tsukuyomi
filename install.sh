#!/usr/bin/env bash
# Tsukuyomi en macOS y Linux: revisa lo que hace falta, crea .venv e instala las partes de Python.
set -euo pipefail
cd "$(dirname "$0")"
mac=false; [ "$(uname)" = Darwin ] && mac=true
pkg() { if $mac; then echo "brew install $1"; else echo "sudo apt install $1"; fi; }
missing=0
need() { echo "FALTA: $1. Se instala con: $2"; missing=1; }

if command -v python3 >/dev/null && python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
  python3 -c 'import venv, ensurepip' 2>/dev/null || need "python3 venv" "$(pkg python3-venv)"  # en Debian y Ubuntu viene aparte
else need "python3 3.12 o más nuevo" "$(pkg python3)"; fi
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null || need "ffmpeg y ffprobe" "$(pkg ffmpeg)"
command -v claude >/dev/null || need "Claude Code (claude)" "curl -fsSL https://claude.ai/install.sh | bash   (o: npm install -g @anthropic-ai/claude-code)"
[ "$missing" = 0 ] || { echo "Instalá lo que falta y volvé a correr ./install.sh."; exit 1; }

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
# la ventana: macOS usa su WebKit; Linux, la de Qt que instala pip
$mac || .venv/bin/python -m pip install "pywebview[qt]" || echo "Sin ventana propia en esta computadora: Tsukuyomi se abre en el navegador."
.venv/bin/python -m playwright install chromium || echo "A Chromium le faltan bibliotecas del sistema: sudo .venv/bin/python -m playwright install-deps chromium"
cat > start.sh <<'EOF'
#!/usr/bin/env bash
cd "$(dirname "$0")" && exec .venv/bin/python app.py "$@"
EOF
chmod +x start.sh
echo "Listo. Abrí Tsukuyomi con: ./start.sh   (con --browser se abre en tu navegador)"
