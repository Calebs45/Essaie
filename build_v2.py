#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AquaPilot — Refonte v2 (12 slides)
Principe : une idée + un visuel fort + quelques éléments de lecture.
60-70 % visuel / 30-40 % texte. Thème bleu nuit / turquoise / Carlito.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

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
    """runs : liste de (texte, taille, couleur, gras, spc)."""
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

def card_center_text(sh, lines, anchor=MSO_ANCHOR.MIDDLE, line_spacing=None):
    tf = sh.text_frame
    tf.vertical_anchor = anchor
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        if line_spacing:
            p.line_spacing = line_spacing
        r = p.add_run()
        r.text = ln["t"]
        _set_font(r, ln.get("s", 12), ln.get("c", WHITE), ln.get("b", False),
                  False, ln.get("spc"))
    return sh

def hline(s, x, y, w, color=BORDER, thick=1.2):
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                            Inches(w), Pt(thick))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()
    ln.shadow.inherit = False
    return ln

def vline(s, x, y, h, color=BORDER, thick=1.2):
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                            Pt(thick), Inches(h))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()
    ln.shadow.inherit = False
    return ln

def chevron(s, x, y, w=0.22, h=0.20, color=TEAL):
    sh = s.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x), Inches(y),
                            Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    sh.shadow.inherit = False
    return sh

def circle_node(s, x, y, d, num, edge=TEAL, num_color=TEAL, size=11,
                fill_color=CARD, line_w=1.3):
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y),
                            Inches(d), Inches(d))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    sh.line.color.rgb = edge
    sh.line.width = Pt(line_w)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = num
    _set_font(r, size, num_color, bold=True)
    return sh

STAGES = ["BASSIN", "DONNÉE", "COMPRÉHENSION", "DÉCISION", "ACTION"]

def footer(s, n, active=None):
    runs = []
    for i, st in enumerate(STAGES):
        is_act = (st == active)
        runs.append((st, 8 if is_act else 7.5,
                     TEAL if is_act else FAINT, is_act, 120 if is_act else 60))
        if i < 4:
            runs.append(("  →  ", 7.5, PHANTOM, False, None))
    runs_box(s, 0.0, 7.10, 13.333, 0.3, runs, align=PP_ALIGN.CENTER)
    box(s, 12.10, 7.10, 0.68, 0.3, f"{n:02d} / 12", size=8, color=FAINT,
        align=PP_ALIGN.RIGHT)

def header(s, kicker, title):
    box(s, MX, 0.34, 10.0, 0.3, kicker.upper(), size=11, color=TEAL,
        bold=True, spc=240)
    box(s, MX - 0.02, 0.60, 12.2, 0.62, title, size=28, color=WHITE,
        bold=True)

def set_notes(s, text):
    s.notes_slide.notes_text_frame.text = text

# ------------------------------------------------------------- captures
CAP_DIR = {}

def find_capture(keywords, seen):
    cands = []
    for d in ("uploads", "img"):
        if not os.path.isdir(d):
            continue
        for f in os.listdir(d):
            if not f.lower().endswith((".png", ".jpg", ".jpeg")):
                continue
            p = os.path.join(d, f)
            if p in seen:
                continue
            base = f.lower()
            if any(k in base for k in keywords):
                cands.append(p)
    cands.sort()
    if cands:
        seen.add(cands[0])
        return cands[0]
    return None

def prep_capture(src, tag, tw_in, th_in):
    """Recadre la capture réelle sur le format du cadre, coins arrondis."""
    out = f"img/cap_{tag}.png"
    im = Image.open(src).convert("RGB")
    w, h = im.size
    a = tw_in / th_in
    if w / h > a:
        nw = int(h * a)
        im = im.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
    else:
        nh = int(w / a)
        im = im.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    im = im.resize((int(tw_in * 140), int(th_in * 140)), Image.LANCZOS)
    mask = Image.new("L", im.size, 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, im.size[0] - 1, im.size[1] - 1], radius=26, fill=255)
    o = Image.new("RGBA", im.size, (0, 0, 0, 0))
    o.paste(im, (0, 0))
    o.putalpha(mask)
    o.save(out)
    return out

def capture_frame(s, x, y, w, h, label, src=None, tag=None):
    """Cadre de capture : image réelle si fournie, sinon slot propre."""
    if src:
        prepped = prep_capture(src, tag or label, w, h)
        s.shapes.add_picture(prepped, Inches(x), Inches(y), Inches(w),
                             Inches(h))
    else:
        cd = card(s, x, y, w, h, fill=RGBColor(0x0B, 0x24, 0x3C),
                  border=BORDER2, adj=0.05, line_w=1.2)
        tf = cd.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        _set_font(r, 11, PHANTOM, bold=True, spc=180)
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(4)
        r = p2.add_run()
        r.text = "capture AquaPilot"
        _set_font(r, 8.5, RGBColor(0x3A, 0x55, 0x6C), False)

# ================================================================ SLIDE 1
s = slide_new()
s.shapes.add_picture("img/v2_hero_fade.png", Inches(5.20), 0,
                     Inches(8.13), Inches(7.5))
