#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Applique les modifications v5 à build_v5.py (copie de build_v4.py).
Chaque patch : replacement exact, vérifié (1 occurrence)."""

SRC = "build_v5.py"
src = open(SRC, encoding="utf-8").read()

PATCHES = []

# ---------------------------------------------------------------- P1 : helper logo
PATCHES.append(("P1-logo-helper",
'''def footer(s, n, active=None, path=True):''',
'''def logo(s):
    """Pastille AquaPilot, coin haut droit, taille constante (slides de contenu)."""
    s.shapes.add_picture("img/logo.png", Inches(12.50), Inches(0.24),
                         Inches(0.36), Inches(0.36))


def footer(s, n, active=None, path=True):'''))

# ---------------------------------------------------------------- P2 : S1 logo + wordmark + slogan 34
PATCHES.append(("P2-S1",
'''s.shapes.add_picture("img/title_gradient.png", Inches(0.60), Inches(1.30),
                     Inches(4.50), Inches(4.50 * 236 / 1256))
box(s, 0.62, 2.42, 4.60, 0.55, "DU BASSIN", size=28, color=TEAL, bold=True,
    spc=280)
box(s, 0.62, 3.02, 4.60, 0.55, "À LA DÉCISION", size=28, color=TEAL,
    bold=True, spc=280)''',
'''s.shapes.add_picture("img/logo.png", Inches(0.60), Inches(1.24),
                     Inches(0.60), Inches(0.60))
s.shapes.add_picture("img/title_gradient.png", Inches(1.34), Inches(1.30),
                     Inches(3.95), Inches(3.95 * 236 / 1256))
box(s, 0.62, 2.42, 4.60, 0.62, "DU BASSIN", size=34, color=TEAL, bold=True,
    spc=280)
box(s, 0.62, 3.08, 4.60, 0.62, "À LA DÉCISION", size=34, color=TEAL,
    bold=True, spc=280)'''))

# ---------------------------------------------------------------- P3 : S2 destination BASSIN -> ACTION
PATCHES.append(("P3-S2",
'''s.shapes.add_picture("img/v2_wave.png", Inches(0.55), Inches(3.30),
                     Inches(12.23), Inches(1.02))''',
'''s.shapes.add_picture("img/v2_wave.png", Inches(0.55), Inches(3.30),
                     Inches(12.23), Inches(1.02))
logo(s)
box(s, 0.20, 1.94, 1.50, 0.30, "BASSIN", size=10, color=TEAL, bold=True,
    spc=200, align=PP_ALIGN.CENTER)
box(s, 11.63, 1.94, 1.50, 0.30, "ACTION", size=10, color=GREEN, bold=True,
    spc=200, align=PP_ALIGN.CENTER)
box(s, 12.80, 3.52, 0.45, 0.40, "→", size=16, color=GREEN, bold=True,
    align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P4 : S2 notes
PATCHES.append(("P4-S2-notes",
'''CE QU'IL FAUT DIRE — « Nous partons du problème, nous présentons la solution, le matériel et les technologies, les étapes de développement, le fonctionnement de la décision, la démonstration, l'évolution du projet, l'équipe et la conclusion. »''',
'''CE QU'IL FAUT DIRE — « Nous partons du problème, nous présentons la solution, le matériel et les technologies, les étapes de développement, le fonctionnement de la décision, la démonstration, l'évolution du projet, l'équipe et la conclusion — un chemin qui va du bassin à l'action. »'''))

# ---------------------------------------------------------------- P5 : S3 header logo
PATCHES.append(("P5-S3-header",
'''header(s, "Le problème", "Mesurer ne suffit pas.")''',
'''header(s, "Le problème", "Mesurer ne suffit pas.")
logo(s)'''))

# ---------------------------------------------------------------- P6 : S3 repères avec pictos
PATCHES.append(("P6-S3-params",
'''params = [("Température", TEAL), ("pH", BLUE), ("Turbidité", AMBER),
          ("Niveau d'eau", GREEN), ("Réserve d'aliment", WHITE)]
for i, (lab, c) in enumerate(params):
    yy = 1.60 + i * 0.52
    cd = card(s, 3.85, yy, 1.95, 0.42, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, c, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)''',
'''params = [("Température", TEAL, "ps_temp"), ("pH", BLUE, "ps_ph"),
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
    _set_font(r, 10.5, WHITE, bold=True)'''))

# ---------------------------------------------------------------- P7 : S3 incertitude != decision
PATCHES.append(("P7-S3-incertitude",
'''box(s, bx + 1.45, 3.06, bw - 1.70, 0.4, "INCERTITUDE", size=14,
    color=CORAL, bold=True, spc=200)
box(s, bx + 1.45, 3.50, bw - 1.70, 0.6, "Ni situation, ni priorité,\\nni action possible.",
    size=10.5, color=MUTED, line_spacing=1.1)''',
'''box(s, bx + 1.45, 3.06, bw - 1.70, 0.4, "INCERTITUDE", size=14,
    color=CORAL, bold=True, spc=200)
box(s, bx + 1.45, 3.52, bw - 1.70, 0.4, "UNE MESURE ≠ UNE DÉCISION",
    size=11.5, color=WHITE, bold=True, spc=60)'''))

# ---------------------------------------------------------------- P8 : S3 phrase finale unique
PATCHES.append(("P8-S3-final",
'''# phrase finale, très forte
box(s, MX, 6.06, CW, 0.4, "Le problème n'est pas de mesurer.", size=19,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)
box(s, MX, 6.44, CW, 0.4,
    "Le problème est de savoir quand agir et quoi faire.", size=19,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER)''',
'''# phrase finale, très forte
box(s, MX, 6.22, CW, 0.45,
    "Le véritable enjeu est de savoir quand agir et quoi faire.", size=20,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P9 : S3 notes
PATCHES.append(("P9-S3-notes",
'''CE QU'IL FAUT MONTRER — La photo, les cinq repères, puis le chemin : DONNÉE (fluide), INCERTITUDE (s'arrêter sur le point d'interrogation), DÉCISION. Lire le message final à voix haute.''',
'''CE QU'IL FAUT MONTRER — La photo, les cinq repères, le bloc « Une mesure ≠ une décision » dans la zone d'incertitude, puis le chemin : DONNÉE (fluide), INCERTITUDE (s'arrêter sur le point d'interrogation), DÉCISION. Lire le message final à voix haute.'''))

# ---------------------------------------------------------------- P10 : S4 logo
PATCHES.append(("P10-S4-header",
'''header(s, "La solution", "AquaPilot relie la mesure à l'action")''',
'''header(s, "La solution", "AquaPilot relie la mesure à l'action")
logo(s)'''))

# ---------------------------------------------------------------- P11 : S4 pipelines à icônes
PATCHES.append(("P11-S4-lanes",
'''lanes = [
    (1.84, "TEMPS RÉEL", TEAL,
     [("BASSIN", CARD, BORDER, WHITE), ("MESURE", CARD, BORDER, WHITE),
      ("ALERTE", CARD, TEAL, WHITE), ("ACTION", GREEN, GREEN, DARKTXT)]),
    (2.84, "HISTORIQUE", BLUE,
     [("MESURES", CARD, BORDER, WHITE), ("ANALYSE", CARD, BLUE, WHITE),
      ("RECOMMANDATION", CARD, BLUE, WHITE), ("ACTION", GREEN, GREEN,
                                               DARKTXT)]),
]
cw_ = 1.95
gap_ = 0.45
tot = 4 * cw_ + 3 * gap_
xs = 2.25''',
'''lanes = [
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
xs = 2.25'''))

PATCHES.append(("P12-S4-loop",
'''    for j, (clab, fc, bc, tc) in enumerate(chips):
        xx = xs + j * (cw_ + gap_)
        cd = card(s, xx, ly, cw_, 0.52, fill=fc, border=bc, adj=0.5,
                  line_w=1.2)
        tf = cd.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = clab
        _set_font(r, 10.5 if len(clab) > 8 else 11.5, tc, bold=True, spc=60)
        if j < 3:
            box(s, xx + cw_, ly + 0.06, gap_, 0.4, "→", size=14,
                color=FAINT, bold=True, align=PP_ALIGN.CENTER)''',
'''    for j, (clab, ic, fc, bc, tc) in enumerate(chips):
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
                color=FAINT, bold=True, align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P13 : S5 logo + pictos
PATCHES.append(("P13-S5-header",
'''header(s, "Matériel & technologies · 1/2", "La donnée naît dans le bassin")''',
'''header(s, "Matériel & technologies · 1/2", "La donnée naît dans le bassin")
logo(s)'''))

PATCHES.append(("P14-S5-pills",
'''left_pills = [("Température", 2.05), ("pH", 2.95), ("Turbidité", 3.85)]
right_pills = [("Niveau", 2.45), ("Aliment", 3.35)]
for lab, yy in left_pills:
    cd = card(s, 0.35, yy, 2.00, 0.44, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, TEAL, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
    hline(s, 2.35, yy + 0.22, 1.02, color=BORDER2, thick=1.0)
for lab, yy in right_pills:
    cd = card(s, 10.43, yy, 2.00, 0.44, fill=CARD, border=BORDER, adj=0.5,
              line_w=1.0)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = "●  "
    _set_font(r, 9, TEAL, bold=True)
    r = p.add_run(); r.text = lab
    _set_font(r, 10.5, WHITE, bold=True)
    hline(s, 9.96, yy + 0.22, 0.47, color=BORDER2, thick=1.0)''',
'''left_pills = [("Température", 2.05, "ps_temp"), ("pH", 2.95, "ps_ph"),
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
    hline(s, 9.96, yy + 0.22, 0.47, color=BORDER2, thick=1.0)'''))

# ---------------------------------------------------------------- P15 : S6 logo
PATCHES.append(("P15-S6-header",
'''header(s, "Matériel & technologies · 2/2", "Du bassin à la plateforme")''',
'''header(s, "Matériel & technologies · 2/2", "Du bassin à la plateforme")
logo(s)'''))

# ---------------------------------------------------------------- P16 : S6 descriptions courtes
PATCHES.append(("P16-S6-cols",
'''    ("img/v3_v_bassin.png", None, "BASSIN", WHITE, "Les capteurs mesurent"),
    ("img/v3_v_station.png", None, "STATION", BLUE,
     "L'ESP32 prépare la mesure"),
    (None, "ic_internet", "RÉSEAU", BLUE, "Wi-Fi · HTTPS"),
    ("img/v3_cap_cell.png", None, "AQUAPILOT", TEAL, "Analyse et décision"),
    ("img/v3_v_user.png", None, "UTILISATEUR", GREEN,
     "Consultation à distance"),''',
'''    ("img/v3_v_bassin.png", None, "BASSIN", WHITE, "Capteurs"),
    ("img/v3_v_station.png", None, "STATION", BLUE,
     "ESP32 + QUAFIRMWARE"),
    (None, "ic_internet", "RÉSEAU", BLUE, "Wi-Fi · HTTPS"),
    ("img/v3_cap_cell.png", None, "AQUAPILOT", TEAL,
     "FastAPI · MySQL · React"),
    ("img/v3_v_user.png", None, "UTILISATEUR", GREEN,
     "Supervision à distance"),'''))

# ---------------------------------------------------------------- P17 : S6 technos en blocs
PATCHES.append(("P17-S6-tech",
'''box(s, MX, 4.95, CW, 0.3,
    "ESP32  ·  Wi-Fi  ·  HTTPS  ·  FastAPI  ·  MySQL  ·  React", size=9.5,
    color=FAINT, align=PP_ALIGN.CENTER, spc=80)
box(s, MX, 6.20, CW, 0.4,
    "Le bassin reste sur le terrain. L'information reste accessible à "
    "distance.", size=15, color=TEAL, bold=True, align=PP_ALIGN.CENTER)''',
'''box(s, MX, 4.72, CW, 0.26, "LES TECHNOLOGIES", size=8.5, color=FAINT,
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
    "distance.", size=15, color=TEAL, bold=True, align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P18 : S7 logo + frise direction + 138 imposant
PATCHES.append(("P18-S7-header",
'''header(s, "Développement", "Construit couche par couche")''',
'''header(s, "Développement", "Construit couche par couche")
logo(s)'''))

PATCHES.append(("P19-S7-preuve",
'''# bloc preuves, très visible
pb = card(s, 2.42, 4.45, 8.50, 1.85, fill=CARD, border=BORDER, adj=0.07,
          line_w=1.3)
runs_box(s, 2.70, 4.68, 3.50, 0.8,
         [("138 ", 46, TEAL, True, None), ("TESTS", 19, WHITE, True, 160)],
         align=PP_ALIGN.CENTER)
box(s, 2.70, 5.60, 3.50, 0.5, "unitaires & intégration", size=11.5,
    color=MUTED, align=PP_ALIGN.CENTER)
vline(s, 6.42, 4.80, 1.15, color=BORDER, thick=1.0)
box(s, 6.85, 5.05, 2.45, 0.35, "✓", size=16, color=GREEN, bold=True,
    align=PP_ALIGN.CENTER)
box(s, 6.75, 5.42, 2.65, 0.55, "Build frontend vérifié", size=12, color=WHITE,
    bold=True, align=PP_ALIGN.CENTER)
vline(s, 9.55, 4.80, 1.15, color=BORDER, thick=1.0)
box(s, 9.90, 5.05, 0.7, 0.35, "✓", size=16, color=GREEN, bold=True,
    align=PP_ALIGN.CENTER)
box(s, 9.75, 5.42, 2.45, 0.55, "Syntaxe Python vérifiée", size=12,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)''',
'''# frise à direction évidente — terrain → système → intelligence → interface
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
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P20 : S8 refonte (chaîne 7 étapes + exemple réel)
PATCHES.append(("P20-S8-header",
'''header(s, "Fonctionnement de la décision", "Comment AquaPilot décide")''',
'''header(s, "Fonctionnement de la décision", "Comment AquaPilot décide")
logo(s)'''))

PATCHES.append(("P21-S8-body",
'''# gauche : graphique réel
ch_im = Image.open("img/v2_chart_ph.png")
ratio = ch_im.size[1] / ch_im.size[0]
ch_w = 3.85
ch_h = ch_w * ratio
s.shapes.add_picture("img/v2_chart_ph.png", Inches(MX), Inches(1.95),
                     Inches(ch_w), Inches(ch_h))
cap = card(s, 1.10, 1.78, 2.60, 0.46, fill=CARD, border=AMBER, adj=0.5,
           line_w=1.2)
tf = cap.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "ÉVOLUTION PRÉOCCUPANTE"
_set_font(r, 10.5, AMBER, bold=True, spc=100)
# centre : AquaPilot analyse la situation
ex, ew = 4.85, 3.70
mot = card(s, ex, 2.05, ew, 1.15, fill=CARD2, border=TEAL, adj=0.10,
           line_w=1.6)
card_center_text(mot, [{"t": "AQUAPILOT", "s": 16, "c": TEAL, "b": True,
                        "spc": 220},
                       {"t": "analyse la situation", "s": 11.5,
                        "c": MUTED}], space_before=4)
box(s, ex + ew / 2 - 0.15, 3.30, 0.3, 0.25, "↓", size=13, color=TEAL,
    bold=True, align=PP_ALIGN.CENTER)
outs = [("Situation", WHITE, BORDER2), ("Gravité", WHITE, BORDER2),
        ("Action recommandée", DARKTXT, GREEN)]
for i, (lab, tc, bc) in enumerate(outs):
    yy = 3.58 + i * 0.56
    cd = card(s, ex, yy, ew, 0.48, fill=GREEN if i == 2 else CARD, border=bc,
              adj=0.5, line_w=1.2)
    tf = cd.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = lab
    _set_font(r, 11, tc, bold=True)
    if i < 2:
        box(s, ex + ew / 2 - 0.15, yy + 0.485, 0.3, 0.18, "↓", size=9,
            color=FAINT, align=PP_ALIGN.CENTER)
# droite : la décision concrète
dx, dw = 9.00, 13.333 - MX - 9.00
dec = card(s, dx, 1.95, dw, 4.10, fill=CARD2, border=GREEN, adj=0.06,
           line_w=1.5)
tf = dec.text_frame
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "RECOMMANDATION"
_set_font(r, 10.5, GREEN, bold=True, spc=200)
p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(12)
r = p2.add_run()
r.text = ("Vérifiez le pH du bassin puis contrôlez les conditions de "
          "traitement de l'eau.")
_set_font(r, 17, WHITE)
p2.line_spacing = 1.25
p3 = tf.add_paragraph()
p3.alignment = PP_ALIGN.CENTER
p3.space_before = Pt(12)
r = p3.add_run(); r.text = "→  action proposée"
_set_font(r, 10.5, GREEN, bold=True)
chevron(s, 4.52, 3.95, w=0.22, h=0.22, color=TEAL)
chevron(s, 8.70, 3.95, w=0.22, h=0.22, color=GREEN)''',
'''# chaîne de décision — 7 étapes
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
ch_w = 3.85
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
chevron(s, 8.72, 4.10, w=0.22, h=0.22, color=GREEN)
box(s, MX, 6.28, 7.30, 0.3,
    "La recommandation est le résultat final de cette chaîne.", size=11,
    color=MUTED, align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P22 : S8 notes
PATCHES.append(("P22-S8-notes",
'''set_notes(s, """POURQUOI CETTE SLIDE — Répondre à la question « Comment AquaPilot décide-t-il ? » avec un vrai exemple : une décision concrète, lisible par un exploitant.

