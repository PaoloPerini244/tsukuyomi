"""Contraste AA (4,5:1) de los colores del tema, de día y de noche.
Correr: python tests/test_theme.py
"""
import _path  # noqa: F401  va primero: encuentra la app
import os, re
import config

with open(os.path.join(config.ROOT, "ui", "theme.css"), encoding="utf-8") as f: CSS = f.read()


def light(color):
    parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return sum(w * (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4) for w, c in zip((.2126, .7152, .0722), parts))


def contrast(a, b):
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + .05) / (lo + .05)


bad = []
for mode in ("light", "dark"):
    t = dict(re.findall(r"--([\w-]+): (#[0-9a-f]{6});", re.search(r'\[data-theme="%s"\] \{(.*?)\n\}' % mode, CSS, re.S)[1]))
    pairs = [(fg, bg) for fg in ("text", "text-dim", "text-faint", "accent", "info", "ok", "warn", "danger") for bg in ("surface", "surface-2", "surface-3", "bg")]
    pairs += [("accent-text", "accent"), ("accent-text", "accent-hover")]
    bad += [f"{mode}: {fg} sobre {bg} = {contrast(t[fg], t[bg]):.2f}" for fg, bg in pairs if contrast(t[fg], t[bg]) < 4.5]
assert not bad, "\n".join(bad)
print("THEME_OK")
