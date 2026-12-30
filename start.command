#!/usr/bin/env bash
# Tsukuyomi en la Mac: doble clic en el Finder. La primera vez corre install.sh; después solo abre la app.
cd "$(dirname "$0")" || exit 1
for d in /opt/homebrew/bin /usr/local/bin "$HOME/.local/bin"; do  # Homebrew and Claude Code, when the Terminal does not have them on PATH
  case ":$PATH:" in *":$d:"*) ;; *) PATH="$PATH:$d" ;; esac
done
export PATH
stop() { echo; read -r -p "$1 Tocá Enter para cerrar." _; exit 1; }  # keep the window open, or the message is gone
[ -x start.sh ] || ./install.sh || stop "La instalación no terminó: mirá arriba."  # install.sh writes start.sh last
./start.sh "$@" || stop "Tsukuyomi se cerró con un error: mirá arriba."