box(s, 0.62, 1.32, 6.5, 0.3, "CAMEROUN  —  AOÛT 2026", size=11, color=TEAL,
    bold=True, spc=300)
s.shapes.add_picture("img/title_gradient.png", Inches(0.60), Inches(1.66),
                     Inches(7.40), Inches(7.40 * 236 / 1256))
box(s, 0.62, 3.26, 6.60, 0.95,
    "Plateforme intelligente de supervision et d'aide à la décision\npour la pisciculture",
    size=17.5, color=WHITE, line_spacing=1.15)
hline(s, 0.62, 4.62, 0.36, TEAL, 1.8)
box(s, 1.12, 4.47, 6.4, 0.4, "DU BASSIN À LA DÉCISION", size=15,
    color=TEAL, bold=True, spc=360)
footer(s, 1)
set_notes(s, """POURQUOI CETTE SLIDE — Poser en 30 secondes : AquaPilot, pisciculture, Cameroun, terrain. Une seule image, une seule phrase.

CE QU'IL FAUT DIRE — « AquaPilot est une plateforme de supervision et d'aide à la décision pour la pisciculture, conçue au Cameroun. Le système vit au bord du bassin et transforme ce que le bassin produit en décision. Tout tient en une phrase : du bassin à la décision. »

CE QU'IL FAUT MONTRER — La photo : le bassin, l'exploitant, la station. Pointer la station sur l'image. Ne rien lire d'autre.

TRANSITION — « Voici le parcours que nous allons vous proposer. »""")

# ================================================================ SLIDE 2
s = slide_new()
header(s, "Le parcours", "Notre parcours")
s.shapes.add_picture("img/v2_wave.png", Inches(0.55), Inches(3.28),
                     Inches(12.23), Inches(1.02))
labels = [("PROBLÈME", "MESURER"), ("SOLUTION", "SUPERVISER"),
          ("SYSTÈME", "CONNECTER"), ("DÉVELOPPEMENT", "CONSTRUIRE"),
          ("DÉCISION", "COMPRENDRE"), ("DÉMONSTRATION", "POUVER"),
          ("ÉTAT ACTUEL", "QUALIFIER"), ("ÉQUIPE", "RÉALISER"),
          ("CONCLUSION", "AGIR")]
