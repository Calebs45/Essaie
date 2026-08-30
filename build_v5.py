#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AquaPilot — Refonte v3 (12 slides)
Règle : une slide = une idée = un visuel dominant = un message mémorisable.
Hiérarchie : titre 34 pt / sous-titre 20-26 / texte 16-20 / annotation 12-15.
Captures réelles en mode clair = preuves produit.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image, ImageDraw

# ---------------------------------------------------------------- palette
CARD    = RGBColor(0x0E, 0x2B, 0x46)
CARD2   = RGBColor(0x12, 0x33, 0x52)
BORDER  = RGBColor(0x1F, 0x4A, 0x6B)
BORDER2 = RGBColor(0x2A, 0x5C, 0x84)
TEAL    = RGBColor(0x22, 0xC8, 0xB8)
BLUE    = RGBColor(0x4C, 0x9A, 0xE8)
GREEN   = RGBColor(0x46, 0xD0, 0x92)
AMBER   = RGBColor(0xF2, 0xA9, 0x3B)
CORAL   = RGBColor(0xF0, 0x6A, 0x58)
WHITE   = RGBColor(0xF2, 0xF7, 0xFB)
MUTED   = RGBColor(0xA3, 0xBE, 0xD2)
FAINT   = RGBColor(0x6E, 0x8C, 0xA3)
DARKTXT = RGBColor(0x06, 0x1B, 0x2C)
PHANTOM = RGBColor(0x44, 0x62, 0x7C)

FONT = "Carlito"
MX = 0.55
CW = 13.333 - 2 * MX

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# ---------------------------------------------------------------- helpers
def _set_font(run, size, color, bold=False, italic=False, spc=None):
    f = run.font
    f.name = FONT
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    if spc is not None:
        run._r.get_or_add_rPr().set("spc", str(spc))

def slide_new():
    s = prs.slides.add_slide(BLANK)
    s.shapes.add_picture("img/bg_dark.png", 0, 0, prs.slide_width,
                         prs.slide_height)
    return s

def box(s, x, y, w, h, text, size=12, color=WHITE, bold=False, italic=False,
        align=PP_ALIGN.LEFT, spc=None, anchor=MSO_ANCHOR.TOP, wrap=True,
        line_spacing=None):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, ln in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if line_spacing:
            p.line_spacing = line_spacing
        r = p.add_run()
        r.text = ln
        _set_font(r, size, color, bold, italic, spc)
    return tb

def runs_box(s, x, y, w, h, runs, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    for t, sz, c, b, sp in runs:
        r = p.add_run()
        r.text = t
        _set_font(r, sz, c, b, False, sp)
    return tb

def card(s, x, y, w, h, fill=CARD, border=BORDER, line_w=1.0, adj=0.08,
         border_color=None):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(x), Inches(y), Inches(w), Inches(h))
    try:
        sh.adjustments[0] = adj
    except Exception:
        pass
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = border_color if border_color else border
    sh.line.width = Pt(line_w)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.12)
    tf.margin_top = tf.margin_bottom = Inches(0.06)
    return sh

def card_center_text(sh, lines, anchor=MSO_ANCHOR.MIDDLE, line_spacing=None,
                     space_before=0):
    tf = sh.text_frame
    tf.vertical_anchor = anchor
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        if line_spacing:
            p.line_spacing = line_spacing
        if ln.get("sb") or (space_before and i > 0):
            p.space_before = Pt(ln.get("sb", space_before))
        r = p.add_run()
        r.text = ln["t"]
        _set_font(r, ln.get("s", 12), ln.get("c", WHITE), ln.get("b", False),
                  False, ln.get("spc"))
    return sh

def hline(s, x, y, w, color=BORDER, thick=1.2):
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                            Inches(w), Pt(thick))
    ln.fill.solid(); ln.fill.fore_color.rgb = color
    ln.line.fill.background(); ln.shadow.inherit = False
    return ln

def vline(s, x, y, h, color=BORDER, thick=1.2):
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                            Pt(thick), Inches(h))
    ln.fill.solid(); ln.fill.fore_color.rgb = color
    ln.line.fill.background(); ln.shadow.inherit = False
    return ln

def chevron(s, x, y, w=0.22, h=0.20, color=TEAL):
    sh = s.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x), Inches(y),
                            Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = color
    sh.line.fill.background(); sh.shadow.inherit = False
    return sh

def circle_node(s, x, y, d, num, edge=TEAL, num_color=TEAL, size=11,
                fill_color=CARD, line_w=1.3):
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y),
                            Inches(d), Inches(d))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill_color
    sh.line.color.rgb = edge; sh.line.width = Pt(line_w)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = num
    _set_font(r, size, num_color, bold=True)
    return sh

STAGES = ["BASSIN", "DONNÉE", "COMPRÉHENSION", "DÉCISION", "ACTION"]

def logo(s):
    """Pastille AquaPilot, coin haut droit, taille constante (slides de contenu)."""
    s.shapes.add_picture("img/logo.png", Inches(12.50), Inches(0.24),
                         Inches(0.36), Inches(0.36))


def footer(s, n, active=None, path=True):
    if path:
        runs = []
        for i, st in enumerate(STAGES):
            is_act = (st == active)
            runs.append((st, 8 if is_act else 7.5,
                         TEAL if is_act else FAINT, is_act,
                         120 if is_act else 60))
            if i < 4:
                runs.append(("  →  ", 7.5, PHANTOM, False, None))
        runs_box(s, 0.0, 7.12, 13.333, 0.3, runs, align=PP_ALIGN.CENTER)
    box(s, 12.10, 7.12, 0.68, 0.3, f"{n:02d} / 12", size=8, color=FAINT,
        align=PP_ALIGN.RIGHT)

def header(s, kicker, title):
    box(s, MX, 0.34, 10.0, 0.3, kicker.upper(), size=11, color=TEAL,
        bold=True, spc=240)
    box(s, MX - 0.02, 0.58, 12.2, 0.68, title, size=34, color=WHITE,
        bold=True)

def set_notes(s, text):
    s.notes_slide.notes_text_frame.text = text