CE QU'IL FAUT DIRE — « Comment AquaPilot décide ? Il ne regarde jamais une mesure isolée : le moteur d'aide à la décision croise la valeur actuelle, l'historique, la tendance, la durée de la situation, la qualité de la mesure et le contexte — à partir de règles, pas de boîte noire. Regardez l'exemple : le pH du bassin évolue de façon préoccupante sur 72 heures. AquaPilot analyse la situation et produit une recommandation claire : vérifier le pH du bassin puis contrôler les conditions de traitement de l'eau. »

CE QU'IL FAUT MONTRER — Le graphique (montrer la pente), le badge « Évolution préoccupante », le bloc AquaPilot, puis lire la recommandation à voix haute.

À NE PAS DIRE — « L'IA prédit la mortalité », « le système apprend tout seul ». Ne jamais afficher de variable interne (critique_max, avertissement_max, valeurs brutes).

TRANSITION — « Tout cela, nous ne l'expliquons pas : nous le montrons. »""")''',
'''set_notes(s, """POURQUOI CETTE SLIDE — La question du jury : « Comment AquaPilot décide-t-il ? » Réponse en deux couches : le principe (la chaîne de 7 étapes), puis la preuve (l'exemple réel) — sans jamais exposer les variables internes.

CE QU'IL FAUT DIRE — « AquaPilot ne décide jamais à partir d'une mesure isolée. Il en regarde plusieurs, les place dans l'historique, évalue la tendance et le contexte, identifie la situation, la priorise — et seulement alors il produit une action. Regardez l'exemple réel : sur ce graphique du pH, une situation stable devient une évolution préoccupante ; à la fin de la chaîne, AquaPilot produit cette recommandation : vérifier le pH du bassin puis contrôler les conditions de traitement de l'eau. »

CE QU'IL FAUT MONTRER — Balayer la chaîne de gauche à droite, puis pointer les deux zones du graphique (stable, puis évolution préoccupante) et lire la recommandation à voix haute.

À NE PAS DIRE — « L'IA prédit la mortalité », « le système apprend tout seul », ou tout nom de variable interne (critique_max, avertissement_max, 20.888…).

TRANSITION — « Tout cela, nous ne l'expliquons pas : nous le montrons. »""")'''))