x0, x1 = 0.95, 12.38
n = len(labels)
for i, (lab, word) in enumerate(labels):
    cx = x0 + (x1 - x0) * i / (n - 1)
    d = 0.46
    hl = i in (0, 5, 8)
    circle_node(s, cx - d / 2, 3.53, d, f"{i + 1:02d}",
                edge=TEAL if hl else BORDER2,
                num_color=TEAL if hl else MUTED, size=10.5)
    box(s, cx - 0.78, 2.55, 1.56, 0.85, lab, size=9.5, color=WHITE,
        bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    box(s, cx - 0.78, 4.30, 1.56, 0.35, word, size=12,
        color=TEAL if hl else MUTED, bold=True, align=PP_ALIGN.CENTER,
        spc=120)
footer(s, 2)
set_notes(s, """POURQUOI CETTE SLIDE — Donner le plan en 20 secondes, sans un seul paragraphe : neuf étapes, chacune résumée par un verbe.

CE QU'IL FAUT DIRE — « Nous partons du problème, nous présentons la solution et le système, la façon dont nous l'avons construit, comment AquaPilot décide, puis la démonstration, l'état du projet, l'équipe et la conclusion. »

CE QU'IL FAUT MONTRER — Balayer la ligne de gauche à droite. Ne pas commenter chaque case.

TRANSITION — « Commençons par le problème. »""")

# ================================================================ SLIDE 3
s = slide_new()
header(s, "Le problème", "Mesurer ne suffit pas.")
s.shapes.add_picture("img/v2_farm.png", Inches(MX), Inches(1.42),
                     Inches(5.90), Inches(5.00))
params = [("Température", TEAL), ("pH", BLUE), ("Turbidité", AMBER),
          ("Niveau d'eau", GREEN), ("Réserve d'aliment", WHITE)]
for i, (lab, c) in enumerate(params):
    yy = 1.72 + i * 0.52
    cd = card(s, 4.28, yy, 2.02, 0.42, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, c, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 11, WHITE, bold=True)
# colonne droite : MESURE / RUPTURE / COMPRENDRE / AGIR
bx, bw = 6.85, 5.93
b1 = card(s, bx, 1.55, bw, 0.92, fill=CARD, border=TEAL, adj=0.10,
          line_w=1.3)
card_center_text(b1, [{"t": "MESURE", "s": 15, "c": TEAL, "b": True,
                       "spc": 180},
                      {"t": "Les valeurs arrivent", "s": 10, "c": MUTED}])
box(s, bx + bw / 2 - 0.2, 2.47, 0.4, 0.25, "↓", size=13, color=CORAL,
    align=PP_ALIGN.CENTER)
b2 = card(s, bx, 2.78, bw, 0.52, fill=CARD, border=CORAL, adj=0.5,
          line_w=1.5)
card_center_text(b2, [{"t": "RUPTURE", "s": 12.5, "c": CORAL, "b": True,
                       "spc": 300}])
box(s, bx + bw / 2 - 0.2, 3.30, 0.4, 0.25, "↓", size=13, color=CORAL,
    align=PP_ALIGN.CENTER)
b3 = card(s, bx, 3.61, bw, 0.92, fill=CARD, border=AMBER, adj=0.10,
          line_w=1.3)
card_center_text(b3, [{"t": "COMPRENDRE", "s": 15, "c": AMBER, "b": True,
                       "spc": 180},
                      {"t": "Savoir ce qui se passe", "s": 10,
                       "c": MUTED}])
box(s, bx + bw / 2 - 0.2, 4.53, 0.4, 0.25, "↓", size=13, color=FAINT,
    align=PP_ALIGN.CENTER)
b4 = card(s, bx, 4.84, bw, 0.92, fill=CARD, border=GREEN, adj=0.10,
          line_w=1.3)
card_center_text(b4, [{"t": "AGIR", "s": 15, "c": GREEN, "b": True,
                       "spc": 180},
                      {"t": "Décider, puis agir", "s": 10, "c": MUTED}])
# message final
box(s, MX, 6.44, CW, 0.34, "Le problème n'est pas de mesurer.", size=15.5,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)
box(s, MX, 6.78, CW, 0.34,
    "Le problème est de savoir quand agir et quoi faire.", size=15.5,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER)
footer(s, 3, active="BASSIN")
set_notes(s, """POURQUOI CETTE SLIDE — Montrer le vrai problème : la rupture entre mesure et action, pas le manque de mesure.

CE QU'IL FAUT DIRE — « Au Cameroun, l'exploitation suit la température, le pH, la turbidité, le niveau d'eau et la réserve d'aliment. Elle mesure, donc. Mais entre la mesure et l'action, il y a une rupture : une valeur seule ne dit ni ce qui se passe, ni quand agir, ni quoi faire. »

CE QU'IL FAUT MONTRER — La photo de l'exploitation, les cinq repères, puis la colonne : MESURE (fluide), RUPTURE (bloquant, insister), COMPRENDRE, AGIR. Terminer par le message du bas, lu à voix haute.

TRANSITION — « Notre réponse : AquaPilot relie la mesure à l'action. »""")

# ================================================================ SLIDE 4
s = slide_new()
header(s, "La solution", "AquaPilot relie la mesure à l'action")
# diagramme 2 voies
ch = 0.62
chips = [
    (0.55, 2.95, 1.35, "BASSIN", WHITE, None, CARD),
    (2.30, 2.95, 1.35, "MESURE", WHITE, None, CARD),
    (4.35, 1.95, 1.50, "ALERTE", WHITE, TEAL, CARD),
    (4.35, 4.10, 1.50, "ANALYSE", WHITE, BLUE, CARD),
    (6.15, 4.10, 1.80, "RECOMMANDATION", WHITE, BLUE, CARD),
    (6.10, 2.95, 1.50, "ACTION", DARKTXT, GREEN, GREEN),
]
for xx, yy, ww, lab, tc, bc, fc in chips:
    cd = card(s, xx, yy, ww, ch, fill=fc,
              border=bc if bc else BORDER, adj=0.5,
              line_w=1.2 if bc else 1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5 if len(lab) > 8 else 11.5, tc, bold=True, spc=60)
box(s, 1.95, 3.06, 0.32, 0.4, "→", size=15, color=FAINT, bold=True)
# voie temps réel (haut)
vline(s, 3.95, 2.26, 1.00, color=TEAL, thick=1.6)
hline(s, 3.95, 2.26, 0.40, color=TEAL, thick=1.6)
hline(s, 5.85, 2.26, 1.00, color=TEAL, thick=1.6)
vline(s, 6.85, 2.26, 0.69, color=TEAL, thick=1.6)
box(s, 6.71, 2.60, 0.3, 0.3, "↓", size=13, color=TEAL, bold=True)
box(s, 4.35, 1.60, 1.5, 0.3, "TEMPS RÉEL", size=9, color=TEAL, bold=True,
    spc=140)
# voie historique (bas)
vline(s, 3.95, 3.26, 1.15, color=BLUE, thick=1.6)
hline(s, 3.95, 4.41, 0.40, color=BLUE, thick=1.6)
box(s, 5.85, 4.25, 0.32, 0.4, "→", size=15, color=FAINT, bold=True)
box(s, 6.71, 3.68, 0.3, 0.3, "↑", size=13, color=BLUE, bold=True)
box(s, 4.35, 4.87, 1.5, 0.3, "HISTORIQUE", size=9, color=BLUE, bold=True,
    spc=140)
# capture à droite
cap_src = find_capture(["globale", "main", "vue", "home", "accueil"],
                       set())
capture_frame(s, 8.35, 1.70, 4.43, 3.30, "VUE GLOBALE", src=cap_src,
              tag="vue")
box(s, 8.35, 5.08, 4.43, 0.3,
    "État des bassins · alertes · données reçues", size=9, color=FAINT,
    align=PP_ALIGN.CENTER)
# message final
box(s, MX, 6.30, CW, 0.4,
    "AquaPilot ne se contente pas de collecter une donnée : il aide à "
    "comprendre la situation et à décider quoi faire.", size=13.5,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER)
footer(s, 4, active="DONNÉE")
set_notes(s, """POURQUOI CETTE SLIDE — Slide clé : montrer en une image que AquaPilot fait deux choses distinctes : en temps réel (mesure → alerte) et sur l'historique (mesures → analyse → recommandation).

CE QU'IL FAUT DIRE — « AquaPilot relie la mesure à l'action, sur deux voies. En temps réel : une mesure est reçue, si la situation est importante, une alerte est émise. Sur l'historique : plusieurs mesures sont analysées, et une recommandation est proposée. Dans les deux cas, l'objectif est le même : aider l'exploitant à décider. »

CE QU'IL FAUT MONTRER — Le diagramme : partir de BASSIN/MESURE, suivre la voie TEMPS RÉEL jusqu'à ALERTE, puis la voie HISTORIQUE jusqu'à RECOMMANDATION, et converger sur ACTION. Puis montrer la capture de la vue globale.

TRANSITION — « Voyons d'où vient la donnée : le dispositif. »""")

# ================================================================ SLIDE 5
s = slide_new()
header(s, "Le dispositif", "La donnée naît dans le bassin")
s.shapes.add_picture("img/v2_station.png", Inches(3.12), Inches(1.28),
                     Inches(7.10), Inches(5.28))
# annotations
left_pills = [("Température", 1.95), ("pH", 2.85), ("Turbidité", 3.75)]
right_pills = [("Niveau d'eau", 2.35), ("Réserve d'aliment", 3.25)]
for lab, yy in left_pills:
    cd = card(s, 0.40, yy, 2.00, 0.44, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, TEAL, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
    hline(s, 2.40, yy + 0.22, 0.72, color=BORDER2, thick=1.0)
for lab, yy in right_pills:
    cd = card(s, 10.93, yy, 2.00, 0.44, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, TEAL, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
    hline(s, 10.22, yy + 0.22, 0.71, color=BORDER2, thick=1.0)
# 3 chips bas
chips = [("ESP32", 1.30, TEAL), ("QUAFIRMWARE", 1.95, WHITE),
         ("Transmission des mesures", 2.75, WHITE)]
tot_w = 1.30 + 1.95 + 2.75 + 2 * 0.22
xx = 6.67 - tot_w / 2
for lab, ww, c in chips:
    cd = card(s, xx, 6.62, ww, 0.40, fill=CARD, border=BORDER2, adj=0.5,
              line_w=1.1)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 10, c, bold=True, spc=80)
    xx += ww + 0.22
footer(s, 5, active="BASSIN")
set_notes(s, """POURQUOI CETTE SLIDE — Présenter la station comme un objet réel, simple, installé au bord du bassin. La slide est essentiellement photographique.

CE QU'IL FAUT DIRE — « La donnée naît dans le bassin. La station mesure cinq grandeurs : la température, le pH, la turbidité, le niveau d'eau et la réserve d'aliment. Tout est porté par un ESP32 qui exécute QUAFIRMWARE et transmet les mesures. »

CE QU'IL FAUT MONTRER — La grande photo de la station, pointer les annotations autour, puis la ligne ESP32 / QUAFIRMWARE / Transmission des mesures.

À NE PAS DIRE — Les identifiants techniques (TEMP-001 etc.) sont réservés aux questions détaillées, pas au déroulé. Pas d'oxygène dissous présenté comme capteur de la station.

TRANSITION — « Voici comment tout communique, du bassin à l'exploitant. »""")

# ================================================================ SLIDE 6
s = slide_new()
header(s, "Architecture", "Du bassin à la plateforme")
cols = [
    ("img/v2_bassin.png", "BASSIN", WHITE, "Les capteurs mesurent", None),
    ("img/v2_station_sm.png", "STATION", BLUE, "L'ESP32 prépare la mesure",
     None),
    (None, "INTERNET", BLUE, "Transport sécurisé", "internet"),
    (None, "AQUAPILOT", TEAL, "Analyse et décision", "cap"),
    ("img/v2_user.png", "UTILISATEUR", GREEN, "Consultation à distance",
     None),
]
n = 5
cw = 2.28
gap = (CW - n * cw) / (n - 1)
for i, (img, tit, c, desc, kind) in enumerate(cols):
    xx = MX + i * (cw + gap)
    if img:
        s.shapes.add_picture(img, Inches(xx), Inches(1.62), Inches(cw),
                             Inches(1.44))
    elif kind == "internet":
        cd = card(s, xx, 1.62, cw, 1.44, fill=CARD, border=BORDER, adj=0.08)
        s.shapes.add_picture("img/ic_internet.png",
                             Inches(xx + cw / 2 - 0.40), Inches(1.62 + 0.32),
                             Inches(0.80), Inches(0.80))
    else:
        cap_src = find_capture(["globale", "main", "vue", "home", "accueil"],
                               set())
        capture_frame(s, xx, 1.62, cw, 1.44, "VUE GLOBALE", src=None,
                      tag="vue6")
    box(s, xx, 3.22, cw, 0.34, tit, size=13, color=c, bold=True, spc=100,
        align=PP_ALIGN.CENTER)
    box(s, xx, 3.60, cw, 0.6, desc, size=10, color=MUTED,
        align=PP_ALIGN.CENTER, line_spacing=1.05)
    if i < n - 1:
        chevron(s, xx + cw + gap / 2 - 0.11, 2.24, w=0.22, h=0.22,
                color=TEAL if i in (2, 3) else BORDER2)
box(s, MX, 4.70, CW, 0.3,
    "ESP32  ·  Wi-Fi  ·  HTTPS  ·  FastAPI  ·  MySQL  ·  React", size=9.5,
    color=FAINT, align=PP_ALIGN.CENTER, spc=80)
box(s, MX, 6.20, CW, 0.4,
    "Le bassin reste sur le terrain. L'information reste accessible à "
    "distance.", size=14, color=TEAL, bold=True, align=PP_ALIGN.CENTER)
footer(s, 6, active="DONNÉE")
set_notes(s, """POURQUOI CETTE SLIDE — Rendre évident le parcours de la donnée en 5 étapes, avec des visuels concrets à chaque étape.

CE QU'IL FAUT DIRE — « Dans le bassin, les capteurs mesurent. La station — un ESP32 avec QUAFIRMWARE — prépare la mesure et l'envoie en HTTPS. AquaPilot la reçoit, l'analyse, et produit décisions et recommandations. L'exploitant consulte depuis son téléphone ou son ordinateur, à distance. Le bassin reste sur le terrain ; l'information reste accessible à distance. »

CE QU'IL FAUT MONTRER — Parcourir les 5 colonnes de gauche à droite, en s'arrêtant sur la colonne AquaPilot (turquoise) et sur le visuel de l'utilisateur à distance.

TRANSITION — « Un système comme celui-ci ne se fait pas d'un coup : il se construit couche par couche. »""")

# ================================================================ SLIDE 7
s = slide_new()
header(s, "Développement", "Construit couche par couche")
steps = [
    ("1", "Modéliser", "Modèle", "ic_modele"),
    ("2", "Connecter", "IoT", "ic_esp32"),
    ("3", "Transmettre", "Réseau", "ic_reseau"),
    ("4", "Stocker", "Données", "ic_bdd"),
    ("5", "Interpréter", "Décision", "ic_decision"),
    ("6", "Superviser", "Interface", "ic_interface"),
]
x0, x1 = 1.0, 12.33
n = 6
cw = 1.94
gap = (CW - n * cw) / (n - 1)
hline(s, x0, 2.86, x1 - x0, color=BORDER2, thick=1.4)
for i, (num, lab, sub, ic) in enumerate(steps):
    cx = x0 + (x1 - x0) * i / (n - 1)
    s.shapes.add_picture(f"img/{ic}.png", Inches(cx - 0.42), Inches(1.66),
                         Inches(0.84), Inches(0.84))
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.09),
                             Inches(2.77), Inches(0.18), Inches(0.18))
    dot.fill.solid(); dot.fill.fore_color.rgb = TEAL
    dot.line.color.rgb = RGBColor(0x08, 0x14, 0x22)
    dot.line.width = Pt(1.5)
    dot.shadow.inherit = False
    xx = MX + i * (cw + gap)
    runs_box(s, xx, 3.12, cw, 0.36,
             [(num + "  ", 13, TEAL, True, None),
              (lab, 12.5, WHITE, True, 60)], align=PP_ALIGN.CENTER)
    box(s, xx, 3.52, cw, 0.3, sub, size=9, color=FAINT,
        align=PP_ALIGN.CENTER, spc=80)
