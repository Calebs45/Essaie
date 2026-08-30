#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assets refonte v3 : pictos plan, recadrages captures (mode clair), photos carrées."""
import math
from PIL import Image, ImageDraw, ImageFont

TEAL = (34, 200, 184)
WHITE = (242, 247, 251)
AMBER = (242, 169, 59)
NAVY = (8, 20, 34)
FONTB = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"

SRC = "uploads/Screenshot 2026-08-27 220047.png"  # mode clair

# ------------------------------------------------------------ captures
def cover(src, box, size, radius=22, border=None, upsize=140):
    im = Image.open(src).convert("RGB")
    c = im.crop(box)
    w, h = c.size
    tw, th = size
    a = tw / th
    if w / h > a:
        nw = int(h * a)
        c = c.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
    else:
        nh = int(w / a)
        c = c.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    out_w = int(tw * upsize)
    out_h = int(th * upsize)
    c = c.resize((out_w, out_h), Image.LANCZOS)
    if radius:
        mask = Image.new("L", c.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle(
            [0, 0, out_w - 1, out_h - 1], radius=int(radius * upsize / 100),
            fill=255)
        o = Image.new("RGBA", c.size, (0, 0, 0, 0))
        o.paste(c, (0, 0))
        o.putalpha(mask)
        if border:
            ImageDraw.Draw(o).rounded_rectangle(
                [2, 2, out_w - 3, out_h - 3],
                radius=int(radius * upsize / 100), outline=border + (255,),
                width=3)
    else:
        o = c
    return o

# S4 — grande preuve vue globale (bandeau haut)
cover(SRC, (310, 100, 1910, 565), (11.2, 3.25)).save("img/v3_cap_vue.png")
# S6 — cellule AquaPilot
cover(SRC, (330, 130, 1160, 660), (2.3, 1.80)).save("img/v3_cap_cell.png")
# S9 — mesure (panneau dernières données)
cover(SRC, (1245, 440, 1905, 990), (2.3, 2.40)).save("img/v3_cap_mesure.png")
# S9 — alerte (carte alertes actives)
cover(SRC, (1398, 186, 1664, 416), (2.3, 2.40)).save("img/v3_cap_alerte.png")
print("captures OK")

# -------------------------------------------------- visuels carrés S9
st = Image.open("img/station_closeup.png").convert("RGB").crop((120, 0, 1061, 941))
cover("img/station_closeup.png", (120, 0, 1061, 941), (2.3, 2.40)).save(
    "img/v3_station_sq.png")
# visuels S6 (couverture 2.3 x 1.80)
cover("img/farm_cameroun.png", (0, 0, 1672, 941), (2.3, 1.80)).save(
    "img/v3_v_bassin.png")
cover("img/station_closeup.png", (40, 120, 840, 620), (2.3, 1.80)).save(
    "img/v3_v_station.png")
cover("img/user_distance.png", (0, 0, 1672, 941), (2.3, 1.80)).save(
    "img/v3_v_user.png")
print("visuels OK")

# ------------------------------------------------------------ pictos S2
S = 256

def new_icon():
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def droplet(d, color, width=10):
    d.line([(128, 34), (74, 140)], fill=color, width=width)
    d.line([(128, 34), (182, 140)], fill=color, width=width)
    d.ellipse([58, 100, 198, 240], outline=color, width=width)


def ic_probleme():
    im, d = new_icon()
    droplet(d, WHITE)
    f = ImageFont.truetype(FONTB, 84)
    bb = d.textbbox((0, 0), "?", font=f)
    d.text(((128 - (bb[2] - bb[0])) / 2 - bb[0], 150 - (bb[3] - bb[1]) / 2 - bb[1]),
           "?", font=f, fill=TEAL)
    im.save("img/ic_probleme.png")

def ic_solution():
    im, d = new_icon()
    droplet(d, TEAL)
    d.line([(96, 158), (118, 180)], fill=WHITE, width=12)
    d.line([(118, 180), (164, 122)], fill=WHITE, width=12)
    im.save("img/ic_solution.png")

def ic_cle():
    im, d = new_icon()
    d.arc([140, 50, 208, 118], start=200, end=330, fill=WHITE, width=15)
    d.line([(174, 92), (150, 116)], fill=WHITE, width=15)
    d.line([(150, 116), (74, 192)], fill=WHITE, width=26)
    d.line([(64, 182), (84, 202)], fill=TEAL, width=12)
    im.save("img/ic_cle.png")

def ic_play():
    im, d = new_icon()
    d.ellipse([48, 48, 208, 208], outline=WHITE, width=10)
    d.polygon([(106, 88), (106, 168), (176, 128)], fill=TEAL)
    im.save("img/ic_play.png")

def ic_equipe():
    im, d = new_icon()
    d.ellipse([146, 78, 198, 130], outline=TEAL, width=9)
    d.rounded_rectangle([122, 142, 214, 224], radius=36, outline=TEAL,
                        width=8)
    d.ellipse([62, 66, 122, 126], outline=WHITE, width=10)
    d.rounded_rectangle([34, 138, 136, 224], radius=40, outline=WHITE,
                        width=10)
    im.save("img/ic_equipe.png")

ic_probleme(); ic_solution(); ic_cle(); ic_play(); ic_equipe()
print("pictos OK")

# silhouette : vérifier dimensions
for i in range(1, 5):
    im = Image.open(f"img/team_sil{i}.png")
    print(f"team_sil{i}", im.size)
print("TOUT OK v3")
