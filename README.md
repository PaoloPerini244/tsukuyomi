# Tsukuyomi

[![CI](https://github.com/PaoloPerini244/tsukuyomi/actions/workflows/ci.yml/badge.svg)](https://github.com/PaoloPerini244/tsukuyomi/actions/workflows/ci.yml)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-4f46e5)](LICENSE)

App local para hacer videos cortos con Claude Code: vos decís el tema, Claude escribe el guion, hace la voz y arma el video, y vos aprobás cada paso. Corre en tu computadora y no pide ninguna clave paga: alcanza con tu suscripción de Claude Code.

> En construcción. Hoy anda la app con su canal de ejemplo y cinco estilos simples. Los videos de muñecos de bloques y las historias que terminan en una decisión son los próximos pasos.

## Qué hace

1. **Idea:** escribís un tema o le pedís ideas.
2. **Guion:** lo leés, lo cambiás y lo aprobás. Antes de eso no se arma nada.
3. **Voz y prueba:** ves una versión rápida y dejás notas sobre los cuadros.
4. **Final:** queda el mp4 con su título y su descripción.

También hace videos cortos para un negocio, con su logo, sus colores y sus fotos.

## Instalar

Hace falta Python 3.12 o más nuevo, [Claude Code](https://code.claude.com/docs) con la sesión iniciada, ffmpeg y, para mirar referencias de YouTube, yt-dlp.

```bash
git clone https://github.com/PaoloPerini244/tsukuyomi.git
cd tsukuyomi
./install.sh
./start.sh             # abre la ventana de la app
./start.sh --browser   # o la abre en tu navegador
```

En la Mac también podés hacer doble clic en `start.command`. Se prueba en macOS y, en cada cambio, en Linux. En Windows no se prueba.

Los programas se instalan con `brew install python ffmpeg yt-dlp` (Mac) o `sudo apt install python3-venv ffmpeg yt-dlp` (Debian y Ubuntu). La página **Configuración** de la app muestra qué falta.

## Stack

Python (solo la biblioteca estándar en el servidor), HTML, CSS y JavaScript sin compilación, Playwright para dibujar los cuadros, three.js en el motor de ejemplo y ffmpeg.

## Estructura

| Carpeta | Qué tiene |
| --- | --- |
| `app.py`, `studio/` | El servidor local y su código |
| `ui/` | La interfaz, de día y de noche |
| `examples/` | El canal de ejemplo y los estilos incluidos |
| `skills/` | Skills de Claude Code |
| `scripts/`, `tests/` | Controles y tests |
| `docs/` | [Hacer un motor propio](docs/engines.md) y [publicar en YouTube](docs/youtube.md) |

## Seguridad y privacidad

El servidor atiende solo a tu computadora. De fábrica, Claude te pide permiso para todo; en los modos Mixto y Automático hace sola solo una lista corta de cosas, y el resto te lo pregunta. Tus canales, videos y claves quedan en la carpeta de la app. Sale a internet para hablar con Claude, para lo que vos conectes o bajes, y para ver si hay una versión nueva. Más en [SECURITY.md](SECURITY.md).

## Contribuir

Los cambios entran por pull request aprobado: [CONTRIBUTING.md](CONTRIBUTING.md). Nunca se suben recursos de Roblox, claves ni videos.

## De dónde sale

Parte de [Video Studio](https://github.com/GabrielVigioli/video-studio) 1.4.1, de Gabriel Vigioli (MIT). No tiene relación con Roblox Corporation. Los avisos de todo lo ajeno están en [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Licencia

[MIT](LICENSE).