# preuve
pb = card(s, 2.42, 4.55, 8.50, 1.55, fill=CARD, border=BORDER, adj=0.10,
          line_w=1.2)
card_center_text(pb, [
    {"t": "138 tests unitaires et d'intégration", "s": 16, "c": TEAL,
     "b": True},
    {"t": "Build frontend vérifié   ·   Syntaxe Python vérifiée", "s": 10,
     "c": FAINT},
], line_spacing=1.3)
footer(s, 7, active="DONNÉE")
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que la construction est ordonnée (6 étapes, une icône forte chacune) et la prouver par des faits vérifiables, sans chiffres marketing.

CE QU'IL FAUT DIRE — « Le développement a suivi six étapes : modéliser le métier, connecter le IoT, transmettre, stocker, interpréter, superviser. Et l'ensemble est vérifié : 138 tests unitaires et d'intégration, build frontend vérifié, syntaxe Python vérifiée. »

CE QU'IL FAUT MONTRER — Les six icônes dans l'ordre, puis la bande de preuve.

À NE PAS AFFICHER NI DIRE — Les chiffres internes de construction (migrations, lots, lignes de code) : sans valeur pour le jury.

TRANSITION — « Le cœur du système, c'est la décision. »""")

# ================================================================ SLIDE 8
s = slide_new()
header(s, "Décision & données", "AquaPilot ne regarde pas une mesure isolée")
# gauche : graphique
ch_im = Image.open("img/v2_chart_ph.png")
ratio = ch_im.size[1] / ch_im.size[0]
ch_w = 3.85
ch_h = ch_w * ratio
s.shapes.add_picture("img/v2_chart_ph.png", Inches(MX), Inches(1.62),
                     Inches(ch_w), Inches(ch_h))