def slot_frame(s, x, y, w, h, label):
    """Slot de capture propre (à remplacer par la vraie capture)."""
    cd = card(s, x, y, w, h, fill=RGBColor(0x0B, 0x24, 0x3C),
              border=BORDER2, adj=0.05, line_w=1.2)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    _set_font(r, 10.5, PHANTOM, bold=True, spc=160)
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(4)
    r = p2.add_run(); r.text = "capture AquaPilot"
    _set_font(r, 8, RGBColor(0x3A, 0x55, 0x6C), False)

# photo station large format (S10)
def _station_wide():
    out = "img/v3_station_wide.png"
    im = Image.open("img/station_closeup.png").convert("RGB")
    c = im.crop((150, 60, 1150, 660))
    w, h = c.size
    a = 3.55 / 1.32
    if w / h > a:
        nw = int(h * a)
        c = c.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
    else:
        nh = int(w / a)
        c = c.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    c = c.resize((497, 185), Image.LANCZOS)
    mask = Image.new("L", c.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 496, 184], radius=16,
                                           fill=255)
    o = Image.new("RGBA", c.size, (0, 0, 0, 0))
    o.paste(c, (0, 0)); o.putalpha(mask)
    o.save(out)
_station_wide()

# ================================================================ SLIDE 1
s = slide_new()
s.shapes.add_picture("img/v2_hero_full.png", 0, 0, prs.slide_width,
                     prs.slide_height)
s.shapes.add_picture("img/v5_cover_scrim.png", 0, 0, prs.slide_width,
                     prs.slide_height)
s.shapes.add_picture("img/logo.png", Inches(0.70), Inches(0.95),
                     Inches(0.62), Inches(0.62))
s.shapes.add_picture("img/title_gradient.png", Inches(1.50), Inches(1.01),
                     Inches(3.95), Inches(3.95 * 236 / 1256))
box(s, 0.70, 2.35, 6.20, 0.75, "DU BASSIN", size=40, color=WHITE,
    bold=True, spc=280)
box(s, 0.70, 3.05, 6.20, 0.75, "À LA DÉCISION", size=40, color=TEAL,
    bold=True, spc=280)
box(s, 0.70, 4.10, 5.60, 1.05,
    "Plateforme intelligente de supervision et d'aide à la décision pour la pisciculture",
    size=15.5, color=MUTED, italic=True, line_spacing=1.2)
box(s, 0.70, 5.90, 5.60, 0.3, "CAMEROUN  —  AOÛT  2026", size=11,
    color=TEAL, bold=True, spc=300)
set_notes(s, """POURQUOI CETTE SLIDE — Poser en 30 secondes : AquaPilot, pisciculture, Cameroun, terrain. Le slogan « Du bassin à la décision » est la vraie signature du projet.

CE QU'IL FAUT DIRE — « AquaPilot est une plateforme de supervision et d'aide à la décision pour la pisciculture, conçue au Cameroun. Le système vit au bord du bassin et transforme ce que le bassin produit en décision. »

CE QU'IL FAUT MONTRER — La photo : le bassin, l'exploitant, la station. Pointer la station. Le slogan porte le reste.

TRANSITION — « Voici le plan de la présentation. »""")

# ================================================================ SLIDE 2
s = slide_new()
header(s, "Soutenance", "Plan de présentation")
s.shapes.add_picture("img/v2_wave.png", Inches(0.55), Inches(3.30),
                     Inches(12.23), Inches(1.02))
logo(s)
box(s, 0.20, 1.94, 1.50, 0.30, "BASSIN", size=10, color=TEAL, bold=True,
    spc=200, align=PP_ALIGN.CENTER)
box(s, 11.63, 1.94, 1.50, 0.30, "ACTION", size=10, color=GREEN, bold=True,
    spc=200, align=PP_ALIGN.CENTER)
box(s, 12.80, 3.52, 0.45, 0.40, "→", size=16, color=GREEN, bold=True,
    align=PP_ALIGN.CENTER)
steps = [
    ("PROBLÈME", "MESURER", "ic_probleme"),
    ("SOLUTION", "SUPERVISER", "ic_solution"),
    ("SYSTÈME", "CONNECTER", "ic_esp32"),
    ("DÉVELOPPEMENT", "CONSTRUIRE", "ic_cle"),
    ("DÉCISION", "COMPRENDRE", "ic_decision"),
    ("DÉMONSTRATION", "POUVER", "ic_play"),
    ("ÉTAT ACTUEL", "QUALIFIER", "ic_gauge"),
    ("ÉQUIPE", "RÉALISER", "ic_equipe"),
    ("CONCLUSION", "AGIR", "ic_cible"),
]
x0, x1 = 0.95, 12.38
n = len(steps)
for i, (lab, word, ic) in enumerate(steps):
    cx = x0 + (x1 - x0) * i / (n - 1)
    s.shapes.add_picture(f"img/{ic}.png", Inches(cx - 0.31), Inches(2.02),
                         Inches(0.62), Inches(0.62))
    hl = i in (0, 5, 8)
    circle_node(s, cx - 0.25, 3.54, 0.50, f"{i + 1:02d}",
                edge=TEAL if hl else BORDER2,
                num_color=TEAL if hl else MUTED, size=10.5)
    box(s, cx - 0.78, 4.14, 1.56, 0.3, lab, size=9.5, color=WHITE,
        bold=True, align=PP_ALIGN.CENTER, line_spacing=0.95)
    box(s, cx - 0.78, 4.48, 1.56, 0.35, word, size=12.5,
        color=TEAL if hl else MUTED, bold=True, align=PP_ALIGN.CENTER,
        spc=100)
footer(s, 2)
set_notes(s, """POURQUOI CETTE SLIDE — Donner le plan en 20 secondes, sans paragraphe : neuf étapes du canevas, chacune = un pictogramme, un numéro, un verbe d'accompagnement.

CE QU'IL FAUT DIRE — « Nous partons du problème, nous présentons la solution, le matériel et les technologies, les étapes de développement, le fonctionnement de la décision, la démonstration, l'évolution du projet, l'équipe et la conclusion — un chemin qui va du bassin à l'action. »

CE QU'IL FAUT MONTRER — Balayer la timeline de gauche à droite.

TRANSITION — « Commençons par le problème. »""")

