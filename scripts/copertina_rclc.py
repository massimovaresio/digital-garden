"""Genera la copertina della nota sul libro RCLC.

Uso:  python3 scripts/copertina_rclc.py
Scrive public/assets/images/rclc-copertina.png (proporzioni come le altre
copertine del garden, circa 11:6).
"""
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Circle  # noqa: E402

FONDO = "#14213d"
TESTO = "#f5f3ee"
ACCENTO = "#fca311"
TENUE = "#8da9c4"

LARGHEZZA, ALTEZZA = 16, 8.73  # pollici, a 100 dpi: 1600 x 873

fig = plt.figure(figsize=(LARGHEZZA, ALTEZZA), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, LARGHEZZA)
ax.set_ylim(0, ALTEZZA)
ax.axis("off")
fig.patch.set_facecolor(FONDO)

# Un grafo di "mondi" collegati, con i simboli delle logiche del libro.
nodi = {
    "⊨": (11.2, 6.6),
    "⊑": (13.6, 6.9),
    "□": (10.0, 4.4),
    "◇": (12.6, 4.8),
    "G": (14.6, 4.0),
    "⊢": (11.4, 2.2),
    "not": (13.9, 1.8),
}
archi = [("⊨", "⊑"), ("⊨", "□"), ("⊨", "◇"), ("⊑", "◇"), ("⊑", "G"),
         ("□", "⊢"), ("◇", "⊢"), ("◇", "not"), ("G", "not"), ("⊢", "not")]
for a, b in archi:
    (x1, y1), (x2, y2) = nodi[a], nodi[b]
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=18, lw=1.6, color=TENUE,
                                 shrinkA=34, shrinkB=34, alpha=0.8))
# un ciclo sul nodo G, come nelle tracce a lazo
xg, yg = nodi["G"]
ax.add_patch(FancyArrowPatch((xg + 0.35, yg + 0.45), (xg + 0.55, yg - 0.2),
                             connectionstyle="arc3,rad=-1.6", arrowstyle="-|>",
                             mutation_scale=16, lw=1.6, color=TENUE, alpha=0.8))
for etichetta, (x, y) in nodi.items():
    ax.add_patch(Circle((x, y), 0.52, facecolor=FONDO, edgecolor=ACCENTO, lw=2.4))
    dim = 22 if len(etichetta) > 1 else 30
    stile = "italic" if etichetta in ("G", "not") else "normal"
    ax.text(x, y, etichetta, color=TESTO, fontsize=dim, ha="center",
            va="center", family="DejaVu Sans", style=stile)

# Titolo
ax.text(0.9, 6.3, "Rappresentazione\ndella conoscenza", color=TESTO,
        fontsize=50, family="DejaVu Serif", weight="bold", va="center",
        linespacing=1.15)
ax.text(0.9, 4.75, "e logica computazionale", color=TESTO, fontsize=36,
        family="DejaVu Serif", va="center")
ax.plot([0.9, 6.2], [3.95, 3.95], color=ACCENTO, lw=3)
ax.text(0.9, 3.25, "Libro di studio per l'esame", color=ACCENTO,
        fontsize=26, family="DejaVu Sans", va="center")
ax.text(0.9, 2.25, "risoluzione · Prolog · CLP · ASP · logiche descrittive\n"
        "default · planning · logiche modali · LTL", color=TENUE,
        fontsize=19, family="DejaVu Sans", va="center", linespacing=1.5)

uscita = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                      "public", "assets", "images", "rclc-copertina.png")
fig.savefig(uscita, facecolor=FONDO)
print("Scritto", os.path.normpath(uscita))
