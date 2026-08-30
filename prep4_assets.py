#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assets v5 : logo AquaPilot (extrait de la capture réelle), pictos capteurs, icônes pipeline."""
import math
from PIL import Image, ImageDraw

TEAL = (34, 200, 184)
WHITE = (242, 247, 251)

SRC = "uploads/Screenshot 2026-08-27 220047.png"

# ------------------------------------------------------------------- logo
im = Image.open(SRC).convert("RGB")
# pastille logo (bord arrondi blanc) — recadrage serré
chip = im.crop((31, 11, 89, 71))          # 58 x 60
chip = chip.resize((290, 300), Image.LANCZOS)
mask = Image.new("L", chip.size, 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 289, 299], radius=64,
                                       fill=255)
logo = Image.new("RGBA", chip.size, (0, 0, 0, 0))
logo.paste(chip, (0, 0))
logo.putalpha(mask)
logo.save("img/logo.png")
print("logo.png OK")

# ------------------------------------------------------------------- icônes
S = 256

def new_icon():
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def wave(d, x0, x1, y, amp, color, width):
    pts = [(x, y + amp * math.sin((x - x0) / (x1 - x0) * math.pi * 2.4))
           for x in range(x0, x1 + 2, 4)]
    d.line(pts, fill=color, width=width)

# ---------------- capteurs (S3)
def ic_sensor_temp():
    im, d = new_icon()
    d.rounded_rectangle([106, 48, 150, 176], radius=22, outline=WHITE,
                        width=10)
    d.ellipse([88, 158, 168, 238], outline=WHITE, width=10)
    d.ellipse([112, 182, 144, 214], fill=TEAL)
    d.line([(128, 96), (128, 176)], fill=TEAL, width=8)
    im.save("img/ps_temp.png")

def ic_sensor_ph():
    im, d = new_icon()
    d.line([(128, 36), (76, 142)], fill=WHITE, width=10)
    d.line([(128, 36), (180, 142)], fill=WHITE, width=10)
    d.ellipse([60, 102, 196, 238], outline=WHITE, width=10)
    d.ellipse([104, 148, 126, 170], outline=TEAL, width=7)
    d.ellipse([140, 168, 156, 184], outline=TEAL, width=6)
    im.save("img/ps_ph.png")

def ic_sensor_turb():
    im, d = new_icon()
    for k, y in enumerate((84, 128, 172)):
        wave(d, 48, 208, y, 12 - k * 2, WHITE, 10)
    d.ellipse([176, 190, 200, 214], outline=TEAL, width=7)
    im.save("img/ps_turb.png")

def ic_sensor_niv():
    im, d = new_icon()
    d.line([(48, 128), (208, 128)], fill=WHITE, width=10)
    d.line([(128, 56), (128, 196)], fill=TEAL, width=9)
    d.line([(128, 56), (110, 76)], fill=TEAL, width=9)
    d.line([(128, 56), (146, 76)], fill=TEAL, width=9)
    d.line([(128, 196), (110, 176)], fill=TEAL, width=9)
    d.line([(128, 196), (146, 176)], fill=TEAL, width=9)
    for k in range(3):
        d.line([(76 + k * 16, 150 + k * 8), (96 + k * 16, 150 + k * 8)],
               fill=WHITE, width=6)
    im.save("img/ps_niv.png")

def ic_sensor_feed():
    im, d = new_icon()
    d.arc([76, 150, 180, 234], start=0, end=180, fill=WHITE, width=10)
    d.line([(76, 192), (180, 192)], fill=WHITE, width=8)
    d.ellipse([104, 64, 126, 86], fill=TEAL)
    d.ellipse([138, 96, 158, 116], fill=TEAL)
    d.ellipse([112, 124, 130, 142], fill=TEAL)
    im.save("img/ps_feed.png")

# ---------------- pipeline (S4)
def ic_p_bassin():
    im, d = new_icon()
    d.rounded_rectangle([44, 84, 212, 196], radius=26, outline=WHITE,
                        width=10)
    wave(d, 64, 192, 140, 10, TEAL, 9)
    d.ellipse([176, 96, 192, 112], outline=WHITE, width=5)
    im.save("img/pp_bassin.png")

def ic_p_capteur():
    im, d = new_icon()
    d.rounded_rectangle([100, 40, 156, 96], radius=10, outline=WHITE,
                        width=9)
    d.line([(128, 96), (128, 176)], fill=WHITE, width=9)
    d.ellipse([112, 172, 144, 204], fill=TEAL)
    d.line([(88, 68), (100, 68)], fill=WHITE, width=7)
    d.line([(156, 68), (168, 68)], fill=WHITE, width=7)
    im.save("img/pp_capteur.png")

def ic_p_alerte():
    im, d = new_icon()
    d.arc([76, 66, 180, 178], start=180, end=360, fill=WHITE, width=10)
    d.line([(76, 122), (76, 150)], fill=WHITE, width=10)
    d.line([(180, 122), (180, 150)], fill=WHITE, width=10)
    d.line([(60, 158), (196, 158)], fill=WHITE, width=10)
    d.ellipse([114, 170, 142, 198], outline=TEAL, width=8)
    im.save("img/pp_alerte.png")

def ic_p_action():
    im, d = new_icon()
    d.ellipse([48, 48, 208, 208], outline=WHITE, width=10)
    d.line([(92, 132), (120, 160)], fill=TEAL, width=12)
    d.line([(120, 160), (172, 96)], fill=TEAL, width=12)
    im.save("img/pp_action.png")

def ic_p_mesures():
    im, d = new_icon()
    d.line([(56, 200), (204, 200)], fill=WHITE, width=8)
    d.line([(56, 200), (56, 56)], fill=WHITE, width=8)
    d.line([(64, 164), (104, 124), (142, 142), (198, 76)], fill=TEAL,
           width=10)
    d.ellipse([188, 66, 208, 86], fill=TEAL)
    im.save("img/pp_mesures.png")

def ic_p_analyse():
    im, d = new_icon()
    d.ellipse([72, 72, 168, 168], outline=WHITE, width=11)
    d.line([(164, 164), (206, 206)], fill=WHITE, width=12)
    d.line([(96, 132), (118, 108), (134, 124), (148, 100)], fill=TEAL,
           width=8)
    im.save("img/pp_analyse.png")

def ic_p_reco():
    im, d = new_icon()
    d.ellipse([84, 56, 172, 144], outline=WHITE, width=10)
    d.line([(112, 152), (144, 152)], fill=WHITE, width=8)
    d.line([(114, 168), (142, 168)], fill=WHITE, width=8)
    d.line([(118, 184), (138, 184)], fill=WHITE, width=8)
    d.line([(128, 84), (128, 116)], fill=TEAL, width=9)
    d.line([(112, 100), (144, 100)], fill=TEAL, width=9)
    im.save("img/pp_reco.png")

for f in (ic_sensor_temp, ic_sensor_ph, ic_sensor_turb, ic_sensor_niv,
          ic_sensor_feed, ic_p_bassin, ic_p_capteur, ic_p_alerte,
          ic_p_action, ic_p_mesures, ic_p_analyse, ic_p_reco):
    f()
print("pictos OK")
print("TOUT OK v5")
