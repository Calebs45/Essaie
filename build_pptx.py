#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AquaPilot — Présentation finale (12 slides)
Thème : fond bleu nuit, accents turquoise, police Carlito,
cartes arrondies, pagination, bandeau signature.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------------------------------------------------------------- palette
CARD    = RGBColor(0x0E, 0x2B, 0x46)   # fond carte
CARD2   = RGBColor(0x12, 0x33, 0x52)   # carte claire
BORDER  = RGBColor(0x1F, 0x4A, 0x6B)   # bordure fine
BORDER2 = RGBColor(0x2A, 0x5C, 0x84)   # bordure plus franche
TEAL    = RGBColor(0x22, 0xC8, 0xB8)   # AquaPilot / flux
BLUE    = RGBColor(0x4C, 0x9A, 0xE8)   # données / comm
GREEN   = RGBColor(0x46, 0xD0, 0x92)   # favorable
AMBER   = RGBColor(0xF2, 0xA9, 0x3B)   # vigilance
CORAL   = RGBColor(0xF0, 0x6A, 0x58)   # critique
WHITE   = RGBColor(0xF2, 0xF7, 0xFB)
MUTED   = RGBColor(0xA3, 0xBE, 0xD2)
FAINT   = RGBColor(0x6E, 0x8C, 0xA3)
DARKTXT = RGBColor(0x06, 0x1B, 0x2C)

FONT = "Carlito"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
MX = 0.55  # marge
CW = 13.333 - 2 * MX  # largeur utile

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]

# ---------------------------------------------------------------- helpers
def slide_new():
    s = prs.slides.add_slide(BLANK)
    s.shapes.add_picture("img/bg_dark.png", 0, 0, SLIDE_W, SLIDE_H)
    return s

def _set_font(run, size, color, bold=False, italic=False, spc=None):
    f = run.font
    f.name = FONT
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    if spc is not None:
        rPr = run._r.get_or_add_rPr()
        rPr.set("spc", str(spc))

def box(s, x, y, w, h, text, size=12, color=WHITE, bold=False, italic=False,
        align=PP_ALIGN.LEFT, spc=None, anchor=MSO_ANCHOR.TOP, wrap=True,
        line_spacing=None, italic_color=None):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if line_spacing:
            p.line_spacing = line_spacing
        r = p.add_run()
        r.text = ln
        _set_font(r, size, color, bold, italic, spc)
    return tb

def card(s, x, y, w, h, fill=CARD, border=BORDER, line_w=1.0, adj=0.07,
         border_color=None):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(x), Inches(y), Inches(w), Inches(h))
    try:
        sh.adjustments[0] = adj
    except Exception:
        pass
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if border_color is None:
        border_color = border
    sh.line.color.rgb = border_color
    sh.line.width = Pt(line_w)
    sh.shadow.inherit = False
    sh.text_frame.word_wrap = True
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(0.14)
    tf.margin_top = tf.margin_bottom = Inches(0.08)
    return sh

def card_text(sh, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
              line_spacing=None, space_after=0):
    tf = sh.text_frame
    tf.vertical_anchor = anchor
    tf.word_wrap = True
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if line_spacing:
            p.line_spacing = line_spacing
        if space_after:
            p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = ln["t"]
        _set_font(r, ln.get("s", 12), ln.get("c", WHITE),
                  ln.get("b", False), ln.get("i", False), ln.get("spc"))
    return sh

def chevron(s, x, y, w=0.24, h=0.22, color=TEAL):
    sh = s.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x), Inches(y),
                            Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    sh.shadow.inherit = False
    return sh

def circle_node(s, x, y, d, num, fill_color=CARD, edge=TEAL, num_color=TEAL,
                size=13, line_w=1.4):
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

FOOT = "AQUAPILOT  ·  Bassin  →  Donnée  →  Compréhension  →  Décision  →  Action"

def footer(s, n):
    box(s, MX, 7.06, 8.0, 0.3, FOOT, size=8, color=FAINT, spc=60)
    box(s, 11.4, 7.06, 1.38, 0.3, f"{n:02d} / 12", size=9, color=FAINT,
        align=PP_ALIGN.RIGHT)

def header(s, kicker, title, sub=None):
    box(s, MX, 0.34, 9.5, 0.3, kicker.upper(), size=11, color=TEAL,
        bold=True, spc=220)
    box(s, MX - 0.02, 0.60, 12.2, 0.62, title, size=29, color=WHITE, bold=True)
    y = 1.28
    if sub:
        box(s, MX, y, 12.2, 0.3, sub, size=11.5, color=MUTED)
        y += 0.34
    return y

def keyline(s, text, y=6.52, size=13.5, color=TEAL):
    box(s, MX, y, CW, 0.4, text, size=size, color=color, bold=True,
        align=PP_ALIGN.CENTER, spc=40)

def set_notes(s, text):
    s.notes_slide.notes_text_frame.text = text

# ================================================================ SLIDE 1
s = slide_new()
# colonne gauche
box(s, MX + 0.05, 1.30, 6.9, 0.34, "CAMEROUN", size=13, color=TEAL,
    bold=True, spc=350)
s.shapes.add_picture("img/title_gradient.png", Inches(0.60), Inches(1.62),
                     Inches(7.35), Inches(7.35 * 236 / 1256))
box(s, MX + 0.05, 3.18, 6.75, 0.95,
    "Plateforme intelligente de supervision et d'aide à la décision\npour la pisciculture",
    size=18.5, color=WHITE, line_spacing=1.12)
# tagline
ty = 4.42
s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.62), Inches(ty + 0.10),
                   Inches(0.34), Pt(1.6)).fill.solid()
s.shapes[-1].fill.fore_color.rgb = TEAL
s.shapes[-1].line.fill.background()
box(s, 1.10, ty, 6.4, 0.4, "DU BASSIN À LA DÉCISION", size=14.5, color=TEAL,
    bold=True, spc=380)
box(s, MX + 0.05, 5.10, 6.7, 0.85,
    "Un système complet : la station de mesure dans le bassin, la plateforme\nde supervision et le moteur d'aide à la décision.",
    size=11.5, color=MUTED, line_spacing=1.15)
box(s, MX + 0.05, 6.30, 6.7, 0.3, "Août 2026  ·  Soutenance de projet",
    size=9.5, color=FAINT)