cap = card(s, MX + 0.55, 1.62 + ch_h + 0.18, 2.75, 0.46, fill=CARD,
           border=AMBER, adj=0.5, line_w=1.2)
tf = cap.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "Évolution préoccupante"
_set_font(r, 10.5, AMBER, bold=True)
# centre : entrées → moteur → sorties
ex, ew = 4.75, 3.90
entries = ["Valeur", "Historique", "Tendance", "Durée", "Qualité",
           "Contexte"]
ewc, ehh = 1.80, 0.50
for i, lab in enumerate(entries):
    c_, r_ = i % 2, i // 2
    xx = ex + c_ * (ewc + 0.10)
    yy = 1.62 + r_ * (ehh + 0.12)
    cd = card(s, xx, yy, ewc, ehh, fill=CARD, border=BORDER, adj=0.22)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.10)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 8, TEAL, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
box(s, ex + ew / 2 - 0.15, 3.44, 0.3, 0.25, "↓", size=13, color=TEAL,
    bold=True, align=PP_ALIGN.CENTER)
mot = card(s, ex, 3.74, ew, 0.98, fill=CARD2, border=TEAL, adj=0.10,
           line_w=1.6)
card_center_text(mot, [
    {"t": "MOTEUR D'AIDE À LA DÉCISION", "s": 12, "c": TEAL, "b": True,
     "spc": 100},
    {"t": "règles · contexte · historique", "s": 9, "c": MUTED},
])
box(s, ex + ew / 2 - 0.15, 4.78, 0.3, 0.25, "↓", size=13, color=TEAL,
    bold=True, align=PP_ALIGN.CENTER)