# ================================================================ SLIDE 3
s = slide_new()
header(s, "Le problème", "Mesurer ne suffit pas.")
logo(s)
s.shapes.add_picture("img/v2_farm.png", Inches(MX), Inches(1.35),
                     Inches(5.37), Inches(4.55))
params = [("Température", TEAL, "ps_temp"), ("pH", BLUE, "ps_ph"),
          ("Turbidité", AMBER, "ps_turb"), ("Niveau d'eau", GREEN, "ps_niv"),
          ("Réserve d'aliment", WHITE, "ps_feed")]
for i, (lab, c, ic) in enumerate(params):
    yy = 1.60 + i * 0.52
    cd = card(s, 3.85, yy, 1.95, 0.42, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    s.shapes.add_picture(f"img/{ic}.png", Inches(3.95), Inches(yy + 0.09),
                         Inches(0.24), Inches(0.24))
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.42)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
bx, bw = 6.35, 6.43
cx = bx + bw / 2
# 1 — DONNÉE
b1 = card(s, bx, 1.50, bw, 1.02, fill=CARD, border=TEAL, adj=0.10,
          line_w=1.3)
card_center_text(b1, [{"t": "DONNÉE", "s": 16, "c": TEAL, "b": True,
                       "spc": 180},
                      {"t": "La mesure existe, les valeurs arrivent.",
                       "s": 10.5, "c": MUTED}], space_before=3)
box(s, cx - 0.15, 2.56, 0.3, 0.25, "↓", size=14, color=CORAL, bold=True,
    align=PP_ALIGN.CENTER)
# 2 — INCERTITUDE (la rupture, fortement marquée)
b2 = card(s, bx, 2.88, bw, 1.42, fill=RGBColor(0x23, 0x1A, 0x24),
          border=CORAL, adj=0.08, line_w=2.0)
q = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(bx + 0.35), Inches(3.14),
                       Inches(0.90), Inches(0.90))
q.fill.solid(); q.fill.fore_color.rgb = RGBColor(0x2F, 0x1D, 0x26)
q.line.color.rgb = CORAL; q.line.width = Pt(2.2)
q.shadow.inherit = False
tf = q.text_frame
tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "?"
_set_font(r, 40, CORAL, bold=True)
box(s, bx + 1.45, 3.06, bw - 1.70, 0.4, "INCERTITUDE", size=14,
    color=CORAL, bold=True, spc=200)
box(s, bx + 1.45, 3.52, bw - 1.70, 0.4, "UNE MESURE ≠ UNE DÉCISION",
    size=11.5, color=WHITE, bold=True, spc=60)
box(s, bx + 1.45, 3.90, bw - 1.70, 0.32, "Quand agir ?   Que faire ?",
    size=10, color=MUTED, spc=40)
box(s, cx - 0.15, 4.34, 0.3, 0.25, "↓", size=14, color=CORAL, bold=True,
    align=PP_ALIGN.CENTER)
# 3 — DÉCISION
b4 = card(s, bx, 4.66, bw, 1.02, fill=CARD, border=GREEN, adj=0.10,
          line_w=1.3)
card_center_text(b4, [{"t": "DÉCISION", "s": 16, "c": GREEN, "b": True,
                       "spc": 180},
                      {"t": "Situation, priorité, action.", "s": 10.5,
                       "c": MUTED}], space_before=3)
# phrase finale, très forte
box(s, MX, 6.22, CW, 0.45,
    "Le véritable enjeu est de savoir quand agir et quoi faire.", size=20,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER)
footer(s, 3, active="BASSIN")
set_notes(s, """POURQUOI CETTE SLIDE — Montrer le vrai problème : la mesure existe, mais son interprétation opérationnelle manque.

CE QU'IL FAUT DIRE — « Au Cameroun, l'exploitation suit la température, le pH, la turbidité, le niveau d'eau et la réserve d'aliment. La mesure existe, les valeurs arrivent. Mais il y a une incertitude : une valeur seule ne dit ni ce qui se passe, ni quand agir, ni quoi faire. »

CE QU'IL FAUT MONTRER — La photo, les cinq repères, le bloc « Une mesure ≠ une décision » dans la zone d'incertitude, puis le chemin : DONNÉE (fluide), INCERTITUDE (s'arrêter sur le point d'interrogation), DÉCISION. Lire le message final à voix haute.

TRANSITION — « Notre réponse : AquaPilot relie la mesure à l'action. »""")

# ================================================================ SLIDE 4
s = slide_new()
header(s, "La solution", "AquaPilot relie la mesure à l'action")
logo(s)
box(s, 0.0, 1.40, 13.333, 0.32, "AQUAPILOT", size=13, color=TEAL,
    bold=True, align=PP_ALIGN.CENTER, spc=400)
lanes = [
    (1.84, "TEMPS RÉEL", TEAL,
     [("BASSIN", "pp_bassin", CARD, BORDER, WHITE),
      ("MESURE", "pp_capteur", CARD, BORDER, WHITE),
      ("ALERTE", "pp_alerte", CARD, TEAL, WHITE),
      ("ACTION", "pp_action", GREEN, GREEN, DARKTXT)]),
    (2.84, "HISTORIQUE", BLUE,
     [("MESURES", "pp_mesures", CARD, BORDER, WHITE),
      ("ANALYSE", "pp_analyse", CARD, BLUE, WHITE),
      ("RECOMMANDATION", "pp_reco", CARD, BLUE, WHITE),
      ("ACTION", "pp_action", GREEN, GREEN, DARKTXT)]),
]
cw_ = 2.05
gap_ = 0.30
xs = 2.25
for ly, lab, c, chips in lanes:
    box(s, 0.75, ly + 0.10, 1.45, 0.3, lab, size=9.5, color=c, bold=True,
        spc=140)
    for j, (clab, ic, fc, bc, tc) in enumerate(chips):
        xx = xs + j * (cw_ + gap_)
        cd = card(s, xx, ly, cw_, 0.52, fill=fc, border=bc, adj=0.5,
                  line_w=1.2)
        s.shapes.add_picture(f"img/{ic}.png", Inches(xx + 0.13),
                             Inches(ly + 0.13), Inches(0.26), Inches(0.26))
        tf = cd.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.47)
        tf.margin_right = Inches(0.10)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run(); r.text = clab
        _set_font(r, 9.5 if len(clab) > 10 else 10.5, tc, bold=True,
                  spc=40)
        if j < 3:
            box(s, xx + cw_, ly + 0.06, gap_, 0.4, "→", size=13,
                color=FAINT, bold=True, align=PP_ALIGN.CENTER)