# photo droite
s.shapes.add_picture("img/hero_round.png", Inches(7.85), Inches(1.30),
                     Inches(4.95), Inches(4.95 * 826 / 1240))
box(s, 7.85, 4.78, 4.95, 0.3, "Une exploitation de pisciculture et sa station\n"
    "de supervision", size=9.5, color=FAINT, align=PP_ALIGN.CENTER)
footer(s, 1)
set_notes(s, """POURQUOI CETTE SLIDE — Installer le sujet, le contexte et la promesse en 40 secondes, avant d'entrer dans le raisonnement.

CE QU'IL FAUT DIRE — « AquaPilot est une plateforme de supervision et d'aide à la décision pour la pisciculture, conçue au Cameroun. Elle relie une station de mesure installée dans le bassin à une plateforme accessible à distance. L'idée centrale tient en une phrase : du bassin à la décision. » Insister sur trois mots : supervision (on voit), aide à la décision (on comprend ce qu'il faut faire), terrain (le système vit au bord du bassin).

CE QU'IL FAUT MONTRER — Le visuel de l'exploitation : bassin, station, exploitant. Montrer la station sur la photo pour ancrer que la technologie est simple et déployable. Ne rien lire de la liste technique.

TRANSITION — « Je vous propose de suivre le raisonnement du projet, en huit étapes. »""")

# ================================================================ SLIDE 2
s = slide_new()
header(s, "Déroulé de la soutenance", "Notre parcours")
box(s, MX, 1.42, CW, 0.35,
    "Un raisonnement continu : du constat terrain au message final.",
    size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
# ligne
ly = 3.72
x0, x1 = 0.95, 12.38
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x0), Inches(ly + 0.24),
                        Inches(x1 - x0), Pt(1.6))
ln.fill.solid(); ln.fill.fore_color.rgb = BORDER2
ln.line.fill.background(); ln.shadow.inherit = False
labels = [
    ("PROBLÈME", "Le constat"),
    ("SOLUTION", "AquaPilot"),
    ("MATÉRIEL &\nTECHNOLOGIES", "La station IoT"),
    ("DÉVELOPPEMENT", "La construction"),
    ("DÉMONSTRATION", "La preuve"),
    ("ÉVOLUTION", "La suite"),
    ("ÉQUIPE", "Qui fait quoi"),
    ("CONCLUSION", "Le message final"),
]
n = len(labels)
for i, (lab, sub) in enumerate(labels):
    cx = x0 + (x1 - x0) * i / (n - 1)
    d = 0.52
    edge = TEAL if i in (0, 1, 4, 7) else BORDER2
    col = TEAL if i in (0, 1, 4, 7) else MUTED
    circle_node(s, cx - d / 2, ly, d, f"{i + 1:02d}",
                fill_color=CARD, edge=edge, num_color=col, size=12.5,
                line_w=1.3)
    tb = box(s, cx - 0.83, ly + 0.62, 1.66, 0.62, lab, size=10, color=WHITE,
             bold=True, align=PP_ALIGN.CENTER, line_spacing=0.95)
    box(s, cx - 0.83, ly + 1.28, 1.66, 0.3, sub, size=8.5, color=FAINT,
        align=PP_ALIGN.CENTER)
footer(s, 2)
set_notes(s, """POURQUOI CETTE SLIDE — Donner le plan en 30 secondes pour que le jury sache où va le raisonnement ; les étapes teintées turquoise (Problème, Solution, Démonstration, Conclusion) sont les repères forts.

CE QU'IL FAUT DIRE — « Notre présentation suit le raisonnement du projet : nous partons du constat, nous présentons AquaPilot, le matériel, le développement, puis la démonstration, l'évolution prévue, l'équipe et la conclusion. »

CE QU'IL FAUT MONTRER — Balayer la frise de gauche à droite d'un geste. Ne pas s'attarder sur chaque case.

TRANSITION — « Commençons par le constat. »""")

# ================================================================ SLIDE 3
s = slide_new()
header(s, "Le problème", "Mesurer ne suffit pas")
# photo gauche
s.shapes.add_picture("img/farm_round.png", Inches(MX), Inches(1.42),
                     Inches(4.45), Inches(4.45 * 735 / 980))
box(s, MX, 4.82, 4.45, 0.3, "Une exploitation de pisciculture au Cameroun.",
    size=9.5, color=FAINT, align=PP_ALIGN.CENTER)
box(s, MX, 5.30, 4.45, 0.75,
    "Dans un bassin, la température, le pH ou la turbidité\npeuvent évoluer vite, jour après jour.",
    size=11, color=MUTED, align=PP_ALIGN.CENTER, line_spacing=1.12)
# droite : 5 paramètres
rx = 5.30
pw, ph, pgap = 2.42, 0.44, 0.14
box(s, rx, 1.40, 7.4, 0.3, "Ce que l'exploitation suit au quotidien :",
    size=11, color=MUTED)
params = [("Température", TEAL), ("pH", BLUE), ("Turbidité", AMBER),
          ("Niveau d'eau", GREEN), ("Alimentation", WHITE)]
for i, (lab, c) in enumerate(params):
    col_i, row_i = i % 3, i // 3
    px_ = rx + col_i * (pw + pgap)
    py_ = 1.76 + row_i * (ph + pgap)
    w_ = pw if col_i < 2 else pw * 1.0
    cd = card(s, px_, py_, w_, ph, fill=CARD, border=BORDER, adj=0.5)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r1 = p.add_run(); r1.text = "●  "
    _set_font(r1, 10, c, bold=True)
    r2 = p.add_run(); r2.text = lab
    _set_font(r2, 12, WHITE, bold=True)
# 3 ruptures
ry = 2.90
rh = 1.06
rgap = 0.16
ruptures = [
    ("SURVEILLER", TEAL,
     "Les capteurs mesurent : température, pH, turbidité,\nniveau d'eau, alimentation."),
    ("COMPRENDRE", AMBER,
     "Mais une mesure seule ne dit pas ce qui se passe\ndans le bassin."),
    ("AGIR", CORAL,
     "Sans décision, l'exploitant intervient trop tôt,\ntrop tard ou au mauvais endroit."),
]
for i, (tit, c, txt) in enumerate(ruptures):
    yy = ry + i * (rh + rgap)
    cd = card(s, rx, yy, 7.48, rh, fill=CARD, border=BORDER, adj=0.09)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.18)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run(); r.text = f"{i + 1}  {tit}"
    _set_font(r, 13, c, bold=True, spc=160)
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.LEFT
    p2.space_before = Pt(3)
    for j, ln_ in enumerate(txt.split("\n")):
        if j:
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.LEFT
        r = p2.add_run(); r.text = ln_
        _set_font(r, 11, MUTED)
    if i < 2:
        box(s, rx + 7.48 / 2 - 0.12, yy + rh - 0.045, 0.5, 0.3, "↓", size=14,
            color=FAINT, align=PP_ALIGN.CENTER)