outs = [("Situation", WHITE, BORDER2), ("Gravité", WHITE, BORDER2),
        ("Action recommandée", DARKTXT, GREEN)]
for i, (lab, tc, bc) in enumerate(outs):
    yy = 5.06 + i * 0.54
    cd = card(s, ex, yy, ew, 0.46, fill=GREEN if i == 2 else CARD,
              border=bc, adj=0.5, line_w=1.2)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 11, tc, bold=True)
# droite : la décision concrète
dx, dw = 9.05, 13.333 - MX - 9.05
dec = card(s, dx, 1.62, dw, 4.90, fill=CARD2, border=GREEN, adj=0.06,
           line_w=1.5)
tf = dec.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "RECOMMANDATION"
_set_font(r, 10.5, GREEN, bold=True, spc=200)
p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(10)
r = p2.add_run()
r.text = ("Vérifiez le pH du bassin puis contrôlez les conditions de "
          "traitement de l'eau.")
_set_font(r, 15.5, WHITE, bold=False)
p2.line_spacing = 1.2
p3 = tf.add_paragraph()
p3.alignment = PP_ALIGN.CENTER
p3.space_before = Pt(10)
r = p3.add_run(); r.text = "→  action proposée"
_set_font(r, 10, GREEN, bold=True)
# flèches zones
chevron(s, 4.48, 4.05, w=0.22, h=0.22, color=TEAL)
chevron(s, 8.76, 4.05, w=0.22, h=0.22, color=GREEN)
footer(s, 8, active="DÉCISION")
set_notes(s, """POURQUOI CETTE SLIDE — Montrer, avec un vrai exemple, ce que produit le moteur : pas de l'architecture abstraite, mais une décision concrète lisible par un exploitant.

CE QU'IL FAUT DIRE — « AquaPilot ne regarde jamais une mesure isolée. Le moteur d'aide à la décision reçoit la valeur, l'historique, la tendance, la durée, la qualité de la mesure et le contexte. Regardez l'exemple : le pH du bassin monte pendant 72 heures, l'évolution est préoccupante, et la recommandation est claire : vérifier le pH du bassin puis contrôler les conditions de traitement de l'eau. Le moteur produit toujours la même chaîne : situation, gravité, action recommandée. »

CE QU'IL FAUT MONTRER — Le graphique (montrer la pente), la carte « Évolution préoccupante », le moteur, puis la recommandation lue à voix haute.

À NE PAS DIRE — « L'IA prédit la mortalité », « le système apprend tout seul ». Dire : le moteur d'aide à la décision interprète les mesures à partir de règles, de contexte et d'historique.

TRANSITION — « Tout cela, nous ne l'expliquons pas : nous le montrons. »""")

# ================================================================ SLIDE 9
s = slide_new()
header(s, "La preuve", "Démonstration — du bassin à la décision")
frames = [
    ("img/v2_station_sm.png", "STATION", None, None),
    (None, "MESURE", None, ["mesure", "donnee", "donnée", "data"]),
    (None, "ALERTE", None, ["alert"]),
    (None, "RECOMMANDATION", None, ["reco"]),
    (None, "RAPPORT", None, ["rapport", "report"]),
]
n = 5
cw = 2.28
gap = (CW - n * cw) / (n - 1)
fh = 1.44
for i, (img, lab, _, kws) in enumerate(frames):
    xx = MX + i * (cw + gap)
    if img:
        s.shapes.add_picture(img, Inches(xx), Inches(1.50), Inches(cw),
                             Inches(fh))
    else:
        src = find_capture(kws, set())
        capture_frame(s, xx, 1.50, cw, fh, lab, src=src, tag=f"d{i}")
    runs_box(s, xx, 3.08, cw, 0.36,
             [(f"{i + 1}  ", 13, TEAL, True, None),
              (lab, 11.5, WHITE, True, 60)], align=PP_ALIGN.CENTER)
