"""Valutazione bottom-up della chiusura transitiva, round per round.

Confronta la valutazione ingenua (a ogni round riapplica le regole a tutti
i fatti) con quella semi-ingenua (usa almeno un fatto nuovo del round
precedente). Il risultato è lo stesso; cambia il numero di applicazioni.
Uso: python3 bottom_up.py
"""
import sys
sys.dont_write_bytecode = True

COLLEGAMENTI = {("torino", "milano"), ("milano", "bologna"),
                ("bologna", "firenze"), ("firenze", "roma"),
                ("genova", "milano")}


def passo(raggiunge, usabili):
    """raggiunge(X,Z) :- raggiunge(X,Y), collegamento(Y,Z), con raggiunge da 'usabili'."""
    nuovi, prove = set(), 0
    for (x, y) in usabili:
        for (y2, z) in COLLEGAMENTI:
            prove += 1
            if y == y2 and (x, z) not in raggiunge:
                nuovi.add((x, z))
    return nuovi, prove


def valuta(semi_ingenua):
    raggiunge = set(COLLEGAMENTI)        # prima regola: i casi base
    delta, round_, totale = set(raggiunge), 0, 0
    print(f"round 0: {len(raggiunge)} fatti (i collegamenti diretti)")
    while delta:
        round_ += 1
        usabili = delta if semi_ingenua else raggiunge
        nuovi, prove = passo(raggiunge, usabili)
        totale += prove
        raggiunge |= nuovi
        elenco = ", ".join(f"{x}->{z}" for x, z in sorted(nuovi)) or "nessuno"
        print(f"round {round_}: {prove:3d} confronti, nuovi: {elenco}")
        delta = nuovi
    print(f"punto fisso: {len(raggiunge)} fatti, {totale} confronti in tutto\n")


print("== valutazione ingenua ==")
valuta(semi_ingenua=False)
print("== valutazione semi-ingenua ==")
valuta(semi_ingenua=True)