keyline(s, "Le problème est la rupture entre mesure, compréhension et action.",
        y=6.56, size=13.5)
footer(s, 3)
set_notes(s, """POURQUOI CETTE SLIDE — Poser le vrai problème : ce n'est pas le manque de mesure, c'est la rupture entre mesure, compréhension et action. C'est la slide qui donne sa légitimité à AquaPilot.

CE QU'IL FAUT DIRE — « Au Cameroun, dans une exploitation de pisciculture, l'exploitant suit au quotidien la température, le pH, la turbidité, le niveau d'eau et l'alimentation. Il surveille, c'est bien. Mais une mesure seule ne dit pas ce qui se passe : un pH qui monte, c'est quoi, depuis quand, faut-il agir ? Et sans décision, on intervient trop tôt, trop tard, ou au mauvais endroit. »

CE QU'IL FAUT MONTRER — La photo de l'exploitation (ancrage Cameroun), puis les trois cartes SURVEILLER / COMPRENDRE / AGIR dans l'ordre, en insistant sur la flèche manquante entre elles.

TRANSITION — « Notre réponse, c'est AquaPilot : un système qui relie ces trois temps. »""")

# ================================================================ SLIDE 4
s = slide_new()
header(s, "La solution", "Notre réponse : AquaPilot",
       sub="L'alerte signale, l'analyse comprend, la recommandation oriente "
           "l'action.")
# pipeline
pipe = [("BASSIN", WHITE, None), ("CAPTEURS", WHITE, None),
        ("ESP32", WHITE, BLUE), ("TRANSMISSION", WHITE, BLUE),
        ("AQUAPILOT", DARKTXT, TEAL), ("ANALYSE", WHITE, None),
        ("DÉCISION", WHITE, None), ("ACTION", DARKTXT, GREEN)]
py_ = 1.80
ph_ = 0.52
n_ = len(pipe)
cw_ = 1.34
gap_ = (CW - n_ * cw_) / (n_ - 1)
for i, (lab, tc, bc) in enumerate(pipe):
    xx = MX + i * (cw_ + gap_)
    fillc = bc if bc is not None else CARD
    edg = bc if bc is not None else BORDER
    cd = card(s, xx, py_, cw_, ph_, fill=fillc, border=edg, adj=0.5,
              line_w=1.1)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 11, tc, bold=True, spc=60)
    if i < n_ - 1:
        chevron(s, xx + cw_ + gap_ / 2 - 0.10, py_ + ph_ / 2 - 0.11,
                w=0.20, h=0.20, color=TEAL if i in (3, 4) else BORDER2)
# 3 cartes
cy_ = 2.52
ch_ = 3.66
cw3 = (CW - 2 * 0.19) / 3
cards = [
    ("ACQUÉRIR", TEAL, "La donnée du bassin",
     ["Capteurs installés dans le bassin", "ESP32 de collecte sur place",
      "Transmission de la donnée"]),
    ("COMPRENDRE", BLUE, "Le contexte de la mesure",
     ["Validation de la qualité", "Stockage de l'historique",
      "Contexte : site, bassin, espèce"]),
    ("AGIR", GREEN, "La décision exploitable",
     ["Alertes sur les situations", "Recommandations d'action",
      "Actions ciblées et traçables"]),
]
for i, (tit, c, tag, items) in enumerate(cards):
    xx = MX + i * (cw3 + 0.19)
    cd = card(s, xx, cy_, cw3, ch_, fill=CARD, border=BORDER, adj=0.055,
              line_w=1.2, border_color=RGBColor(0x24, 0x55, 0x79))
    # en-tête
    box(s, xx + 0.22, cy_ + 0.20, cw3 - 0.44, 0.35, tit, size=15.5,
        color=c, bold=True, spc=180)
    box(s, xx + 0.22, cy_ + 0.56, cw3 - 0.44, 0.3, tag, size=10, color=FAINT,
        italic=True)
    ln_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                             Inches(xx + 0.22), Inches(cy_ + 0.92),
                             Inches(cw3 - 0.44), Pt(1.2))
    ln_.fill.solid(); ln_.fill.fore_color.rgb = BORDER
    ln_.line.fill.background(); ln_.shadow.inherit = False
    for j, it in enumerate(items):
        iy = cy_ + 1.12 + j * 0.78
        box(s, xx + 0.24, iy, 0.3, 0.3, "▸", size=11, color=c, bold=True)
        box(s, xx + 0.52, iy - 0.02, cw3 - 0.72, 0.7, it, size=12,
            color=WHITE, line_spacing=1.02)
keyline(s, "AquaPilot transforme la donnée du bassin en décision exploitable.",
        y=6.46)
footer(s, 4)
set_notes(s, """POURQUOI CETTE SLIDE — Présenter AquaPilot en une phrase visible : du bassin à l'action. Le pipeline montre la chaîne complète ; les trois cartes ACQUÉRIR / COMPRENDRE / AGIR répondent point par point aux trois ruptures de la slide précédente.

CE QU'IL FAUT DIRE — « AquaPilot relie le bassin à la décision. Dans le bassin, des capteurs mesurent et l'ESP32 transmet. Sur la plateforme, AquaPilot valide les mesures, les range dans l'historique avec leur contexte, puis produit des alertes et des recommandations. En un mot : AquaPilot transforme la donnée du bassin en décision exploitable. »

CE QU'IL FAUT MONTRER — Faire défiler le pipeline de gauche à droite (bassin → action), puis pointeur sur chaque carte en lien avec sa rupture : Acquis pour la mesure, Comprendre pour l'interprétation, Agir pour l'action.

TRANSITION — « Commençons par ce qui se passe dans le bassin. »""")

# ================================================================ SLIDE 5
s = slide_new()
header(s, "Matériel & technologies", "Le système commence dans le bassin")
# photo gauche
s.shapes.add_picture("img/station_round.png", Inches(MX), Inches(1.42),
                     Inches(5.25), Inches(5.25 * 780 / 1040))
