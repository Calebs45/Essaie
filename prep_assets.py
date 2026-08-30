#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assets visuels pour le deck AquaPilot (thème bleu nuit / turquoise)."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

# ---------------------------------------------------------------- fond dark
top = (7, 22, 38)      # #071626
bot = (12, 42, 66)     # #0C2A42
bg = Image.new("RGB", (W, H))
px = bg.load()
for y in range(H):
    c = lerp(top, bot, y / (H - 1))
    for x in range(W):
        px[x, y] = c

# halo turquoise discret, bas droit
glow = Image.new("RGB", (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
cx, cy, r = int(W * 0.88), int(H * 1.05), 900
for i in range(r, 0, -6):
    t = 1 - i / r
    c = (int(14 + 20 * t), int(70 + 90 * t), int(95 + 95 * t))
    gd.ellipse([cx - i, cy - i, cx + i, cy + i], fill=c)
glow = glow.filter(ImageFilter.GaussianBlur(90))
bg = Image.composite(Image.eval(bg, lambda v: v), bg, glow.split()[0])  # no-op safe
# mélange doux du halo
bg = Image.blend(bg, glow, 0.16)

d = ImageDraw.Draw(bg, "RGBA")
# lignes d'ondulation fines
for k, (y0, amp, per, op, col) in enumerate([
    (H * 0.80, 14, 460, 70, (96, 200, 196)),
    (H * 0.86, 18, 520, 52, (80, 160, 200)),
    (H * 0.62, 10, 620, 40, (90, 190, 190)),
    (H * 0.93, 12, 420, 34, (120, 190, 220)),
]):
    pts = []
    for x in range(0, W + 20, 12):
        y = y0 + amp * math.sin((x / per) * 2 * math.pi + k * 1.7)
        pts.append((x, y))
    d.line(pts, fill=col + (op,), width=2)
bg = bg.convert("RGB")
bg.save("img/bg_dark.png")
print("bg_dark.png OK")

# ------------------------------------------------------------- arrondis
def round_corners(path_out, path_in, size, radius, border=None):
    im = Image.open(path_in).convert("RGB")
    w, h = im.size
    tw, th = size
    ratio = min(tw / w, th / h)
    nw, nh = int(w * ratio), int(h * ratio)
    im = im.resize((nw, nh), Image.LANCZOS)
    # centrage
    ox, oy = (nw - tw) // 2, (nh - th) // 2
    im = im.crop((ox, oy, ox + tw, oy + th))
    mask = Image.new("L", (tw, th), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, tw - 1, th - 1], radius=radius, fill=255)
    out = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    out.paste(im, (0, 0))
    out.putalpha(mask)
    if border:
        bd = ImageDraw.Draw(out)
        bd.rounded_rectangle([1, 1, tw - 2, th - 2], radius=radius,
                             outline=border, width=3)
    out.save(path_out)
    print(path_out, "OK")

# hero (page de garde) — 3:2 paysage
round_corners("img/hero_round.png", "img/hero_pond.png", (1240, 826), 42,
              border=(45, 190, 178, 255))
# ferme — 4:3
round_corners("img/farm_round.png", "img/farm_cameroun.png", (980, 735), 40,
              border=(60, 130, 180, 255))
# station — 4:3
round_corners("img/station_round.png", "img/station_closeup.png", (1040, 780), 42,
              border=(45, 190, 178, 255))

# ------------------------------------------------------ titre en dégradé
FONT = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
txt = "AQUAPILOT"
fs = 250
fnt = ImageFont.truetype(FONT, fs)
tmp = Image.new("RGBA", (10, 10))
bb = ImageDraw.Draw(tmp).textbbox((0, 0), txt, font=fnt)
tw_, th_ = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
canvas = Image.new("RGBA", (tw_, th_), (0, 0, 0, 0))
mask = Image.new("L", (tw_, th_), 0)
ImageDraw.Draw(mask).text((-bb[0] + 20, -bb[1] + 20), txt, font=fnt, fill=255)
# dégradé horizontal turquoise -> bleu clair
grad = Image.new("RGBA", (tw_, 1))
for x in range(tw_):
    t = x / (tw_ - 1)
    c = lerp((38, 216, 198), (124, 178, 232), t)
    grad.putpixel((x, 0), c + (255,))
grad = grad.resize((tw_, th_))
canvas.paste(grad, (0, 0), mask)
canvas.save("img/title_gradient.png")
print("title_gradient.png OK", canvas.size)
print("TOUT OK")
