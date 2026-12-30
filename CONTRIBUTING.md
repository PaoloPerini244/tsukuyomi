# Cómo contribuir

Gracias por querer sumar. Los cambios entran por pull request desde un fork, y los aprueba el dueño del repositorio.

## Pasos

1. Si es algo grande, abrí primero un [issue](https://github.com/PaoloPerini244/tsukuyomi/issues/new/choose) para acordarlo.
2. Hacé un fork, cloná tu copia y creá una rama: `git switch -c feat/mi-cambio`.
3. Instalá con `./install.sh` y abrí la app con `./start.sh --browser`.
4. Hacé el cambio con su test.
5. Corré los controles de abajo.
6. Abrí el PR contra `main`. Hacen falta los dos controles en verde (`Revisión` y `Tests`) y una aprobación. La primera vez, el CI espera a que el dueño lo habilite.

## Lo que no se sube nunca

- Recursos de Roblox (modelos, mallas, lugares), aunque sean gratis o tuyos.
- Claves, tokens ni archivos de cuentas.
- Videos ni audios.
- Archivos de más de 10 MB.

El CI los busca en todos los commits de la rama: si uno se coló, hay que sacarlo también del historial.

## Controles

```bash
python3 scripts/revisar_archivos.py      # archivos prohibidos
uvx ruff check .                         # estilo de Python
.venv/bin/python scripts/tests.py        # todos los tests (piden ffmpeg y Node)
.venv/bin/python scripts/tests.py test_permissions test_theme   # solo algunos
```

## Dónde está cada cosa

| Carpeta | Qué tiene |
| --- | --- |
| `app.py` | Arranca el servidor local y la ventana |
| `studio/` | El código Python, un tema por archivo (`sessions.py`: conversaciones y permisos; `routes.py`: rutas; `channels.py`: canales y motores) |
| `ui/` | La interfaz: HTML, CSS y JavaScript, sin compilación. Los colores están en `ui/theme.css` |
| `ui/lang/` | Las traducciones |
| `examples/` | El canal de ejemplo y los estilos incluidos |
| `skills/` | Skills de Claude Code |
| `scripts/` | Los controles y el corredor de tests |
| `tests/` | Un script por tema; cada uno se corre solo |

## Reglas del código

- El servidor usa solo la biblioteca estándar de Python. Una dependencia nueva se conversa antes.
- Los textos de la interfaz nacieron en portugués y son la clave de las traducciones: un texto nuevo se escribe en portugués y se suma a `ui/lang/es.js` y `ui/lang/en.js`.
- Colores solo con las variables de `ui/theme.css`, de día y de noche, con contraste AA (`tests/test_theme.py`).
- Un permiso nuevo para Claude va en la lista de `channel_allows` (`studio/sessions.py`) y con su caso en `tests/test_permissions.py`.
- Commits en español con prefijo: `feat:`, `fix:`, `docs:`, `test:`, `chore:`.

Al participar aceptás el [código de conducta](CODE_OF_CONDUCT.md) y que tu aporte se publique con la [licencia MIT](LICENSE).