# bandeau
bd = card(s, MX, 5.52, 5.25, 0.56, fill=CARD, border=TEAL, adj=0.28,
          line_w=1.1)
tf = bd.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "Capter  →  Acquérir  →  Traiter  →  Transmettre"
_set_font(r, 11.5, TEAL, bold=True, spc=60)
# droite : 5 capteurs
rx = 6.12
rw = 13.333 - MX - rx
sensors = [
    ("TEMP-001", "Température de l'eau", TEAL),
    ("PH-001", "Acidité de l'eau (pH)", BLUE),
    ("TURB-001", "Clarté de l'eau (turbidité)", AMBER),
    ("NIV-001", "Niveau du bassin", GREEN),
    ("FEED-001", "Alimentation", WHITE),
]
sy = 1.42
sh_ = 0.60
sgap = 0.115
for i, (sid, lab, c) in enumerate(sensors):
    yy = sy + i * (sh_ + sgap)
    cd = card(s, rx, yy, rw, sh_, fill=CARD, border=BORDER, adj=0.16)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r1 = p.add_run(); r1.text = f"{sid}   "
    _set_font(r1, 9.5, c, bold=True, spc=40)
    r2 = p.add_run(); r2.text = lab
    _set_font(r2, 12.5, WHITE, bold=True)
# ESP32
ey = sy + 5 * (sh_ + sgap) + 0.04
ec = card(s, rx, ey, rw, 0.98, fill=CARD2, border=BORDER2, adj=0.12)
tf = ec.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
tf.margin_left = Inches(0.16)
p = tf.paragraphs[0]
r = p.add_run(); r.text = "ESP32  +  "
_set_font(r, 13, TEAL, bold=True)
r = p.add_run(); r.text = "QUAFIRMWARE"
_set_font(r, 13, WHITE, bold=True, spc=120)
p2 = tf.add_paragraph()
p2.space_before = Pt(3)
r = p2.add_run()
r.text = "Le microcontrôleur lit les capteurs, prépare la mesure\net la transmet à la plateforme."
_set_font(r, 10.5, MUTED)
keyline(s, "Une donnée n'est exploitable que si elle est fiable.", y=6.50)
footer(s, 5)
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que le système est concret et simple : une station discrète au bord du bassin, cinq mesures, un microcontrôleur. C'est la preuve de crédibilité matérielle.

CE QU'IL FAUT DIRE — « Le système commence dans le bassin. Cinq mesures : la température, le pH, la turbidité, le niveau d'eau et l'alimentation. Chaque mesure a son identifiant dans la plateforme. Tout est porté par un ESP32 qui exécute le firmware QUAFIRMWARE : il lit les capteurs, prépare la donnée et la transmet. Le cycle est celui du bandeau : capter, acquérir, traiter, transmettre. »

CE QU'IL FAUT MONTRER — La photo de la station réelle, puis chaque ligne capteur en nommant la mesure et son identifiant (TEMP-001 etc.). Terminer sur le bandeau Capter → Acquérir → Traiter → Transmettre.

À NE PAS DIRE — Ne pas évoquer l'oxygène dissous comme capteur de la station actuelle. Ne pas entrer dans le GPIO ou le détail firmware.

TRANSITION — « Voyons maintenant le chemin de la donnée, du bassin à la plateforme. »""")

# ================================================================ SLIDE 6
s = slide_new()
header(s, "Architecture", "Du bassin à la plateforme",
       sub="Conçue dans le contexte camerounais : connectivité et énergie\n"
           "parfois limitées.")
cols = [
    ("BASSIN", WHITE, ["Capteurs dans l'eau", "Température · pH",
                       "Turbidité · niveau", "Alimentation"]),
    ("ESP32", BLUE, ["Firmware QUAFIRMWARE", "Lecture des capteurs",
                     "Préparation de la mesure", "Wi-Fi"]),
    ("INTERNET", BLUE, ["Transport sécurisé", "HTTPS", "JSON"]),
    ("AQUAPILOT", TEAL, ["API FastAPI", "Base MySQL · historique",
                         "Moteur de décision", "API interne"]),
    ("UTILISATEUR", GREEN, ["Interface web", "Supervision à distance",
                            "Alertes · rapports", "Actions"]),
]
ny = 1.92
nh = 3.62
n_ = len(cols)
cw_ = 2.28
gap_ = (CW - n_ * cw_) / (n_ - 1)
for i, (tit, c, items) in enumerate(cols):
    xx = MX + i * (cw_ + gap_)
    hl = (tit == "AQUAPILOT")
    cd = card(s, xx, ny, cw_, nh,
              fill=CARD2 if hl else CARD,
              border=TEAL if hl else BORDER, adj=0.07,
              line_w=1.4 if hl else 1.0)
    box(s, xx + 0.14, ny + 0.18, cw_ - 0.28, 0.34, tit, size=13.5, color=c,
        bold=True, spc=100, align=PP_ALIGN.CENTER)
    ln_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                             Inches(xx + 0.30), Inches(ny + 0.58),
                             Inches(cw_ - 0.60), Pt(1.2))
    ln_.fill.solid(); ln_.fill.fore_color.rgb = BORDER
    ln_.line.fill.background(); ln_.shadow.inherit = False
    for j, it in enumerate(items):
        iy = ny + 0.78 + j * 0.62
        box(s, xx + 0.16, iy, 0.22, 0.3, "·", size=14, color=c, bold=True)
        box(s, xx + 0.34, iy - 0.02, cw_ - 0.46, 0.6, it, size=10.5,
            color=MUTED, line_spacing=0.98)
    if i < n_ - 1:
        chevron(s, xx + cw_ + gap_ / 2 - 0.11, ny + nh / 2 - 0.12, w=0.22,
                h=0.24, color=TEAL if i in (2, 3) else BORDER2)
box(s, MX, 5.72, CW, 0.3,
    "ESP32  ·  Wi-Fi  ·  HTTPS  ·  JSON  ·  FastAPI  ·  MySQL  ·  React",
    size=9.5, color=FAINT, align=PP_ALIGN.CENTER, spc=80)
keyline(s, "Le bassin reste sur le terrain. L'information reste accessible à "
           "distance.", y=6.42, size=13)
footer(s, 6)
set_notes(s, """POURQUOI CETTE SLIDE — Montrer l'architecture complète sans jargon inutile : la donnée voyage du bassin jusqu'à l'exploitant, et AquaPilot est le point central. Mentionner le contexte camerounais (réseau et énergie parfois limités) qui a guidé des choix simples et robustes.