# ---------------------------------------------------------------- P23 : S9 transition scénique
PATCHES.append(("P23-S9-header",
'''header(s, "La preuve", "Démonstration — du bassin à la décision")''',
'''header(s, "La preuve", "Démonstration")
logo(s)
box(s, MX, 1.30, CW, 0.30, "Du bassin à la décision", size=13, color=MUTED,
    align=PP_ALIGN.CENTER, spc=100)'''))

PATCHES.append(("P24-S9-phrase",
'''box(s, MX, 4.92, CW, 0.55, "UNE DONNÉE ENTRE.", size=23, color=TEAL,
    bold=True, align=PP_ALIGN.CENTER)
box(s, MX, 5.58, CW, 0.55, "UNE DÉCISION EXPLOITABLE RESSORT.", size=23,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER)
box(s, MX, 6.50, CW, 0.3,
    "La démonstration suit ce parcours, en direct.", size=10.5, color=FAINT,
    align=PP_ALIGN.CENTER)''',
'''box(s, MX, 5.45, CW, 0.6,
    "Nous allons maintenant vérifier ce parcours sur le système réel.",
    size=15, color=TEAL, bold=True, align=PP_ALIGN.CENTER)'''))

# ---------------------------------------------------------------- P25 : S10 numéros 01/02/03 + SUITE + ligne finale
PATCHES.append(("P25-S10-header",
'''header(s, "Évolution", "Évolution du projet")''',
'''header(s, "Évolution", "Évolution du projet")
logo(s)'''))

