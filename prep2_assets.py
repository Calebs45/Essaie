#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assets refonte v2 : photos dominantes, icônes, onde, chart prêt."""
import math
from PIL import Image, ImageDraw, ImageFilter

TEAL = (34, 200, 184)
WHITE = (242, 247, 251)
GREEN = (70, 208, 146)
BLUE = (76, 154, 232)
AMBER = (242, 169, 59)
NAVY = (8, 20, 34)


def crop_center(src, aspect, out_size, radius=0, border=None, darken=0.0,
                left_fade=0):
    """Recadre au centre sur un ratio donné, redimensionne, arrondit."""
    im = Image.open(src).convert("RGB")
    w, h = im.size
    tw, th = out_size
    a = tw / th
    if w / h > a:
        nw = int(h * a)
        ox = (w - nw) // 2
        im = im.crop((ox, 0, ox + nw, h))
    else:
        nh = int(w / a)
        oy = (h - nh) // 2
        im = im.crop((0, oy, w, oy + nh))
    im = im.resize(out_size, Image.LANCZOS)
    if darken:
        dk = Image.new("RGB", im.size, (0, 0, 0))
        im = Image.blend(im, dk, darken)
    if radius or border:
        mask = Image.new("L", out_size, 255)
        if radius:
            mask = Image.new("L", out_size, 0)
            ImageDraw.Draw(mask).rounded_rectangle(
                [0, 0, out_size[0] - 1, out_size[1] - 1], radius=radius,
                fill=255)
        out = Image.new("RGBA", out_size, (0, 0, 0, 0))
        out.paste(im, (0, 0))
        out.putalpha(mask)
        if border:
            ImageDraw.Draw(out).rounded_rectangle(
                [1, 1, out_size[0] - 2, out_size[1] - 2], radius=radius,
                outline=border + (255,), width=3)
        if left_fade:
            al = out.getchannel("A")
            fx = Image.new("L", out_size, 0)
            fxd = ImageDraw.Draw(fx)
            for x in range(out_size[0]):
                v = int(255 * max(0.0, min(1.0, x / left_fade)))
                fxd.line([(x, 0), (x, out_size[1] - 1)], fill=v)
            out.putalpha(Image.min(al, fx))
        return out
    return im


# S1 — hero dominant, fondu à gauche
hero = crop_center("img/hero_pond.png", None, (1139, 1050), left_fade=340)
hero.save("img/v2_hero_fade.png")
print("v2_hero_fade")

# S2 — onde turquoise→verte
W, H = 1920, 160
band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
bd = ImageDraw.Draw(band)


def pts(offset, amp, periods, phase):
    return [(x, H / 2 + amp * math.sin((x / W) * math.pi * 2 * periods + phase
                                        + offset * 0.0))
            for x in range(0, W + 8, 8)]


