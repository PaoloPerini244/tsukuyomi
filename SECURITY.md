# Seguridad

## Avisar de un problema

No abras un issue público. En la pestaña **Security** del repositorio, elegí **Report a vulnerability**: el aviso le llega solo al dueño. Contá qué es, qué podría hacer alguien con eso y los pasos para repetirlo. Se corrige siempre sobre la última versión de `main`.

## Cómo se cuida la app

- **Solo tu computadora.** El servidor escucha en `127.0.0.1` y rechaza los pedidos que vienen de otra página web.
- **Claude pregunta.** El modo de fábrica es Revisión: cada permiso espera tu OK. En los modos Mixto y Automático contesta sola una lista corta: leer el canal y las skills, escribir en la carpeta del video y correr los comandos exactos de su motor (`engine.json`). Todo lo demás te lo pregunta.
- **Sin cobros aparte.** La app no usa `ANTHROPIC_API_KEY`, aunque esté en tu sistema: trabaja con tu suscripción de Claude Code.
- **Lo tuyo no se sube.** Claves, canales, videos y registros quedan en la carpeta de la app y fuera de git. El CI frena claves, videos, audios y recursos de Roblox.

## Qué entra

El servidor local y sus rutas, los permisos de Claude, cómo se guardan las claves y los permisos de YouTube, la importación de motores y el motor de ejemplo.

## Qué no entra

Fallas de Claude Code, Python, ffmpeg o yt-dlp (van a sus proyectos), motores y skills que sumaste vos, y alguien que ya controla tu usuario.
