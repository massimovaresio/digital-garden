"""Stile comune dei grafici del libro (Matplotlib e Plotly).

Le pagine importano da qui colori e funzioni. I grafici interattivi diventano
HTML autonomo: il sito è statico e non serve un server Python.
"""

import matplotlib.pyplot as plt
from IPython.display import HTML, display

BLU, ARANCIO, VERDE = "#257de0", "#f47230", "#00b894"
CHIARO = "#cce3fd"  # riempimento tenue
TESTO, TENUE, GRIGLIA = "#191919", "#666666", "#e3e3e3"

plt.rcParams.update({
    "figure.dpi": 130, "figure.facecolor": "white", "axes.facecolor": "white",
    "font.size": 10, "text.color": TESTO, "axes.labelcolor": TESTO,
    "axes.edgecolor": TENUE, "xtick.color": TENUE, "ytick.color": TENUE,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": False, "grid.color": GRIGLIA, "grid.linewidth": 0.8,
    "lines.linewidth": 2,
})


def grafo(ax, G, pos, colori=CHIARO, archi=None, etichette_archi=None, dim=620):
    """Disegna un grafo; ``archi`` è l'elenco degli archi da evidenziare."""
    import networkx as nx
    evid = {frozenset(e) for e in (archi or [])}
    normali = [e for e in G.edges if frozenset(e) not in evid]
    forti = [e for e in G.edges if frozenset(e) in evid]
    nx.draw_networkx_edges(G, pos, normali, ax=ax, edge_color="#9a9a9a", width=1.4, node_size=dim)
    nx.draw_networkx_edges(G, pos, forti, ax=ax, edge_color=ARANCIO, width=3, node_size=dim)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=colori, edgecolors=BLU,
                           linewidths=1.5, node_size=dim)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=10, font_color=TESTO)
    if etichette_archi:
        nx.draw_networkx_edge_labels(G, pos, etichette_archi, ax=ax, font_size=9, rotate=False)
    ax.set_axis_off()
    ax.margins(0.12)


def interattivo(fig, altezza=440):
    """Mostra una figura Plotly come HTML, senza MathJax né RequireJS."""
    fig.update_layout(
        height=altezza, template="plotly_white", showlegend=False,
        font=dict(size=13, color=TESTO), margin=dict(l=50, r=20, t=60, b=40),
        paper_bgcolor="white", plot_bgcolor="white", dragmode=False,
    )
    codice = fig.to_html(full_html=False, include_plotlyjs="cdn", include_mathjax=False,
                         config={"displayModeBar": False, "responsive": True})
    display(HTML(f'<div class="grafico-interattivo">{codice}</div>'))


def assi_centrati(ax, x=(-5, 5), y=(-5, 5), uguali=False):
    """Assi che si incrociano nell'origine, con griglia leggera."""
    ax.set(xlim=x, ylim=y)
    if uguali:
        ax.set_aspect("equal")
    ax.axhline(0, color=TENUE, lw=1, zorder=1)
    ax.axvline(0, color=TENUE, lw=1, zorder=1)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.grid(True)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def cursore(fig, gruppi, etichette, titoli, attivo=0, prefisso="", fissi=0):
    """Aggiunge un cursore: ``gruppi[i]`` è il numero di tracce del passo i.

    Le prime ``fissi`` tracce della figura restano sempre visibili.
    """
    passi, inizio, totale = [], fissi, fissi + sum(gruppi)
    for g, e, t in zip(gruppi, etichette, titoli):
        vis = [i < fissi or inizio <= i < inizio + g for i in range(totale)]
        passi.append(dict(method="update", label=e, args=[{"visible": vis}, {"title.text": t}]))
        inizio += g
    for traccia, v in zip(fig.data, passi[attivo]["args"][0]["visible"]):
        traccia.visible = v
    fig.update_layout(title=dict(text=titoli[attivo], font_size=15),
                      sliders=[dict(active=attivo, steps=passi, pad=dict(t=35),
                                    currentvalue=dict(prefix=prefisso))])


def freccia(ax, a, b, colore=BLU, nome=None, dove=(6, 6), **k):
    """Vettore da ``a`` a ``b``, con il nome scritto vicino alla punta."""
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=colore, lw=2.2,
                                          mutation_scale=15, shrinkA=0, shrinkB=0, **k), zorder=3)
    if nome:
        ax.annotate(nome, b, xytext=dove, textcoords="offset points", fontsize=11)