# flèche continue
hline(s, 0.75, 3.86, 11.85, color=TEAL, thick=1.6)
chevron(s, 12.55, 3.76, w=0.26, h=0.22, color=TEAL)
# phrase centrale
box(s, MX, 4.55, CW, 0.6, "Une donnée entre.", size=22, color=TEAL,
    bold=True, align=PP_ALIGN.CENTER)
box(s, MX, 5.18, CW, 0.6, "Une décision exploitable ressort.", size=22,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)
box(s, MX, 6.10, CW, 0.3,
    "La démonstration suit ce parcours, en direct.", size=10, color=FAINT,
    align=PP_ALIGN.CENTER)
footer(s, 9, active="ACTION")
set_notes(s, """POURQUOI CETTE SLIDE — Le point culminant : passer de l'expliqué au démontré. Cette slide est le storyboard de la démo.

CE QU'IL FAUT DIRE — « Nous passons maintenant au fonctionnement réel. Une donnée entre, une décision exploitable ressort. Je vais suivre le parcours exact : la station, la mesure reçue, l'alerte, la recommandation, le rapport. »

CE QU'IL FAUT MONTRER (script, 2-3 minutes, 8 temps) :
1. Dispositif — montrer la station : « Voici le dispositif dans le bassin. »
2. Mesure — faire apparaître une valeur normale qui évolue.
3. Modification — déclencher le changement (dispositif ou Wokwi).
4. Transmission — montrer l'arrivée de la mesure dans AquaPilot.
5. Alerte — « Une alerte vient d'être générée parce qu'une situation importante vient d'être détectée. »
6. Recommandation — « Le système ne s'arrête pas au constat : il indique ce qu'il recommande de faire. »
7. Analyse — ouvrir l'historique réel : évolution, tendance, synthèse.
8. Rapport — montrer le rapport généré.

À NE PAS DIRE — « performances validées sur le terrain », « déjà déployé dans plusieurs fermes ». C'est la démonstration d'un système développé.

TRANSITION — « La démonstration est terminée ; où en est le projet ? »""")

# ================================================================ SLIDE 10
s = slide_new()
s.shapes.add_picture("img/v2_strip.png", Inches(10.63), 0, Inches(2.70),
                     Inches(7.5))
header(s, "État du projet", "Où en est AquaPilot ?")
cols = [
    ("ic_check", "RÉALISÉ", GREEN,
     ["Station", "Transmission", "Plateforme", "Stockage", "Alertes",
      "Analyse", "Recommandations", "Rapports"]),
    ("ic_gauge", "EN QUALIFICATION", AMBER,
     ["Essais longue durée", "Calibration", "Fiabilité", "Réseau local"]),
    ("ic_cible", "OBJECTIF", BLUE,
     ["Déploiement reproductible", "Robustesse", "Maintenance",
      "Industrialisation"]),
]
n = 3
cw = 3.03
gap = 0.27
cy = 1.50
chh = 4.90
for i, (ic, tag, c, items) in enumerate(cols):
    xx = MX + i * (cw + gap)
    cd = card(s, xx, cy, cw, chh, fill=CARD, border=BORDER, adj=0.055,
              line_w=1.2, border_color=BORDER2)
    s.shapes.add_picture(f"img/{ic}.png", Inches(xx + 0.22), Inches(cy + 0.24),
                         Inches(0.44), Inches(0.44))
    box(s, xx + 0.78, cy + 0.24, cw - 0.95, 0.75, tag, size=12.5, color=c,
        bold=True, spc=90, line_spacing=1.0, anchor=MSO_ANCHOR.MIDDLE)
    hline(s, xx + 0.22, cy + 0.95, cw - 0.44, color=BORDER, thick=1.0)
    for j, it in enumerate(items):
        yy = cy + 1.16 + j * 0.47
        box(s, xx + 0.24, yy, 0.26, 0.3, "✓" if i == 0 else "·", size=11,
            color=c, bold=True)
        box(s, xx + 0.52, yy - 0.02, cw - 0.70, 0.44, it, size=10.5,
            color=WHITE if i == 0 else MUTED, line_spacing=1.0)
footer(s, 10, active="COMPRÉHENSION")
set_notes(s, """POURQUOI CETTE SLIDE — Rester honnête et précis sur l'état du projet : ce qui est fait, ce qui est en cours de qualification, et l'objectif suivant.

CE QU'IL FAUT DIRE — « Où en est AquaPilot ? Réalisé : la station, la transmission, la plateforme, le stockage, les alertes, l'analyse, les recommandations, les rapports — c'est ce que vous venez de voir. En qualification : essais longue durée, calibration, fiabilité, réseau local. Objectif : un déploiement reproductible, robuste, maintainable, puis l'industrialisation. »

CE QU'IL FAUT MONTRER — Les trois colonnes dans l'ordre, avec un geste progressif.

À NE PAS DIRE — « déjà déployé dans plusieurs fermes », « performances validées sur le terrain ». Dire : développé, techniquement validé, démontré — qualification terrain en cours.

TRANSITION — « Un tel système est le fruit d'une équipe. »""")