# les deux preuves : ce que le système reçoit / ce qu'il produit
box(s, 0.56, 3.52, 5.92, 0.3, "CE QU'IL REÇOIT", size=9.5, color=TEAL,
    bold=True, spc=160)
box(s, 6.84, 3.52, 5.92, 0.3, "CE QU'IL PRODUIT", size=9.5, color=TEAL,
    bold=True, spc=160)
s.shapes.add_picture("img/v4_cap_recu.png", Inches(0.56), Inches(3.86),
                     Inches(5.92), Inches(3.10))
s.shapes.add_picture("img/v4_cap_produit.png", Inches(6.84), Inches(3.86),
                     Inches(5.92), Inches(3.10))
footer(s, 4, active="DONNÉE")
set_notes(s, """POURQUOI CETTE SLIDE — Slide clé : AquaPilot fait deux choses distinctes — réagir en temps réel, décider sur l'historique — et le jury doit voir ce que le système reçoit et ce qu'il produit.

CE QU'IL FAUT DIRE — « AquaPilot relie la mesure à l'action, sur deux voies. En temps réel : une mesure est reçue, si la situation est importante, une alerte est émise. Sur l'historique : plusieurs mesures sont analysées et une recommandation est proposée. À gauche, ce que le système reçoit : les dernières données des bassins. À droite, ce qu'il produit : des actions concrètes, ici : vérifier le pH du bassin. »

CE QU'IL FAUT MONTRER — Les deux voies dans l'ordre, puis la capture « ce qu'il reçoit », puis la capture « ce qu'il produit » (pointer la recommandation « Vérifier le pH du bassin »).

TRANSITION — « D'où vient la donnée ? Du dispositif. »""")

# ================================================================ SLIDE 5
s = slide_new()
header(s, "Matériel & technologies · 1/2", "La donnée naît dans le bassin")
logo(s)
s.shapes.add_picture("img/v2_station.png", Inches(3.37), Inches(1.30),
                     Inches(6.59), Inches(4.90))
left_pills = [("Température", 2.05, "ps_temp"), ("pH", 2.95, "ps_ph"),
              ("Turbidité", 3.85, "ps_turb")]
right_pills = [("Niveau", 2.45, "ps_niv"), ("Aliment", 3.35, "ps_feed")]
for lab, yy, ic in left_pills:
    cd = card(s, 0.35, yy, 2.00, 0.44, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    s.shapes.add_picture(f"img/{ic}.png", Inches(0.47), Inches(yy + 0.10),
                         Inches(0.24), Inches(0.24))
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.42)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
    hline(s, 2.35, yy + 0.22, 1.02, color=BORDER2, thick=1.0)
for lab, yy, ic in right_pills:
    cd = card(s, 10.43, yy, 2.00, 0.44, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    s.shapes.add_picture(f"img/{ic}.png", Inches(10.55), Inches(yy + 0.10),
                         Inches(0.24), Inches(0.24))
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.42)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
    hline(s, 9.96, yy + 0.22, 0.47, color=BORDER2, thick=1.0)
runs_box(s, 0.0, 6.42, 13.333, 0.4,
         [("ESP32", 15, TEAL, True, 120), ("   →   ", 15, FAINT, True, None),
          ("QUAFIRMWARE", 15, WHITE, True, 120), ("   →   ", 15, FAINT, True,
                                                 None),
          ("Transmission", 15, WHITE, True, 120)], align=PP_ALIGN.CENTER)
footer(s, 5, active="BASSIN")
set_notes(s, """POURQUOI CETTE SLIDE — Première moitié de la rubrique « Matériel & technologies » : présenter la station comme un objet réel, simple, installé au bord du bassin. Slide essentiellement photographique (80 % visuel).

CE QU'IL FAUT DIRE — « La donnée naît dans le bassin. La station mesure cinq grandeurs : température, pH, turbidité, niveau, réserve d'aliment. Tout est porté par un ESP32 qui exécute QUAFIRMWARE et transmet les mesures. »

CE QU'IL FAUT MONTRER — La grande photo (boîtier, câblage, sondes, eau), les annotations, puis la ligne ESP32 → QUAFIRMWARE → Transmission.

À NE PAS DIRE — Les identifiants techniques (TEMP-001 etc.) : réservés aux questions. Pas d'oxygène dissous comme capteur de la station.

TRANSITION — « Voici comment tout communique, du bassin à l'exploitant. »""")

# ================================================================ SLIDE 6
s = slide_new()
header(s, "Matériel & technologies · 2/2", "Du bassin à la plateforme")
logo(s)
cols = [
    ("img/v3_v_bassin.png", None, "BASSIN", WHITE, "Capteurs"),
    ("img/v3_v_station.png", None, "STATION", BLUE,
     "ESP32 + QUAFIRMWARE"),
    (None, "ic_internet", "RÉSEAU", BLUE, "Wi-Fi · HTTPS"),
    ("img/v3_cap_cell.png", None, "AQUAPILOT", TEAL,
     "FastAPI · MySQL · React"),
    ("img/v3_v_user.png", None, "UTILISATEUR", GREEN,
     "Supervision à distance"),
]
n = 5
cw_ = 2.30
gap_ = (CW - n * cw_) / (n - 1)
for i, (img, ic, tit, c, desc) in enumerate(cols):
    xx = MX + i * (cw_ + gap_)
    box(s, xx, 1.44, cw_, 0.3, f"0{i + 1}", size=12, color=c, bold=True,
        spc=100)
    if img:
        s.shapes.add_picture(img, Inches(xx), Inches(1.78), Inches(cw_),
                             Inches(1.80))
    else:
        card(s, xx, 1.78, cw_, 1.80, fill=CARD, border=BORDER, adj=0.08)
        s.shapes.add_picture(f"img/{ic}.png",
                             Inches(xx + cw_ / 2 - 0.46), Inches(2.22),
                             Inches(0.92), Inches(0.92))
    box(s, xx, 3.70, cw_, 0.34, tit, size=13.5, color=c, bold=True, spc=100,
        align=PP_ALIGN.CENTER)
    box(s, xx, 4.06, cw_, 0.6, desc, size=10, color=MUTED,
        align=PP_ALIGN.CENTER, line_spacing=1.05)
    if i < n - 1:
        chevron(s, xx + cw_ + gap_ / 2 - 0.11, 2.52, w=0.22, h=0.22,
                color=TEAL if i in (2, 3) else BORDER2)