main = pts(0, 14, 1.6, 0.4)
gd.line(main, fill=TEAL + (46,), width=12)
glow = glow.filter(ImageFilter.GaussianBlur(5))
band = Image.alpha_composite(band, glow)
for i in range(0, W, 8):
    t = i / W
    c = tuple(int(TEAL[k] + (GREEN[k] - TEAL[k]) * t) for k in range(3))
    if i < W - 8:
        bd.line([main[i // 8], main[i // 8 + 1]], fill=c + (230,), width=4)
band.save("img/v2_wave.png")
print("v2_wave")

# S3 — grande photo ferme
farm = crop_center("img/farm_cameroun.png", None, (885, 750), radius=26,
                   border=(60, 130, 180))
farm.save("img/v2_farm.png")
print("v2_farm")

# S5 — grande photo station
st = crop_center("img/station_closeup.png", None, (1064, 791), radius=28,
                 border=TEAL)
st.save("img/v2_station.png")
print("v2_station")

# S6 — mini visuels 336x211
bassin = crop_center("img/farm_cameroun.png", None, (336, 211), radius=10)
bassin.save("img/v2_bassin.png")
sc = Image.open("img/station_closeup.png").convert("RGB")
sc = sc.crop((40, 120, 840, 620)).resize((336, 211), Image.LANCZOS)
mask = Image.new("L", (336, 211), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 335, 210], radius=10, fill=255)
out = Image.new("RGBA", (336, 211), (0, 0, 0, 0))
out.paste(sc, (0, 0))
out.putalpha(mask)
out.save("img/v2_station_sm.png")
usr = crop_center("img/user_distance.png", None, (336, 211), radius=10)
usr.save("img/v2_user.png")
print("v2_bassin / v2_station_sm / v2_user")

# S10 — bande verticale station assombrie
strip = crop_center("img/station_closeup.png", None, (378, 1050),
                    darken=0.55, left_fade=90)
strip.save("img/v2_strip.png")
print("v2_strip")

# S12 — hero full bleed
full = Image.open("img/hero_pond.png").convert("RGB").resize(
    (1920, 1080), Image.LANCZOS)
full.save("img/v2_hero_full.png")
print("v2_hero_full")

# ---------------------------------------------------------------- icônes
S = 256


def new_icon():
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def icon_modele():
    im, d = new_icon()
    d.rounded_rectangle([40, 66, 216, 182], radius=20, outline=TEAL, width=10)
    # vague
    pts = [(x, 128 + 9 * math.sin((x - 40) / 176 * math.pi * 2.2))
           for x in range(58, 200, 4)]
    d.line(pts, fill=WHITE, width=8)
    d.ellipse([120, 150, 134, 164], outline=WHITE, width=5)
    d.ellipse([150, 154, 160, 164], outline=WHITE, width=4)
    im.save("img/ic_modele.png")


def icon_esp32():
    im, d = new_icon()
    for x in (92, 118, 144, 170):
        d.rectangle([x - 4, 54, x + 4, 78], fill=WHITE)
        d.rectangle([x - 4, 178, x + 4, 202], fill=WHITE)
    for y in (92, 118, 144, 170):
        d.rectangle([54, y - 4, 78, y + 4], fill=WHITE)
        d.rectangle([178, y - 4, 202, y + 4], fill=WHITE)
    d.rounded_rectangle([78, 78, 178, 178], radius=14, outline=WHITE, width=10)
    d.rounded_rectangle([106, 106, 150, 150], radius=8, outline=TEAL, width=7)
    im.save("img/ic_esp32.png")


def icon_reseau():
    im, d = new_icon()
    d.line([(64, 176), (128, 72)], fill=WHITE, width=8)
    d.line([(192, 176), (128, 72)], fill=WHITE, width=8)
    d.line([(64, 176), (192, 176)], fill=WHITE, width=8)
    d.ellipse([46, 158, 82, 194], outline=WHITE, width=9)
    d.ellipse([174, 158, 210, 194], outline=WHITE, width=9)
    d.ellipse([110, 54, 146, 90], outline=TEAL, width=9)
    d.arc([96, 30, 160, 94], start=200, end=340, fill=TEAL, width=7)
    im.save("img/ic_reseau.png")


def icon_bdd():
    im, d = new_icon()
    d.ellipse([76, 52, 180, 100], outline=WHITE, width=10)
    d.line([(76, 80), (76, 176)], fill=WHITE, width=10)
    d.line([(180, 80), (180, 176)], fill=WHITE, width=10)
    d.arc([76, 148, 180, 200], start=0, end=180, fill=WHITE, width=10)
    d.arc([76, 104, 180, 152], start=0, end=180, fill=TEAL, width=8)
    im.save("img/ic_bdd.png")


def icon_decision():
    im, d = new_icon()
    d.ellipse([84, 84, 172, 172], outline=WHITE, width=10)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        x1 = 128 + 56 * math.cos(a)
        y1 = 128 + 56 * math.sin(a)
        x2 = 128 + 72 * math.cos(a)
        y2 = 128 + 72 * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=WHITE, width=13)
    d.line([(106, 128), (121, 143)], fill=TEAL, width=11)
    d.line([(121, 143), (152, 111)], fill=TEAL, width=11)
    im.save("img/ic_decision.png")


def icon_interface():
    im, d = new_icon()
    d.rounded_rectangle([56, 56, 200, 158], radius=12, outline=WHITE, width=10)
    d.line([(128, 158), (128, 184)], fill=WHITE, width=10)
    d.line([(96, 192), (160, 192)], fill=WHITE, width=10)
    d.rectangle([84, 116, 104, 140], fill=TEAL)
    d.rectangle([116, 96, 136, 140], fill=TEAL)
    d.rectangle([148, 76, 168, 140], fill=GREEN)
    im.save("img/ic_interface.png")


def icon_internet():
    im, d = new_icon()
    d.ellipse([56, 56, 200, 200], outline=WHITE, width=10)
    d.ellipse([96, 56, 160, 200], outline=WHITE, width=7)
    d.line([(58, 128), (198, 128)], fill=WHITE, width=7)
    d.line([(70, 92), (186, 92)], fill=WHITE, width=6)
    d.line([(70, 164), (186, 164)], fill=WHITE, width=6)
    d.arc([150, 122, 190, 156], start=180, end=0, fill=TEAL, width=9)
    d.rounded_rectangle([148, 144, 192, 190], radius=8, fill=TEAL)
    d.ellipse([166, 162, 174, 170], fill=NAVY)
    im.save("img/ic_internet.png")


def icon_check():
    im, d = new_icon()
    d.ellipse([48, 48, 208, 208], outline=GREEN, width=12)
    d.line([(88, 130), (116, 158)], fill=GREEN, width=14)
    d.line([(116, 158), (172, 96)], fill=GREEN, width=14)
    im.save("img/ic_check.png")


def icon_gauge():
    im, d = new_icon()
    d.arc([64, 64, 192, 192], start=180, end=360, fill=AMBER, width=11)
    d.line([(128, 132), (168, 96)], fill=AMBER, width=9)
    d.ellipse([118, 122, 138, 142], fill=AMBER)
    d.line([(72, 150), (100, 150)], fill=WHITE, width=7)
    d.line([(156, 150), (184, 150)], fill=WHITE, width=7)
    im.save("img/ic_gauge.png")


def icon_cible():
    im, d = new_icon()
    d.ellipse([56, 56, 200, 200], outline=WHITE, width=8)
    d.ellipse([84, 84, 172, 172], outline=AMBER, width=8)
    d.ellipse([114, 114, 142, 142], fill=AMBER)
    im.save("img/ic_cible.png")


def icon_photo():
    im, d = new_icon()
    c = (120, 150, 170)
    d.rounded_rectangle([70, 92, 186, 176], radius=14, outline=c + (120,),
                        width=7)
    d.rectangle([100, 76, 140, 92], fill=c + (120,))
    d.ellipse([112, 116, 144, 148], outline=c + (120,), width=7)
    im.save("img/ic_photo.png")


for f in (icon_modele, icon_esp32, icon_reseau, icon_bdd, icon_decision,
          icon_interface, icon_internet, icon_check, icon_gauge, icon_cible,
          icon_photo):
    f()
print("icônes OK")
print("TOUT OK v2")