# ================================================================ SLIDE 11
s = slide_new()
header(s, "Équipe", "L'équipe AquaPilot")
roles = [
    ("DÉVELOPPEMENT IOT", TEAL, "ESP32 · capteurs · firmware"),
    ("DÉVELOPPEMENT\nPLATEFORME", BLUE, "API · base de données · plateforme"),
    ("DÉCISION & DONNÉES", GREEN, "Analyse · décision · recommandations"),
    ("INTERFACE & VALIDATION", AMBER, "Interface · tests · validation"),
]
n = 4
cw = (CW - 3 * 0.16) / n
cy = 1.60
chh = 4.60
for i, (tit, c, line) in enumerate(roles):
    xx = MX + i * (cw + 0.16)
    cd = card(s, xx, cy, cw, chh, fill=CARD, border=BORDER, adj=0.055,
              line_w=1.2)
    # cadre photo vide
    fw = 1.85
    fx = xx + (cw - fw) / 2
    fr = card(s, fx, cy + 0.30, fw, fw, fill=RGBColor(0x0B, 0x24, 0x3C),
              border=BORDER2, adj=0.10, line_w=1.2)
    s.shapes.add_picture("img/ic_photo.png", Inches(fx + fw / 2 - 0.38),
                         Inches(cy + 0.30 + fw / 2 - 0.38), Inches(0.76),
                         Inches(0.76))
    box(s, xx + 0.15, cy + 2.38, cw - 0.30, 0.75, tit, size=11.5, color=c,
        bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0, spc=80)
    hline(s, xx + cw / 2 - 0.30, cy + 3.20, 0.60, color=c, thick=1.4)
    box(s, xx + 0.15, cy + 3.38, cw - 0.30, 0.9, line, size=9.5,
        color=MUTED, align=PP_ALIGN.CENTER, line_spacing=1.15)
box(s, MX, 6.45, CW, 0.3,
    "Chaque rôle couvre une couche du système — du bassin à l'interface.",
    size=10.5, color=FAINT, align=PP_ALIGN.CENTER)
footer(s, 11)
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que l'équipe est structurée autour des couches du système. Les cadres photo sont à renseigner avec les photos et noms des membres avant la soutenance.

CE QU'IL FAUT DIRE — « L'équipe couvre quatre rôles. Le développement IoT : ESP32, capteurs, firmware. Le développement plateforme : API, base de données, intégration. Les données et la décision : analyse, règles, recommandations. L'interface et la validation : interface, tests, démonstration. » (nommer chaque membre).

CE QU'IL FAUT MONTRER — Chaque carte avec le nom du membre. Si un rôle est couvert par plusieurs personnes, le dire à l'oral.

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
alpha = srgb.makeelement(qn("a:alpha"), {"val": "84000"})
srgb.append(alpha)
chips = [("MESURER", TEAL), ("COMPRENDRE", TEAL), ("AGIR", GREEN)]
cw = 2.50
tot = 3 * cw + 2 * 0.42
xx0 = (13.333 - tot) / 2
yy = 1.85
for i, (lab, c) in enumerate(chips):
    xx = xx0 + i * (cw + 0.42)
    cd = card(s, xx, yy, cw, 0.60, fill=CARD, border=c, adj=0.5, line_w=1.4)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 14, c, bold=True, spc=160)
    if i < 2:
        chevron(s, xx + cw + 0.42 / 2 - 0.12, yy + 0.20, w=0.24, h=0.24,
                color=TEAL)
box(s, 0.9, 3.30, 11.53, 0.5, "DU BASSIN À LA DÉCISION", size=19,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER, spc=360)
box(s, 0.9, 4.15, 11.53, 0.8,
    "AquaPilot transforme la donnée du bassin\nen décision exploitable.",
    size=17, color=WHITE, align=PP_ALIGN.CENTER, line_spacing=1.2)
footer(s, 12, active="ACTION")
set_notes(s, """POURQUOI CETTE SLIDE — Refermer sur la promesse exacte, sans rien ajouter : mesurer, comprendre, agir — du bassin à la décision.

CE QU'IL FAUT DIRE — « Pour conclure : AquaPilot relie trois temps — mesurer, comprendre, agir. Le développement fonctionnel est réalisé, la démonstration vous l'a montré, et l'étape suivante est la qualification terrain. Du bassin à la décision. Merci. »

CE QU'IL FAUT MONTRER — La slide en elle-même ; laisser la phrase « Du bassin à la décision » poser, puis ouvrir les questions.

À NE PAS DIRE — Aucune projection de chiffre économique, aucun déploiement industriel affirmé.

FIN — Accueillir les questions en reprenant le vocabulaire du deck : mesure, situation, alerte, analyse, recommandation, action.""")

prs.save("AquaPilot_Presentation_Finale.pptx")
print("AquaPilot_Presentation_Finale.pptx (v2) — 12 slides enregistrées")