box(s, MX, 4.72, CW, 0.26, "LES TECHNOLOGIES", size=8.5, color=FAINT,
    bold=True, align=PP_ALIGN.CENTER, spc=200)
tech = ["ESP32", "QUAFIRMWARE", "Wi-Fi", "HTTPS", "FastAPI", "MySQL",
        "React"]
tw_ = [0.72, 1.24, 0.72, 0.78, 0.88, 0.78, 0.78]
tgap = 0.16
tx = (13.333 - (sum(tw_) + tgap * 6)) / 2
for t, w_ in zip(tech, tw_):
    tg = card(s, tx, 5.00, w_, 0.44, fill=CARD2, border=BORDER2, adj=0.5,
              line_w=0.9)
    tf = tg.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = t
    _set_font(r, 9, WHITE, bold=True, spc=40)
    tx += w_ + tgap
box(s, MX, 5.80, CW, 0.4,
    "Le bassin reste sur le terrain. L'information reste accessible à "
    "distance.", size=15, color=TEAL, bold=True, align=PP_ALIGN.CENTER)
footer(s, 6, active="DONNÉE")
set_notes(s, """POURQUOI CETTE SLIDE — Seconde moitié de la rubrique « Matériel & technologies » : rendre évident le parcours de la donnée en 5 étapes numérotées, avec un grand visuel concret à chaque étape.

CE QU'IL FAUT DIRE — « 01 : dans le bassin, les capteurs mesurent. 02 : la station — un ESP32 avec QUAFIRMWARE — prépare la mesure. 03 : elle la transmet par Wi-Fi, en HTTPS. 04 : AquaPilot l'analyse et produit décisions et recommandations. 05 : l'exploitant consulte à distance. Le bassin reste sur le terrain ; l'information reste accessible à distance. »

CE QU'IL FAUT MONTRER — Les cinq colonnes dans l'ordre ; insister sur la capture réelle dans la colonne AquaPilot.

TRANSITION — « Un système comme celui-ci se construit couche par couche. »""")

# ================================================================ SLIDE 7
s = slide_new()
header(s, "Développement", "Construit couche par couche")
logo(s)
steps = [
    ("01", "MODÉLISER", "Le métier", "ic_modele"),
    ("02", "CONNECTER", "Le dispositif", "ic_esp32"),
    ("03", "TRANSMETTRE", "Le réseau", "ic_reseau"),
    ("04", "STOCKER", "Les données", "ic_bdd"),
    ("05", "INTERPRÉTER", "La décision", "ic_decision"),
    ("06", "SUPERVISER", "L'interface", "ic_interface"),
]
x0, x1 = 1.0, 12.33
n = 6
cw_ = 1.94
gap_ = (CW - n * cw_) / (n - 1)
hline(s, x0, 3.06, x1 - x0, color=BORDER2, thick=1.4)
for i, (num, lab, sub, ic) in enumerate(steps):
    cx = x0 + (x1 - x0) * i / (n - 1)
    box(s, cx - 0.5, 1.62, 1.0, 0.3, num, size=12, color=TEAL, bold=True,
        align=PP_ALIGN.CENTER, spc=100)
    s.shapes.add_picture(f"img/{ic}.png", Inches(cx - 0.40), Inches(1.94),
                         Inches(0.80), Inches(0.80))
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.09),
                             Inches(2.97), Inches(0.18), Inches(0.18))
    dot.fill.solid(); dot.fill.fore_color.rgb = TEAL
    dot.line.color.rgb = RGBColor(0x08, 0x14, 0x22)
    dot.line.width = Pt(1.5); dot.shadow.inherit = False
    xx = MX + i * (cw_ + gap_)
    box(s, xx, 3.30, cw_, 0.36, lab, size=13, color=WHITE, bold=True,
        align=PP_ALIGN.CENTER, spc=80)
    box(s, xx, 3.68, cw_, 0.3, sub, size=9.5, color=FAINT,
        align=PP_ALIGN.CENTER, spc=80)
# frise à direction évidente — terrain → système → intelligence → interface
box(s, 3.04, 4.08, 1.55, 0.28, "TERRAIN", size=10, color=TEAL, bold=True,
    spc=120)
box(s, 4.89, 4.08, 1.60, 0.28, "SYSTÈME", size=10, color=BLUE, bold=True,
    spc=120)
box(s, 6.79, 4.08, 1.75, 0.28, "INTELLIGENCE", size=10, color=TEAL,
    bold=True, spc=120)
box(s, 8.84, 4.08, 1.60, 0.28, "INTERFACE", size=10, color=GREEN, bold=True,
    spc=120)
for chx in (4.64, 6.54, 8.59, 10.55):
    chevron(s, chx, 4.14, w=0.16, h=0.16, color=FAINT)
# bloc preuves, très visible
pb = card(s, 2.42, 4.52, 8.50, 1.90, fill=CARD, border=BORDER, adj=0.07,
          line_w=1.3)
runs_box(s, 2.70, 4.74, 3.50, 0.9,
         [("138 ", 58, TEAL, True, None), ("TESTS", 20, WHITE, True, 160)],
         align=PP_ALIGN.CENTER)
