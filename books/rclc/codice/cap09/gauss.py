"""Risolutore di Gauss-Jordan per vincoli di uguaglianza lineari.

Ogni equazione si scrive come  a1*X + a2*Y + ... = c  (coefficienti
razionali). Si prende un'equazione alla volta, la si risolve rispetto a una
variabile (la prima con coefficiente non nullo) e si sostituisce la
variabile in tutte le altre: alla fine si ottiene la FORMA RISOLTA
  X1 = espressione nelle variabili libere
  ...
oppure si scopre un'equazione impossibile (0 = c con c != 0).

Uso:  python3 gauss.py "X + Y = 10" "X - Y = 2" ...
"""
import re
import sys
from fractions import Fraction


def leggi(testo):
    """'2*X - Y + 3 = Z' -> ({X: 2, Y: -1, Z: -1}, -3)  (forma  somma = costante)."""
    sinistra, destra = testo.split("=")
    coeff = {}
    cost = Fraction(0)
    for lato, segno in ((sinistra, 1), (destra, -1)):
        for m in re.finditer(r"([+-]?)\s*(\d+(?:/\d+)?)?\s*\*?\s*([A-Za-z_]\w*)?", lato.replace(" ", "")):
            s, num, var = m.groups()
            if not num and not var:
                continue
            k = Fraction(num) if num else Fraction(1)
            if s == "-":
                k = -k
            if var:
                coeff[var] = coeff.get(var, 0) + segno * k
            else:
                cost -= segno * k
    return {v: k for v, k in coeff.items() if k != 0}, cost


def frac(k):
    return str(k) if k.denominator == 1 else f"{k.numerator}/{k.denominator}"


def scrivi_espr(coeff, cost):
    parti = []
    for v, k in coeff.items():
        if k == 1:
            parti.append(f"+ {v}")
        elif k == -1:
            parti.append(f"- {v}")
        else:
            parti.append(f"{'+' if k > 0 else '-'} {frac(abs(k))}*{v}")
    if cost != 0 or not parti:
        parti.append(f"{'+' if cost >= 0 else '-'} {frac(abs(cost))}")
    testo = " ".join(parti)
    return testo[2:] if testo.startswith("+ ") else "-" + testo[2:]


def gauss_jordan(equazioni):
    risolte = {}          # variabile -> (coefficienti, costante) dell'espressione
    for testo in equazioni:
        coeff, cost = leggi(testo)
        # sostituisce le variabili già risolte
        for x, (ce, cc) in risolte.items():
            if x in coeff:
                k = coeff.pop(x)
                for v, kv in ce.items():
                    coeff[v] = coeff.get(v, 0) + k * kv
                cost -= k * cc
        coeff = {v: k for v, k in coeff.items() if k != 0}
        print(f"equazione {testo!r}, dopo le sostituzioni: "
              f"{scrivi_espr(coeff, 0) if coeff else '0'} = {frac(cost)}")
        if not coeff:
            if cost != 0:
                print("   0 = " + frac(cost) + " è impossibile: il vincolo è INSODDISFACIBILE")
                return None
            print("   equazione ridondante (0 = 0): la si scarta")
            continue
        x = next(iter(coeff))
        k = coeff.pop(x)
        espr = ({v: -kv / k for v, kv in coeff.items()}, cost / k)
        print(f"   la risolvo rispetto a {x}: {x} = {scrivi_espr(*espr)}")
        # sostituisce x nelle equazioni già risolte
        for y, (ce, cc) in list(risolte.items()):
            if x in ce:
                ky = ce.pop(x)
                for v, kv in espr[0].items():
                    ce[v] = ce.get(v, 0) + ky * kv
                ce = {v: kv for v, kv in ce.items() if kv != 0}
                risolte[y] = (ce, cc + ky * espr[1])
        risolte[x] = espr
        print("   forma risolta: " + ",  ".join(f"{y} = {scrivi_espr(*e)}" for y, e in risolte.items()))
    print("SODDISFACIBILE. Forma risolta finale:")
    for y, e in risolte.items():
        print(f"   {y} = {scrivi_espr(*e)}")
    return risolte


if __name__ == "__main__":
    gauss_jordan(sys.argv[1:])
