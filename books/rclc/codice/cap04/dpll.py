"""DPLL con traccia delle chiamate ricorsive.

Segue lo schema classico: (1) se tutte le clausole sono vere nel modello
parziale -> successo; se una è falsa -> fallimento; (2) simbolo puro;
(3) clausola unitaria; (4) altrimenti si ramifica sul primo simbolo
(in ordine alfabetico), provando prima vero e poi falso.

Clausole in sintassi ASCII, una per argomento:  "A | ~B | C"
Uso:  python3 dpll.py "A | B" "~A | C" ...
"""
import sys


def leggi_clausola(testo):
    return frozenset(l.strip() for l in testo.split("|"))


def simbolo(l):
    return l.lstrip("~")


def valore(l, modello):
    """True/False se il letterale ha valore nel modello parziale, None se no."""
    s = simbolo(l)
    if s not in modello:
        return None
    return modello[s] if not l.startswith("~") else not modello[s]


def valore_clausola(c, modello):
    vals = [valore(l, modello) for l in c]
    if True in vals:
        return True
    if all(v is False for v in vals):
        return False
    return None


def simbolo_puro(simboli, clausole, modello):
    aperte = [c for c in clausole if valore_clausola(c, modello) is not True]
    for s in simboli:
        pos = any(s in c for c in aperte)
        neg = any("~" + s in c for c in aperte)
        if pos != neg:
            return s, pos
    return None, None


def clausola_unitaria(clausole, modello):
    for c in sorted(clausole, key=scrivi):
        if valore_clausola(c, modello) is not None:
            continue
        libere = [l for l in c if valore(l, modello) is None]
        if len(libere) == 1:
            l = libere[0]
            return simbolo(l), not l.startswith("~"), c
    return None, None, None


def scrivi(c):
    return "(" + " | ".join(sorted(c, key=lambda l: (simbolo(l), l))) + ")"


def scrivi_modello(m):
    return "{" + ", ".join(f"{s}={'V' if v else 'F'}" for s, v in m.items()) + "}"


chiamate = 0


def dpll(clausole, simboli, modello, livello=0, motivo="chiamata iniziale"):
    global chiamate
    chiamate += 1
    r = "  " * livello
    print(f"{r}DPLL #{chiamate} [{motivo}] modello {scrivi_modello(modello)}")
    vals = [valore_clausola(c, modello) for c in clausole]
    if all(v is True for v in vals):
        print(f"{r}  tutte le clausole sono vere: SUCCESSO")
        return modello
    if any(v is False for v in vals):
        falsa = next(c for c, v in zip(clausole, vals) if v is False)
        print(f"{r}  la clausola {scrivi(falsa)} è falsa: FALLIMENTO")
        return None
    s, v = simbolo_puro(simboli, clausole, modello)
    if s:
        resto = [x for x in simboli if x != s]
        return dpll(clausole, resto, {**modello, s: v}, livello + 1,
                    f"{s} puro, {s}={'V' if v else 'F'}")
    s, v, c = clausola_unitaria(clausole, modello)
    if s:
        resto = [x for x in simboli if x != s]
        return dpll(clausole, resto, {**modello, s: v}, livello + 1,
                    f"unitaria {scrivi(c)}, {s}={'V' if v else 'F'}")
    s, resto = simboli[0], simboli[1:]
    return (dpll(clausole, resto, {**modello, s: True}, livello + 1, f"scelta {s}=V")
            or dpll(clausole, resto, {**modello, s: False}, livello + 1, f"scelta {s}=F"))


if __name__ == "__main__":
    clausole = [leggi_clausola(t) for t in sys.argv[1:]]
    simboli = sorted({simbolo(l) for c in clausole for l in c})
    m = dpll(clausole, simboli, {})
    print("Soddisfacibile:" if m else "Insoddisfacibile", scrivi_modello(m) if m else "")