CE QU'IL FAUT DIRE — « Le parcours de la donnée est court et lisible. Dans le bassin, les capteurs mesurent. L'ESP32, avec QUAFIRMWARE, prépare la mesure et l'envoie par Wi-Fi en HTTPS, au format JSON. AquaPilot la reçoit, la valide, la stocke, l'analyse et expose le tout via son API. L'exploitant consulte l'interface web depuis n'importe où. Le bassin reste sur le terrain ; l'information reste accessible à distance. »

CE QU'IL FAUT MONTRER — Pointer chaque colonne dans l'ordre, en insistant sur la colonne AquaPilot (bordure turquoise) comme le cœur du système.

TRANSITION — « Ce système s'est construit couche par couche. »""")

# ================================================================ SLIDE 7
s = slide_new()
header(s, "Développement", "Une progression par couches")
box(s, MX, 1.44, CW, 0.32,
    "Le système se construit couche par couche, de la donnée métier jusqu'à "
    "l'interface.", size=12, color=MUTED, align=PP_ALIGN.CENTER)
ly = 2.02
x0, x1 = 1.0, 12.33
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x0), Inches(ly + 0.22),
                        Inches(x1 - x0), Pt(1.5))
ln.fill.solid(); ln.fill.fore_color.rgb = BORDER2
ln.line.fill.background(); ln.shadow.inherit = False
steps = [
    ("01", "MÉTIER", ["Exploitation", "Sites", "Bassins", "Espèces"], TEAL),
    ("02", "IOT", ["ESP32", "Capteurs", "Firmware"], BLUE),
    ("03", "COMMUNICATION", ["Transmission", "Configuration",
                             "Synchronisation"], BLUE),
    ("04", "DONNÉES", ["Validation", "Stockage", "Historique"], TEAL),
    ("05", "DÉCISION", ["Alertes", "Analyse", "Recommandations"], GREEN),
    ("06", "INTERFACE", ["Supervision", "Rapports", "Actions"], GREEN),
]
n_ = len(steps)
cw_ = 1.94
gap_ = (CW - n_ * cw_) / (n_ - 1)
cy_ = ly + 0.62
ch_ = 3.06
for i, (num, tit, items, c) in enumerate(steps):
    cx = x0 + (x1 - x0) * i / (n_ - 1)
    circle_node(s, cx - 0.21, ly, 0.42, num, fill_color=CARD, edge=c,
                num_color=c, size=11, line_w=1.3)
    xx = MX + i * (cw_ + gap_)
    cd = card(s, xx, cy_, cw_, ch_, fill=CARD, border=BORDER, adj=0.07)
    box(s, xx + 0.15, cy_ + 0.16, cw_ - 0.3, 0.34, tit, size=12, color=c,
        bold=True, spc=80)
    ln2 = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                             Inches(xx + 0.15), Inches(cy_ + 0.54),
                             Inches(cw_ - 0.30), Pt(1.1))
    ln2.fill.solid(); ln2.fill.fore_color.rgb = BORDER
    ln2.line.fill.background(); ln2.shadow.inherit = False
    for j, it in enumerate(items):
        box(s, xx + 0.17, cy_ + 0.72 + j * 0.52, 0.2, 0.3, "·", size=12,
            color=c, bold=True)
        box(s, xx + 0.34, cy_ + 0.70 + j * 0.52, cw_ - 0.46, 0.5, it,
            size=10, color=MUTED, line_spacing=0.98)
# preuve
pb = card(s, MX, 6.02, CW, 0.86, fill=CARD, border=BORDER, adj=0.14)
tf = pb.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "138 tests unitaires et d'intégration"
_set_font(r, 15, TEAL, bold=True)
p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(2)
r = p2.add_run(); r.text = "Build frontend vérifié   ·   Syntaxe Python vérifiée"
_set_font(r, 9.5, FAINT)
footer(s, 7)
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que le développement est structuré et maîtrisé, couche par couche, et le prouver par des faits vérifiables (tests, build), sans chiffres marketing.

CE QU'IL FAUT DIRE — « Le développement a progressé par couches : d'abord le métier — exploitation, sites, bassins, espèces ; puis la couche IoT — ESP32, capteurs, firmware ; la communication ; les données — validation, stockage, historique ; la décision — alertes, analyse, recommandations ; enfin l'interface. L'ensemble est vérifié : 138 tests unitaires et d'intégration, build frontend vérifié, syntaxe Python vérifiée. »

CE QU'IL FAUT MONTRER — Parcourir les six cartes dans l'ordre, puis s'arrêter sur la bande de preuve en bas.

À NE PAS AFFICHER NI DIRE — Les chiffres internes de construction (nombre de migrations, de lots, de lignes) : ils n'apportent rien au jury et fragilisent le message.

TRANSITION — « Le cœur du système, c'est la décision. »""")

# ================================================================ SLIDE 8
s = slide_new()
header(s, "Décision & données", "Une décision basée sur le contexte")
# zone gauche : entrées
box(s, MX, 1.46, 3.7, 0.3, "LE MOTEUR RECEVOIT", size=9, color=FAINT,
    bold=True, spc=160)
entries = ["Valeur actuelle", "Historique", "Tendance", "Durée", "Qualité",
           "Contexte"]
ew, eh, egap = 1.78, 0.66, 0.14
ey0 = 1.86
for i, lab in enumerate(entries):
    c_, r_ = i % 2, i // 2
    xx = MX + c_ * (ew + egap)
    yy = ey0 + r_ * (eh + egap)
    cd = card(s, xx, yy, ew, eh, fill=CARD, border=BORDER, adj=0.18)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.10)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, TEAL, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 11, WHITE, bold=True)
# centre : moteur
cx_ = 4.75
cw_ = 4.05
cy_ = 1.86
ch_ = 3.70
cd = card(s, cx_, cy_, cw_, ch_, fill=CARD2, border=TEAL, adj=0.05,
          line_w=1.6)
box(s, cx_ + 0.2, cy_ + 0.30, cw_ - 0.4, 0.62,
    "MOTEUR D'AIDE\nÀ LA DÉCISION", size=16.5, color=TEAL, bold=True,
    align=PP_ALIGN.CENTER, line_spacing=1.0, spc=120)
