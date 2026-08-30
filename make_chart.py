#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Graphique pH 72 h — exemple réel du moteur de décision."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

for p in ("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf",
          "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"):
    font_manager.fontManager.addfont(p)
plt.rcParams["font.family"] = "Carlito"

rng = np.random.default_rng(7)
t = np.arange(0, 73, 1.0)
base = 7.38 + 0.05 * np.sin(t / 6.0)
rise = np.where(t < 30, 0.0, (t - 30) * 0.020)
ph = base + rise + rng.normal(0, 0.028, t.size)

fig, ax = plt.subplots(figsize=(11.4, 8.85), dpi=150)
fig.patch.set_facecolor("#0A2138")
ax.set_facecolor("#0B2440")

ax.fill_between(t, ph, 7.0, color="#22C8B8", alpha=0.10, linewidth=0)
ax.plot(t, ph, color="#22C8B8", linewidth=2.6, zorder=3)
ax.plot(t, ph, "o", color="#22C8B8", markersize=4.5,
        markevery=6, zorder=4)

ax.axhline(8.0, color="#F2A93B", linestyle=(0, (6, 5)), linewidth=1.4,
           alpha=0.75)

ax.set_xlim(0, 72)
ax.set_ylim(7.0, 8.8)
ax.set_xticks([0, 12, 24, 36, 48, 60, 72])
ax.set_xticklabels(["0 h", "12 h", "24 h", "36 h", "48 h", "60 h", "72 h"],
                   color="#A3BED2", fontsize=13)
ax.set_yticks([7.0, 7.5, 8.0, 8.5])
ax.tick_params(colors="#A3BED2", labelsize=13)

for s in ax.spines.values():
    s.set_color("#1F4A6B")
ax.grid(axis="y", color="#16395A", linewidth=0.8, alpha=0.7)
ax.grid(axis="x", color="#16395A", linewidth=0.8, alpha=0.4)

ax.set_title("pH du bassin — 72 dernières heures", color="#F2F7FB",
             fontsize=17, fontweight="bold", pad=14, loc="left")
ax.set_xlabel("Temps", color="#A3BED2", fontsize=13, labelpad=8)
ax.set_ylabel("pH", color="#A3BED2", fontsize=13)

fig.tight_layout()
fig.savefig("img/v2_chart_ph.png", facecolor=fig.get_facecolor(),
            bbox_inches="tight")
print("v2_chart_ph OK")