box(s, 2.70, 5.78, 3.50, 0.5, "Tests unitaires & intégration", size=12.5,
    color=MUTED, align=PP_ALIGN.CENTER)
vline(s, 6.42, 4.87, 1.20, color=BORDER, thick=1.0)
box(s, 6.85, 5.12, 2.45, 0.35, "✓", size=16, color=GREEN, bold=True,
    align=PP_ALIGN.CENTER)
box(s, 6.75, 5.50, 2.65, 0.55, "Build frontend vérifié", size=12, color=WHITE,
    bold=True, align=PP_ALIGN.CENTER)
vline(s, 9.55, 4.87, 1.20, color=BORDER, thick=1.0)
box(s, 9.90, 5.12, 0.7, 0.35, "✓", size=16, color=GREEN, bold=True,
    align=PP_ALIGN.CENTER)
box(s, 9.75, 5.50, 2.45, 0.55, "Syntaxe Python vérifiée", size=12,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)
footer(s, 7, active="DONNÉE")
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que la construction est ordonnée (6 étapes) et la prouver par des faits vérifiables, sans chiffres internes.

CE QU'IL FAUT DIRE — « Le développement a suivi six étapes : modéliser le métier, connecter le dispositif, transmettre, stocker, interpréter, superviser. Et l'ensemble est vérifié : 138 tests, unitaires et d'intégration, build frontend vérifié, syntaxe Python vérifiée. »