ln_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                         Inches(cx_ + 0.55), Inches(cy_ + 1.16),
                         Inches(cw_ - 1.10), Pt(1.2))
ln_.fill.solid(); ln_.fill.fore_color.rgb = TEAL
ln_.line.fill.background(); ln_.shadow.inherit = False
box(s, cx_ + 0.25, cy_ + 1.34, cw_ - 0.5, 1.0,
    "Interprète les mesures à partir de règles,\nde contexte et d'historique.",
    size=11.5, color=MUTED, align=PP_ALIGN.CENTER, line_spacing=1.15)
tags = ["Règles", "Historique", "Contexte"]
tw_ = 1.06
for i, t in enumerate(tags):
    xx = cx_ + (cw_ - (3 * tw_ + 2 * 0.12)) / 2 + i * (tw_ + 0.12)
    tg = card(s, xx, cy_ + 2.55, tw_, 0.44, fill=CARD, border=BORDER2,
              adj=0.5)
    tf = tg.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = t
    _set_font(r, 9.5, MUTED, bold=True)
# droite : sorties
dx_ = 9.30
dw_ = 13.333 - MX - dx_
box(s, dx_, 1.46, dw_, 0.3, "IL PRODUIT", size=9, color=FAINT, bold=True,
    spc=160)
outs = [("Situation", WHITE, BORDER2), ("Gravité", WHITE, BORDER2),
        ("Action recommandée", DARKTXT, GREEN)]
oy = 1.86
oh = 0.86
ogap = 0.22
for i, (lab, tc, bc) in enumerate(outs):
    yy = oy + i * (oh + ogap)
    cd = card(s, dx_, yy, dw_, oh,
              fill=GREEN if i == 2 else CARD,
              border=bc, adj=0.14, line_w=1.2)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.14)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = lab
    _set_font(r, 12.5, tc, bold=True)
    if i < 2:
        box(s, dx_ + dw_ / 2 - 0.15, yy + oh + 0.015, 0.5, 0.22, "↓",
            size=13, color=FAINT, align=PP_ALIGN.CENTER)
# flèches zones
chevron(s, 4.32, cy_ + ch_ / 2 - 0.13, w=0.30, h=0.26, color=TEAL)
chevron(s, 8.87, cy_ + ch_ / 2 - 0.13, w=0.30, h=0.26, color=GREEN)
# exemple
eb = card(s, MX, 5.98, CW, 0.92, fill=CARD, border=BORDER, adj=0.12)
tf = eb.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
tf.margin_left = Inches(0.2)
p = tf.paragraphs[0]
r = p.add_run(); r.text = "EXEMPLE   "
_set_font(r, 9, FAINT, bold=True, spc=160)
r = p.add_run()
r.text = "pH élevé  +  tendance haussière  +  situation persistante  +  mesure " \
         "fiable"
_set_font(r, 12, WHITE)
p2 = tf.add_paragraph()
p2.space_before = Pt(3)
r = p2.add_run(); r.text = "→  Situation identifiée   →   Action proposée"
_set_font(r, 12, TEAL, bold=True)
footer(s, 8)
set_notes(s, """POURQUOI CETTE SLIDE — Expliquer, sans jamais dire « IA » seule, comment AquaPilot passe de la mesure à la décision : un moteur d'aide à la décision qui interprète les mesures à partir de règles, de contexte et d'historique.

CE QU'IL FAUT DIRE — « Le moteur d'aide à la décision ne regarde jamais une valeur isolée. Il reçoit la valeur actuelle, l'historique, la tendance, la durée de la situation, la qualité de la mesure et le contexte du bassin. À partir de règles définies, il produit trois choses : la situation identifiée, sa gravité, et l'action recommandée. Par exemple : pH élevé, tendance haussière, situation persistante, mesure fiable → situation identifiée, action proposée. »

CE QU'IL FAUT MONTRER — Les six entrées à gauche, le moteur au centre, la chaîne Situation → Gravité → Action à droite, puis l'exemple en bas en le lisant à voix haute.

À NE PAS DIRE — « L'IA prédit la mortalité », « le système apprend tout seul ». Dire : le moteur d'aide à la décision interprète les mesures à partir de règles, de contexte et d'historique.

TRANSITION — « Ce système, nous ne l'expliquons pas : nous le démontrons. »""")

# ================================================================ SLIDE 9
s = slide_new()
header(s, "La preuve", "Démonstration — du bassin à la décision")
steps = [
    ("01", "DISPOSITIF", "ESP32 + capteurs", WHITE),
    ("02", "MESURE", "Une valeur évolue", WHITE),
    ("03", "TRANSMISSION", "La donnée rejoint AquaPilot", WHITE),
    ("04", "PLATEFORME", "La situation apparaît", WHITE),
    ("05", "DÉCISION", "Une action est proposée", GREEN),
]
n_ = len(steps)
cw_ = 2.16
gap_ = (CW - n_ * cw_) / (n_ - 1)
cy_ = 2.02
ch_ = 2.52
for i, (num, tit, cap, c) in enumerate(steps):
    xx = MX + i * (cw_ + gap_)
    hl = (i == n_ - 1)
    cd = card(s, xx, cy_, cw_, ch_, fill=CARD2 if hl else CARD,
              border=GREEN if hl else BORDER, adj=0.07,
              line_w=1.4 if hl else 1.0)
    box(s, xx + 0.18, cy_ + 0.22, cw_ - 0.36, 0.4, num, size=19,
        color=GREEN if hl else TEAL, bold=True)
    ln_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                             Inches(xx + 0.18), Inches(cy_ + 0.72),
                             Inches(0.42), Pt(1.4))
    ln_.fill.solid()
    ln_.fill.fore_color.rgb = GREEN if hl else TEAL
    ln_.line.fill.background(); ln_.shadow.inherit = False
    box(s, xx + 0.18, cy_ + 0.88, cw_ - 0.36, 0.4, tit, size=13.5,
        color=WHITE, bold=True, spc=60)
    box(s, xx + 0.18, cy_ + 1.42, cw_ - 0.36, 0.9, cap, size=10.5,
        color=MUTED, line_spacing=1.08)
    if i < n_ - 1:
        chevron(s, xx + cw_ + gap_ / 2 - 0.11, cy_ + ch_ / 2 - 0.12, w=0.22,
                h=0.24, color=TEAL if i in (3, 4) else BORDER2)
