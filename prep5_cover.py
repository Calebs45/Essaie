#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vignette de couverture : zone gauche opaque -> fondu vers la photo.
2000 x 1125 (13.333 x 7.5 in @ 150 dpi)."""
from PIL import Image

W, H = 2000, 1125
FLAT = 780    # ~5.2 in : zone opaque
FADE = 1280   # ~8.5 in : fondu terminé
scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
px = scrim.load()
for y in range(H):
    bottom = 0.0
    if y > 850:
        t = (y - 850) / (H - 850)
        bottom = t ** 1.3 * 140
    for x in range(W):
        if x <= FLAT:
            left = 1.0
        elif x >= FADE:
            left = 0.0
        else:
            left = (FADE - x) / (FADE - FLAT)
        a = min(255, max(int(245 * left), int(bottom)))
        if a:
            px[x, y] = (4, 16, 30, a)
scrim.save("img/v5_cover_scrim.png")
print("v5_cover_scrim.png OK")