CE QU'IL FAUT MONTRER — Les six icônes dans l'ordre, puis le bloc de preuves (s'arrêter sur « 138 TESTS »).

À NE PAS AFFICHER NI DIRE — Les chiffres internes (migrations, lots, lignes de code).

TRANSITION — « Le cœur du système, c'est la décision. »""")

# ================================================================ SLIDE 8
s = slide_new()
header(s, "Fonctionnement de la décision", "Comment AquaPilot décide")
logo(s)
# chaîne de décision — 7 étapes
steps_ = ["PLUSIEURS MESURES", "HISTORIQUE", "TENDANCE", "CONTEXTE",
          "SITUATION IDENTIFIÉE", "PRIORITÉ", "ACTION"]
cw_ = 1.58
gap_ = 0.205
xs = (13.333 - (7 * cw_ + 6 * gap_)) / 2
for j, lab_ in enumerate(steps_):
    xx = xs + j * (cw_ + gap_)
    cd = card(s, xx, 1.50, cw_, 0.50,
              fill=GREEN if j == 6 else CARD,
              border=GREEN if j == 6 else BORDER, adj=0.5, line_w=1.2)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab_
    _set_font(r, 8, DARKTXT if j == 6 else WHITE, bold=True, spc=10)
    if j < 6:
        box(s, xx + cw_, 1.54, gap_, 0.4, "→", size=12, color=FAINT,
            bold=True, align=PP_ALIGN.CENTER)
# gauche : le signal, annoté
ch_im = Image.open("img/v2_chart_ph.png")
ratio = ch_im.size[1] / ch_im.size[0]
ch_w = 4.10
ch_h = ch_w * ratio
box(s, MX, 2.16, ch_w, 0.3, "LE SIGNAL OBSERVÉ", size=9.5, color=FAINT,
    bold=True, spc=150, align=PP_ALIGN.CENTER)
s.shapes.add_picture("img/v2_chart_ph.png", Inches(MX), Inches(2.50),
                     Inches(ch_w), Inches(ch_h))
b1 = card(s, MX + 0.12, 2.62, 1.55, 0.34,
          fill=RGBColor(0x0A, 0x22, 0x38), border=GREEN, adj=0.5,
          line_w=1.0)
card_center_text(b1, [{"t": "SITUATION STABLE", "s": 8.5, "c": GREEN,
                       "b": True, "spc": 60}])
b2 = card(s, MX + 1.80, 2.62, 1.95, 0.34,
          fill=RGBColor(0x0A, 0x22, 0x38), border=AMBER, adj=0.5,
          line_w=1.0)
card_center_text(b2, [{"t": "ÉVOLUTION PRÉOCCUPANTE", "s": 8.5, "c": AMBER,
                       "b": True, "spc": 50}])
# droite : l'exemple réel — la recommandation est le résultat final
dx, dw = 9.00, 13.333 - MX - 9.00
box(s, dx, 2.16, dw, 0.3, "LE RÉSULTAT", size=9.5, color=FAINT, bold=True,
    spc=150, align=PP_ALIGN.CENTER)
dec = card(s, dx, 2.50, dw, ch_h, fill=CARD2, border=GREEN, adj=0.06,
           line_w=1.5)
tf = dec.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "EXEMPLE RÉEL"
_set_font(r, 10.5, GREEN, bold=True, spc=200)
p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(14)
r = p2.add_run()
r.text = ("Vérifiez le pH du bassin puis contrôlez les conditions de "
          "traitement de l'eau.")
_set_font(r, 16, WHITE)
p2.line_spacing = 1.25
p3 = tf.add_paragraph()
p3.alignment = PP_ALIGN.CENTER
p3.space_before = Pt(14)
r = p3.add_run(); r.text = "→  action proposée"
_set_font(r, 10.5, GREEN, bold=True)
chevron(s, 7.05, 4.10, w=0.22, h=0.22, color=GREEN)
box(s, MX, 6.48, 7.30, 0.3,
    "La recommandation est le résultat final de cette chaîne.", size=11,
    color=MUTED, align=PP_ALIGN.CENTER)
footer(s, 8, active="DÉCISION")
set_notes(s, """POURQUOI CETTE SLIDE — La question du jury : « Comment AquaPilot décide-t-il ? » Réponse en deux couches : le principe (la chaîne de 7 étapes), puis la preuve (l'exemple réel) — sans jamais exposer les variables internes.

CE QU'IL FAUT DIRE — « AquaPilot ne décide jamais à partir d'une mesure isolée. Il en regarde plusieurs, les place dans l'historique, évalue la tendance et le contexte, identifie la situation, la priorise — et seulement alors il produit une action. Regardez l'exemple réel : sur ce graphique du pH, une situation stable devient une évolution préoccupante ; à la fin de la chaîne, AquaPilot produit cette recommandation : vérifier le pH du bassin puis contrôler les conditions de traitement de l'eau. »

CE QU'IL FAUT MONTRER — Balayer la chaîne de gauche à droite, puis pointer les deux zones du graphique (stable, puis évolution préoccupante) et lire la recommandation à voix haute.

À NE PAS DIRE — « L'IA prédit la mortalité », « le système apprend tout seul », ou tout nom de variable interne (critique_max, avertissement_max, 20.888…).

TRANSITION — « Tout cela, nous ne l'expliquons pas : nous le montrons. »""")

# ================================================================ SLIDE 9
s = slide_new()
header(s, "La preuve", "Démonstration")
logo(s)
box(s, MX, 1.30, CW, 0.30, "Du bassin à la décision", size=13, color=MUTED,
    align=PP_ALIGN.CENTER, spc=100)
labels = ["STATION", "MESURE", "ALERTE", "RECOMMANDATION", "RAPPORT"]
n = 5
cw_ = 2.30
gap_ = (CW - n * cw_) / (n - 1)
for i, lab in enumerate(labels):
    xx = MX + i * (cw_ + gap_)
    runs_box(s, xx, 1.66, cw_, 0.36,
             [(f"{i + 1}  ", 13, TEAL, True, None),
              (lab, 12, WHITE, True, 60)], align=PP_ALIGN.CENTER)
    if i < n - 1:
        box(s, xx + cw_, 1.62, gap_, 0.4, "→", size=16, color=TEAL,
            bold=True, align=PP_ALIGN.CENTER)
frames = ["img/v3_station_sq.png", "img/v3_cap_mesure.png",
          "img/v3_cap_alerte.png", "img/v4_cap_reco.png",
          "img/v4_cap_rapport.png"]
for i, img in enumerate(frames):
    xx = MX + i * (cw_ + gap_)
    s.shapes.add_picture(img, Inches(xx), Inches(2.16), Inches(cw_),
                         Inches(2.40))
box(s, MX, 5.45, CW, 0.6,
    "Nous allons maintenant vérifier ce parcours sur le système réel.",
    size=15, color=TEAL, bold=True, align=PP_ALIGN.CENTER)
footer(s, 9, active="ACTION")
set_notes(s, """POURQUOI CETTE SLIDE — Le point culminant : préparer la démonstration sans la remplacer. Cinq visuels réels, une phrase. La démo se fait ensuite hors du PowerPoint.

CE QU'IL FAUT DIRE — « Nous passons maintenant au fonctionnement réel. Une donnée entre, une décision exploitable ressort. Voici le parcours que je vais montrer en direct : la station, la mesure reçue, l'alerte, la recommandation, le rapport. »

CE QU'IL FAUT MONTRER (script, 2-3 minutes, 8 temps) :
1. Dispositif — « Voici le dispositif dans le bassin. »
2. Mesure — faire apparaître une valeur normale qui évolue.
3. Modification — déclencher le changement (dispositif ou Wokwi).
4. Transmission — montrer l'arrivée de la mesure dans AquaPilot.
5. Alerte — « Une alerte vient d'être générée parce qu'une situation importante vient d'être détectée. »
6. Recommandation — « Le système ne s'arrête pas au constat : il indique ce qu'il recommande de faire. »
7. Analyse — ouvrir l'historique réel : évolution, tendance, synthèse.
8. Rapport — montrer le rapport généré.

À NE PAS DIRE — « performances validées sur le terrain », « déjà déployé dans plusieurs fermes ».

TRANSITION — « La démonstration est terminée ; où en est le projet ? »""")

# ================================================================ SLIDE 10
s = slide_new()
header(s, "Évolution", "Évolution du projet")
logo(s)
cols = [
    ("01", "ic_check", "RÉALISÉ", GREEN,
     ["Station", "Transmission", "Plateforme", "Stockage", "Alertes",
      "Analyse", "Recommandations", "Rapports"], True),
    ("02", "ic_gauge", "EN QUALIFICATION", AMBER,
     ["Essais longue durée", "Calibration", "Fiabilité", "Réseau local"],
     False),
    ("03", "ic_cible", "SUITE", BLUE,
     ["Déploiement reproductible", "Robustesse", "Maintenance",
      "Industrialisation"], False),
]
n = 3
cw_ = 3.95
gap_ = 0.19
cy, chh = 1.50, 5.05
for i, (num_, ic, tag, c, items, has_photo) in enumerate(cols):
    xx = MX + i * (cw_ + gap_)
    cd = card(s, xx, cy, cw_, chh, fill=CARD, border=BORDER, adj=0.05,
              line_w=1.2, border_color=BORDER2)
    box(s, xx + 0.22, cy + 0.24, 0.80, 0.55, num_, size=21, color=c,
        bold=True, spc=60)
    s.shapes.add_picture(f"img/{ic}.png", Inches(xx + 1.02), Inches(cy + 0.30),
                         Inches(0.48), Inches(0.48))
    box(s, xx + 1.60, cy + 0.30, cw_ - 1.80, 0.5, tag, size=13, color=c,
        bold=True, spc=80, anchor=MSO_ANCHOR.MIDDLE)
    hline(s, xx + 0.25, cy + 1.02, cw_ - 0.50, color=BORDER, thick=1.0)
    if has_photo:
        for j, it in enumerate(items):
            c_, r_ = j % 2, j // 2
            ix = xx + 0.28 + c_ * 1.85
            iy = cy + 1.25 + r_ * 0.52
            box(s, ix, iy, 0.26, 0.3, "✓", size=11, color=c, bold=True)
            box(s, ix + 0.28, iy - 0.02, 1.52, 0.5, it, size=10.5,
                color=WHITE, line_spacing=1.0)
        s.shapes.add_picture("img/v3_station_wide.png", Inches(xx + 0.20),
                             Inches(cy + 3.55), Inches(3.55), Inches(1.32))
    else:
        for j, it in enumerate(items):
            iy = cy + 1.30 + j * 0.66
            box(s, xx + 0.30, iy, 0.26, 0.3, "·", size=14, color=c,
                bold=True)
            box(s, xx + 0.60, iy - 0.03, cw_ - 0.9, 0.55, it, size=11,
                color=MUTED, line_spacing=1.0)
box(s, MX, 6.72, CW, 0.3,
    "Fonctionnel aujourd'hui  →  qualification terrain  →  déploiement "
    "robuste", size=12.5, color=TEAL, bold=True, align=PP_ALIGN.CENTER,
    spc=60)
footer(s, 10, active="COMPRÉHENSION")
set_notes(s, """POURQUOI CETTE SLIDE — Répondre au canevas « Évolution : de quoi avez-vous encore besoin, qu'est-ce qui reste à faire ? » — honnêtement et précisément.

CE QU'IL FAUT DIRE — « L'évolution du projet. Déjà réalisé : station, transmission, plateforme, stockage, alertes, analyse, recommandations, rapports — c'est ce que vous venez de voir, et c'est la station réelle que vous voyez ici. En qualification : essais longue durée, calibration, fiabilité, réseau local. Et la suite : un déploiement reproductible, robuste, maintainable, puis l'industrialisation. »

CE QU'IL FAUT MONTRER — Les trois colonnes dans l'ordre, avec un geste progressif.

À NE PAS DIRE — « déjà déployé dans plusieurs fermes », « performances validées sur le terrain ». Dire : développé, techniquement validé, démontré — qualification terrain en cours.

TRANSITION — « Un tel système est le fruit d'une équipe. »""")

# ================================================================ SLIDE 11
s = slide_new()
header(s, "Équipe", "L'équipe AquaPilot")
logo(s)
roles = [
    ("DÉVELOPPEMENT IOT", TEAL, "ESP32 · capteurs · firmware",
     "team_sil1"),
    ("DÉVELOPPEMENT\nPLATEFORME", BLUE, "API · base de données · plateforme",
     "team_sil2"),
    ("DÉCISION & DONNÉES", GREEN, "Analyse · décision · recommandations",
     "team_sil3"),
    ("INTERFACE & VALIDATION", AMBER, "Interface · tests · validation",
     "team_sil4"),
]
n = 4
cw_ = (CW - 3 * 0.16) / n
cy, chh = 1.50, 4.90
for i, (tit, c, line, sil) in enumerate(roles):
    xx = MX + i * (cw_ + 0.16)
    cd = card(s, xx, cy, cw_, chh, fill=CARD, border=BORDER, adj=0.05,
              line_w=1.2)
    fw = 2.45
    s.shapes.add_picture(f"img/{sil}.png", Inches(xx + (cw_ - fw) / 2),
                         Inches(cy + 0.25), Inches(fw), Inches(fw))
    box(s, xx + 0.15, cy + 2.88, cw_ - 0.30, 0.78, tit, size=11.5, color=c,
        bold=True, align=PP_ALIGN.CENTER, line_spacing=1.05, spc=80)
    hline(s, xx + cw_ / 2 - 0.30, cy + 3.78, 0.60, color=c, thick=1.4)
    box(s, xx + 0.15, cy + 3.95, cw_ - 0.30, 0.85, line, size=9.5,
        color=MUTED, align=PP_ALIGN.CENTER, line_spacing=1.2)
box(s, MX, 6.55, CW, 0.3,
    "Chaque rôle couvre une couche du système — du bassin à l'interface.",
    size=10.5, color=FAINT, align=PP_ALIGN.CENTER)
footer(s, 11)
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que l'équipe est structurée autour des couches du système. Les portraits sont des silhouettes provisoires : remplacer par les photos réelles et ajouter les noms avant la soutenance.

CE QU'IL FAUT DIRE — « L'équipe couvre quatre rôles. Le développement IoT : ESP32, capteurs, firmware. Le développement plateforme : API, base de données, intégration. Les données et la décision : analyse, règles, recommandations. L'interface et la validation : interface, tests, démonstration. » (nommer chaque membre).

TRANSITION — « Un dernier mot. »""")

# ================================================================ SLIDE 12
s = slide_new()
s.shapes.add_picture("img/v2_hero_full.png", 0, 0, prs.slide_width,
                     prs.slide_height)
ov = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width,
                        prs.slide_height)
ov.fill.solid()
ov.fill.fore_color.rgb = RGBColor(0x04, 0x10, 0x1E)
ov.line.fill.background()
ov.shadow.inherit = False
solidFill = ov.fill._xPr.find(qn("a:solidFill"))
srgb = solidFill.find(qn("a:srgbClr"))
alpha = srgb.makeelement(qn("a:alpha"), {"val": "78000"})
srgb.append(alpha)
s.shapes.add_picture("img/logo.png", Inches(13.333 / 2 - 0.31),
                     Inches(1.75), Inches(0.62), Inches(0.62))
box(s, 0.9, 2.62, 11.53, 0.7, "DU BASSIN À LA DÉCISION", size=34,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER, spc=200)
box(s, 0.9, 3.55, 11.53, 0.5, "MESURER.   COMPRENDRE.   AGIR.", size=16,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER, spc=220)
footer(s, 12, active="ACTION")
set_notes(s, """POURQUOI CETTE SLIDE — Refermer sur la promesse exacte, sans rien ajouter : AquaPilot, du bassin à la décision.

CE QU'IL FAUT DIRE — « AquaPilot transforme la donnée du bassin en décision exploitable. Pour conclure : mesurer, comprendre, agir. Le développement fonctionnel est réalisé, la démonstration vous l'a montré, et l'étape suivante est la qualification terrain. Du bassin à la décision. Merci. »

CE QU'IL FAUT MONTRER — La slide en elle-même ; laisser la phrase « Du bassin à la décision » poser, puis ouvrir les questions.

À NE PAS DIRE — Aucune projection de chiffre économique, aucun déploiement industriel affirmé.

FIN — Accueillir les questions en reprenant le vocabulaire du deck : mesure, situation, alerte, analyse, recommandation, action.""")

prs.save("AquaPilot_Presentation_Finale.pptx")
print("AquaPilot_Presentation_Finale.pptx (v3) — 12 slides enregistrées")