# grand message
msg = card(s, MX, 5.06, CW, 1.28, fill=CARD2, border=TEAL, adj=0.10,
           line_w=1.3)
tf = msg.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run()
r.text = "Nous passons maintenant du fonctionnement expliqué\nau " \
         "fonctionnement démontré."
_set_font(r, 19, TEAL, bold=True, spc=40)
tf.paragraphs[0].line_spacing = 1.18
footer(s, 9)
set_notes(s, """POURQUOI CETTE SLIDE — C'est la charnière de la soutenance : tout ce qui a été expliqué va être montré en direct. Le message central annonce le basculement.

CE QU'IL FAUT DIRE — « Nous passons maintenant du fonctionnement expliqué au fonctionnement démontré. Je vais suivre le parcours exact de la donnée : le dispositif dans le bassin, une mesure qui évolue, sa transmission, la situation qui apparaît sur la plateforme, et l'action qui est proposée. »

CE QU'IL FAUT MONTRER (script de démonstration, 2-3 minutes, 8 temps) :
1. Dispositif — montrer la station (ESP32 + capteurs) : « Voici le dispositif dans le bassin. »
2. Mesure — faire apparaître une valeur normale qui évolue : « Le capteur remonte une mesure en continu. »
3. Modification — déclencher le changement (dans le dispositif ou via Wokwi) : « Je simule maintenant une évolution dans le bassin. »
4. Transmission — montrer l'arrivée de la mesure dans AquaPilot : « La donnée voyage et rejoint la plateforme. »
5. Alerte — « Une alerte vient d'être générée parce qu'une situation importante vient d'être détectée. »
6. Recommandation — « Le système ne s'arrête pas au constat : il indique ce qu'il recommande de faire. »
7. Analyse — ouvrir l'historique réel : évolution, tendance, synthèse de la situation.
8. Rapport — montrer le rapport généré.
Rester sur la chaîne des 5 étapes affichées ; la démo couvre les 8 temps sans en faire la liste à voix haute.

À NE PAS DIRE — « performances validées sur le terrain », « déjà déployé dans plusieurs fermes ». C'est une démonstration technique du système développé.

TRANSITION — « La démonstration est terminée ; place à la suite du projet. »""")

# ================================================================ SLIDE 10
s = slide_new()
header(s, "Évolution", "Évolution : du système fonctionnel au terrain")
cols = [
    ("AUJOURD'HUI", TEAL, "Système développé",
     ["Plateforme et station construites",
      "Données collectées, validées, stockées",
      "Alertes, analyse et recommandations",
      "Démonstration du parcours complet"]),
    ("PROCHAINE ÉTAPE", AMBER, "Qualification terrain",
     ["Essais de longue durée",
      "Calibration physique des capteurs",
      "Fiabilité des mesures dans le temps",
      "Conditions réseau locales"]),
    ("OBJECTIF", BLUE, "Préparation du déploiement",
     ["Robustesse du système",
      "Maintenance et suivi",
      "Reproductibilité de l'installation",
      "Préparation à l'industrialisation"]),
]
n_ = 3
cw_ = (CW - 2 * 0.34) / n_
cy_ = 1.62
ch_ = 4.42
for i, (tag, c, tit, items) in enumerate(cols):
    xx = MX + i * (cw_ + 0.34)
    cd = card(s, xx, cy_, cw_, ch_, fill=CARD, border=BORDER, adj=0.055,
              line_w=1.2,
              border_color=BORDER2)
    tg = card(s, xx + (cw_ - 2.30) / 2, cy_ + 0.24, 2.30, 0.46, fill=CARD,
              border=c, adj=0.5, line_w=1.3)
    tf = tg.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = tag
    _set_font(r, 10.5, c, bold=True, spc=100)
    box(s, xx + 0.2, cy_ + 0.92, cw_ - 0.4, 0.42, tit, size=15, color=WHITE,
        bold=True, align=PP_ALIGN.CENTER)
    ln_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                             Inches(xx + 0.45), Inches(cy_ + 1.40),
                             Inches(cw_ - 0.90), Pt(1.2))
    ln_.fill.solid(); ln_.fill.fore_color.rgb = BORDER
    ln_.line.fill.background(); ln_.shadow.inherit = False
    for j, it in enumerate(items):
        iy = cy_ + 1.62 + j * 0.62
        box(s, xx + 0.26, iy, 0.24, 0.3, "●", size=7, color=c, bold=True)
        box(s, xx + 0.52, iy - 0.03, cw_ - 0.74, 0.6, it, size=10.5,
            color=MUTED, line_spacing=1.0)
    if i < n_ - 1:
        chevron(s, xx + cw_ + 0.34 / 2 - 0.12, cy_ + ch_ / 2 - 0.13, w=0.24,
                h=0.26, color=BORDER2)
keyline(s, "Le développement fonctionnel est réalisé ; l'étape suivante est la "
           "qualification terrain.", y=6.48, size=13)
footer(s, 10)
set_notes(s, """POURQUOI CETTE SLIDE — Rester honnête sur l'état du projet : le développement fonctionnel est réalisé et démontré, mais le système n'est pas encore qualifié sur le terrain, et il ne s'agit pas encore d'un déploiement industriel.

CE QU'IL FAUT DIRE — « Le système est développé et fonctionnel : c'est ce que vous venez de voir. La prochaine étape est la qualification terrain : essais de longue durée, calibration physique des capteurs, fiabilité des mesures dans le temps, conditions réseau locales. L'objectif qui suit est la préparation du déploiement : robustesse, maintenance, reproductibilité, puis industrialisation. »

CE QU'IL FAUT MONTRER — Les trois colonnes dans l'ordre, avec un geste progressif. S'arrêter sur la phrase du bas.

À NE PAS DIRE — « déjà déployé dans plusieurs fermes », « performances validées sur le terrain ». Dire : développé, techniquement validé, démontré — et qualification terrain à venir.

TRANSITION — « Un tel système est le fruit d'une équipe. »""")

