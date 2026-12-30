# Hacer un motor propio

[Volver al README](../README.md)

La app no dibuja nada: corre Claude Code con la skill del canal, y la skill dice cómo se hacen los videos. Un buen punto de partida es [`examples/starter/`](../examples/starter/): un script de Python, una escena de three.js y una skill.

## La carpeta de un video

```
videos/<canal>/<video>/
  script_v1.md, script_v2.md   el guion, un archivo por versión (## TITLE, ## DESCRIPTION)
  episode.json                 tus aprobaciones
  out/                         vo*.wav, stills/*.png, test_v*.mp4, final_v*.mp4 y la mezcla
  out/<video>.json             optativo: lo que muestra la línea de tiempo de Revisar
  editor/notes.json            tus notas
  entrega/                     el mp4 final y ENTREGA.txt (título y descripción)
```

Un paso figura hecho cuando existe su archivo o cuando lo aprobás.

## `engine.json`

```json
{
  "id": "cuentos",
  "name": "Cuentos",
  "about": "Historias cortas en 2D",
  "skill": "cuentos-video",
  "version": "1.0",
  "needs": { "programs": ["ffmpeg"], "env": [] },
  "commands": {
    "frame":   "python _engine/make.py frame {ep} {t}",
    "voice":   "python _engine/make.py voice {ep}",
    "stills":  "python _engine/make.py stills {ep}",
    "test":    "python _engine/make.py test {ep}",
    "final":   "python _engine/make.py final {ep}",
    "deliver": "python _engine/make.py deliver {ep}"
  }
}
```

- `{ep}` es la carpeta del video y `{t}`, el segundo. `frame` termina imprimiendo la ruta del png.
- Cada comando empieza con `python` o con un programa de la carpeta del canal. No pasa por una consola: no hay tuberías ni `&&`.
- **También es la lista de permisos:** en los modos Mixto y Automático, Claude corre sola estos comandos, escritos igual, y ningún otro. Los que falten te los pregunta.
- `id` usa `a-z`, `0-9` y `_`; `skill` usa `a-z`, `0-9` y `-`.

## La línea de tiempo de Revisar

Si el motor escribe un JSON al lado de cada video (`out/test_v1.json` para `out/test_v1.mp4`), la app muestra escenas, frases, palabras y sonidos:

```json
{
  "duration": 21.4,
  "script": "script_v1.md",
  "beats":  [{ "n": 1, "t0": 0.0, "t1": 3.2, "text": "Los pulpos tienen tres corazones." }],
  "words":  [{ "w": "Los", "t0": 0.0, "t1": 0.2, "beat": 1 }],
  "shots":  [{ "id": "b01", "set": "placa de color", "beat": 1, "t0": 0.0, "t1": 3.2 }],
  "stills": [{ "file": "stills/b01.png", "shot": "b01", "t": 1.6 }],
  "checks": [{ "t": 3.2, "t1": 4.0, "kind": "caption-wide", "text": "El subtítulo se sale de la zona segura" }],
  "sfx":    [{ "t": 1.5, "file": "whoosh.wav", "gain_db": -6 }],
  "beds":   [{ "file": "music.wav", "t0": 0.0, "t1": 21.4, "gain_db": -18 }]
}
```

Solo `duration` es obligatorio.

## Compartir un motor

**Exportar canal** arma un `.zip` con `engine.json`, `skill/` y `engine/`; el botón para importar está al crear un canal. Compartí solo lo que tenés permiso de compartir: muchas bibliotecas de personajes, música y sonidos prohíben repartir sus archivos.
