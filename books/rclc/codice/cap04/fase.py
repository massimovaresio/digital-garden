"""Transizione di fase per 3-SAT casuale.

Per n simboli e m clausole casuali di 3 letterali, stima la probabilità
che la formula sia soddisfacibile e il lavoro (nodi visitati) di un DPLL
essenziale, al variare del rapporto m/n.
"""
import random


def dpll(clausole, assegn, contatore):
    contatore[0] += 1
    # propagazione delle clausole unitarie
    clausole = list(clausole)
    while True:
        nuove = []
        unit = None
        for c in clausole:
            if any(assegn.get(abs(l)) == (l > 0) for l in c):
                continue
            libere = [l for l in c if abs(l) not in assegn]
            if not libere:
                return False
            if len(libere) == 1 and unit is None:
                unit = libere[0]
            nuove.append(c)
        clausole = nuove
        if not clausole:
            return True
        if unit is None:
            break
        assegn = {**assegn, abs(unit): unit > 0}
    s = next(abs(l) for c in clausole for l in c if abs(l) not in assegn)
    return (dpll(clausole, {**assegn, s: True}, contatore)
            or dpll(clausole, {**assegn, s: False}, contatore))


def formula_casuale(n, m, rng):
    return [[v * rng.choice([1, -1]) for v in rng.sample(range(1, n + 1), 3)]
            for _ in range(m)]


def esperimento(n=20, rapporti=None, prove=40, seme=1):
    rng = random.Random(seme)
    rapporti = rapporti or [r / 4 for r in range(4, 33)]
    prob, lavoro = [], []
    for r in rapporti:
        sod, nodi = 0, 0
        for _ in range(prove):
            cont = [0]
            sod += dpll(formula_casuale(n, round(r * n), rng), {}, cont)
            nodi += cont[0]
        prob.append(sod / prove)
        lavoro.append(nodi / prove)
    return rapporti, prob, lavoro


if __name__ == "__main__":
    for r, p, w in zip(*esperimento()):
        print(f"m/n = {r:4.2f}   P(sodd.) = {p:4.2f}   nodi medi = {w:7.1f}")