# ================================================================ SLIDE 11
s = slide_new()
header(s, "Équipe", "L'équipe AquaPilot")
roles = [
    ("DÉVELOPPEMENT IOT", TEAL,
     ["ESP32 & capteurs", "Firmware QUAFIRMWARE", "Lecture des mesures"]),
    ("DÉVELOPPEMENT\nPLATEFORME", BLUE,
     ["API FastAPI", "Base de données MySQL", "Intégration bassin → plateforme"]),
    ("DÉCISION & DONNÉES", GREEN,
     ["Analyse des mesures", "Règles de décision", "Recommandations"]),
    ("INTERFACE & VALIDATION", AMBER,
     ["Interface web", "Tests & validation", "Démonstration"]),
]
n_ = 4
cw_ = (CW - 3 * 0.16) / n_
cy_ = 1.66
ch_ = 4.10
for i, (tit, c, items) in enumerate(roles):
    xx = MX + i * (cw_ + 0.16)
    cd = card(s, xx, cy_, cw_, ch_, fill=CARD, border=BORDER, adj=0.06,
              line_w=1.2)
    box(s, xx + 0.18, cy_ + 0.24, cw_ - 0.36, 0.72, tit, size=12.5, color=c,
        bold=True, line_spacing=1.0, spc=80)
    ln_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                             Inches(xx + 0.18), Inches(cy_ + 1.06),
                             Inches(0.42), Pt(1.4))
    ln_.fill.solid(); ln_.fill.fore_color.rgb = c
    ln_.line.fill.background(); ln_.shadow.inherit = False
    for j, it in enumerate(items):
        iy = cy_ + 1.30 + j * 0.62
        box(s, xx + 0.20, iy, 0.24, 0.3, "●", size=7, color=c, bold=True)
        box(s, xx + 0.46, iy - 0.03, cw_ - 0.64, 0.6, it, size=10.5,
            color=MUTED, line_spacing=1.0)
    box(s, xx + 0.18, cy_ + ch_ - 0.56, cw_ - 0.36, 0.3, "Membre de l'équipe — "
        "à compléter", size=9, color=FAINT, italic=True, align=PP_ALIGN.CENTER)
box(s, MX, 6.14, CW, 0.3,
    "Chaque rôle couvre une couche du système — du bassin à l'interface.",
    size=11, color=MUTED, align=PP_ALIGN.CENTER)
footer(s, 11)
set_notes(s, """POURQUOI CETTE SLIDE — Montrer que l'équipe est structurée autour des couches du système, pas autour de fonctions vagues. Les noms sont à compléter par l'équipe réelle avant la soutenance.

CE QU'IL FAUT DIRE — « L'équipe AquaPilot couvre quatre rôles. Le développement IoT : l'ESP32, les capteurs, le firmware. Le développement plateforme : l'API, la base de données, l'intégration du bassin à la plateforme. Les données et la décision : l'analyse, les règles, les recommandations. L'interface et la validation : l'interface web, les tests, la démonstration. »

CE QU'IL FAUT MONTRER — Chaque carte avec le nom réel du membre (à insérer sur la slide avant l'impression). Si un rôle est couvert par plusieurs personnes, le dire à l'oral.

TRANSITION — « Un dernier mot pour conclure. »""")

# ================================================================ SLIDE 12
s = slide_new()
# fond photo assombrie
s.shapes.add_picture("img/hero_pond.png", 0, 0, SLIDE_W, SLIDE_H)
ov = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
ov.fill.solid()
ov.fill.fore_color.rgb = RGBColor(0x05, 0x13, 0x22)
ov.line.fill.background()
ov.shadow.inherit = False
# opacité via XML
import copy
sf = ov.fill.fore_color._xFill if hasattr(ov.fill.fore_color, "_xFill") else None
solidFill = ov.fill._xPr.find(qn("a:solidFill"))
srgb = solidFill.find(qn("a:srgbClr"))
alpha = srgb.makeelement(qn("a:alpha"), {"val": "78000"})
srgb.append(alpha)
# chaîne MESURER -> COMPRENDRE -> AGIR
chips = [("MESURER", TEAL), ("COMPRENDRE", TEAL), ("AGIR", GREEN)]
cw_ = 2.50
tot = 3 * cw_ + 2 * 0.42
xx0 = (13.333 - tot) / 2
yy = 1.52
for i, (lab, c) in enumerate(chips):
    xx = xx0 + i * (cw_ + 0.42)
    cd = card(s, xx, yy, cw_, 0.62, fill=CARD, border=c, adj=0.5, line_w=1.4)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 14.5, c, bold=True, spc=160)
    if i < 2:
        chevron(s, xx + cw_ + 0.42 / 2 - 0.12, yy + 0.20, w=0.24, h=0.24,
                color=TEAL)
box(s, MX, 2.44, CW, 0.34,
    "Bassin  →  Capteurs  →  Données  →  Analyse  →  Décision", size=12,
    color=MUTED, align=PP_ALIGN.CENTER, spc=60)
box(s, 0.9, 3.10, 11.53, 1.1,
    "AquaPilot transforme une donnée du bassin\nen décision exploitable.",
    size=26, color=WHITE, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.12)
box(s, 0.9, 4.55, 11.53, 0.5, "DU BASSIN À LA DÉCISION.", size=17,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER, spc=380)
box(s, 0.9, 5.30, 11.53, 0.4, "Merci pour votre attention.", size=13,
    color=MUTED, align=PP_ALIGN.CENTER)
footer(s, 12)
set_notes(s, """POURQUOI CETTE SLIDE — Refermer sur la promesse exacte du projet, sans sur-vendre : AquaPilot transforme une donnée du bassin en décision exploitable.

CE QU'IL FAUT DIRE — « Pour conclure : AquaPilot relie trois temps — mesurer, comprendre, agir. La donnée naît dans le bassin, passe par les capteurs, l'analyse, et devient une décision. Le développement fonctionnel est réalisé ; l'étape suivante est la qualification terrain. Du bassin à la décision. Merci pour votre attention. »

CE QU'IL FAUT MONTRER — La slide en elle-même ; laisser la phrase « Du bassin à la décision » poser. Puis ouvrir la démo si elle n'a pas encore eu lieu, ou ouvrir les questions.

À NE PAS DIRE — Aucune projection de chiffre économique, aucun déploiement industriel affirmé. Rester sur : système développé, démontré, à qualifier sur le terrain.

FIN — Accueillir les questions en reprenant le vocabulaire du deck : mesure, situation, alerte, analyse, recommandation, action.""")

prs.save("AquaPilot_Presentation_Finale.pptx")
print("AquaPilot_Presentation_Finale.pptx — 12 slides enregistrées")