PATCHES.append(("P26-S10-cols",
'''cols = [
    ("ic_check", "RÉALISÉ", GREEN,
     ["Station", "Transmission", "Plateforme", "Stockage", "Alertes",
      "Analyse", "Recommandations", "Rapports"], True),
    ("ic_gauge", "EN QUALIFICATION", AMBER,
     ["Essais longue durée", "Calibration", "Fiabilité", "Réseau local"],
     False),
    ("ic_cible", "SUITE DU PROJET", BLUE,
     ["Déploiement reproductible", "Robustesse", "Maintenance",
      "Industrialisation"], False),
]''',
'''cols = [
    ("01", "ic_check", "RÉALISÉ", GREEN,
     ["Station", "Transmission", "Plateforme", "Stockage", "Alertes",
      "Analyse", "Recommandations", "Rapports"], True),
    ("02", "ic_gauge", "EN QUALIFICATION", AMBER,
     ["Essais longue durée", "Calibration", "Fiabilité", "Réseau local"],
     False),
    ("03", "ic_cible", "SUITE", BLUE,
     ["Déploiement reproductible", "Robustesse", "Maintenance",
      "Industrialisation"], False),
]'''))

PATCHES.append(("P27-S10-loop",
'''for i, (ic, tag, c, items, has_photo) in enumerate(cols):
    xx = MX + i * (cw_ + gap_)
    cd = card(s, xx, cy, cw_, chh, fill=CARD, border=BORDER, adj=0.05,
              line_w=1.2, border_color=BORDER2)
    s.shapes.add_picture(f"img/{ic}.png", Inches(xx + 0.25), Inches(cy + 0.28),
                         Inches(0.52), Inches(0.52))
    box(s, xx + 0.92, cy + 0.30, cw_ - 1.1, 0.5, tag, size=14, color=c,
        bold=True, spc=110, anchor=MSO_ANCHOR.MIDDLE)''',
'''for i, (num_, ic, tag, c, items, has_photo) in enumerate(cols):
    xx = MX + i * (cw_ + gap_)
    cd = card(s, xx, cy, cw_, chh, fill=CARD, border=BORDER, adj=0.05,
              line_w=1.2, border_color=BORDER2)
    box(s, xx + 0.22, cy + 0.24, 0.80, 0.55, num_, size=21, color=c,
        bold=True, spc=60)
    s.shapes.add_picture(f"img/{ic}.png", Inches(xx + 1.02), Inches(cy + 0.30),
                         Inches(0.48), Inches(0.48))
    box(s, xx + 1.60, cy + 0.30, cw_ - 1.80, 0.5, tag, size=13, color=c,
        bold=True, spc=80, anchor=MSO_ANCHOR.MIDDLE)'''))

