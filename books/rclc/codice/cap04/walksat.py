"""WalkSAT con traccia dei passi.

A ogni passo: se l'assegnamento soddisfa tutte le clausole si termina;
altrimenti si sceglie a caso una clausola falsa e, con probabilità p, si
inverte un suo simbolo a caso (passo casuale), altrimenti il simbolo che
rende vere più clausole (passo greedy).

Uso:  python3 walksat.py SEME MAX_PASSI "A | B" "~A | C" ...
"""
import random
import sys


def simbolo(l):
    return l.lstrip("~")


def vero(l, m):
    return m[simbolo(l)] != l.startswith("~")


def soddisfatte(clausole, m):
    return sum(any(vero(l, m) for l in c) for c in clausole)


def walksat(clausole, p=0.5, max_passi=100, seme=0, traccia=True):
    rng = random.Random(seme)
    simboli = sorted({simbolo(l) for c in clausole for l in c})
    m = {s: rng.choice([True, False]) for s in simboli}
    for passo in range(1, max_passi + 1):
        false = [c for c in clausole if not any(vero(l, m) for l in c)]
        if traccia:
            stato = " ".join(f"{s}={'V' if m[s] else 'F'}" for s in simboli)
            print(f"passo {passo:2}: {stato}   clausole false: {len(false)}")
        if not false:
            return m
        c = rng.choice(false)
        if rng.random() < p:
            s = simbolo(rng.choice(sorted(c)))
            tipo = "casuale"
        else:
            def guadagno(s):
                m[s] = not m[s]
                k = soddisfatte(clausole, m)
                m[s] = not m[s]
                return k
            s = max(sorted(simbolo(l) for l in c), key=guadagno)
            tipo = "greedy"
        if traccia:
            print(f"          clausola falsa scelta ({' | '.join(sorted(c))}): inverto {s} [{tipo}]")
        m[s] = not m[s]
    return None


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    seme, max_passi = int(sys.argv[1]), int(sys.argv[2])
    clausole = [frozenset(l.strip() for l in t.split("|")) for t in sys.argv[3:]]
    m = walksat(clausole, max_passi=max_passi, seme=seme)
    if m:
        print("Modello trovato:", " ".join(f"{s}={'V' if v else 'F'}" for s, v in sorted(m.items())))
    else:
        print("Nessun modello trovato entro", max_passi, "passi (non significa che non esista!)")