PATCHES.append(("P28-S10-ligne",
'''footer(s, 10, active="COMPRÉHENSION")''',
'''box(s, MX, 6.72, CW, 0.3,
    "Fonctionnel aujourd'hui  →  qualification terrain  →  déploiement "
    "robuste", size=12.5, color=TEAL, bold=True, align=PP_ALIGN.CENTER,
    spc=60)
footer(s, 10, active="COMPRÉHENSION")'''))

# ---------------------------------------------------------------- P29 : S11 logo
PATCHES.append(("P29-S11",
'''header(s, "Équipe", "L'équipe AquaPilot")''',
'''header(s, "Équipe", "L'équipe AquaPilot")
logo(s)'''))

# ---------------------------------------------------------------- P30 : S12 grand logo + MESURER COMPRENDRE AGIR
PATCHES.append(("P30-S12",
'''box(s, 0.9, 2.10, 11.53, 0.4, "AQUAPILOT", size=18, color=TEAL, bold=True,
    align=PP_ALIGN.CENTER, spc=500)
box(s, 0.9, 2.72, 11.53, 0.7, "DU BASSIN À LA DÉCISION", size=34,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER, spc=200)
box(s, 0.9, 3.90, 11.53, 0.4, "Mesurer.   Comprendre.   Agir.", size=15,
    color=MUTED, align=PP_ALIGN.CENTER, spc=220)''',
'''s.shapes.add_picture("img/logo.png", Inches(13.333 / 2 - 0.31),
                     Inches(1.75), Inches(0.62), Inches(0.62))
box(s, 0.9, 2.62, 11.53, 0.7, "DU BASSIN À LA DÉCISION", size=34,
    color=WHITE, bold=True, align=PP_ALIGN.CENTER, spc=200)
box(s, 0.9, 3.55, 11.53, 0.5, "MESURER.   COMPRENDRE.   AGIR.", size=16,
    color=TEAL, bold=True, align=PP_ALIGN.CENTER, spc=220)'''))

# ---------------------------------------------------------------- application
failed = []
for name, old, new in PATCHES:
    n = src.count(old)
    if n != 1:
        failed.append((name, n))
        continue
    src = src.replace(old, new, 1)

if failed:
    for name, n in failed:
        print(f"ÉCHEC {name}: {n} occurrence(s)")
    raise SystemExit(1)

open(SRC, "w", encoding="utf-8").write(src)
print(f"OK — {len(PATCHES)} patches appliqués. Lignes : {src.count(chr(10)) + 1}")
