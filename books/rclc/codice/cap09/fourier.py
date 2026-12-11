"""Proiezione di vincoli lineari con l'eliminazione di Fourier.

Per eliminare una variabile Y da un insieme di disuguaglianze:
  - si scrive ogni vincolo che contiene Y come limite superiore (Y <= ...)
    o inferiore (... <= Y);
  - si combina ogni limite inferiore con ogni limite superiore
    (inferiore <= superiore), eliminando Y;
  - i vincoli senza Y restano come sono.
Il risultato vale per i valori delle altre variabili che si possono
estendere con un valore di Y.

Uso:  python3 fourier.py "Y" "Z" -- "X + Y <= 10" "Y - Z >= 2" "Z >= 1" ...
(prima del -- le variabili da eliminare, nell'ordine)
"""
import re
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from gauss import leggi, scrivi_espr, frac  # noqa: E402


def leggi_dis(testo):
    """Restituisce una lista di (coeff, costante, stretto) nella forma  somma <op> costante,
    con op uguale a <= (stretto=False) o < (stretto=True)."""
    m = re.match(r"(.*?)(<=|>=|<|>|=)(.*)", testo)
    sin, op, des = m.groups()
    coeff, cost = leggi(f"{sin}={des}")
    if op in ("<=", "<"):
        return [(coeff, cost, op == "<")]
    if op in (">=", ">"):
        return [({v: -k for v, k in coeff.items()}, -cost, op == ">")]
    return [(coeff, cost, False), ({v: -k for v, k in coeff.items()}, -cost, False)]


def scrivi(v):
    coeff, cost, stretto = v
    if not coeff:
        return f"0 {'<' if stretto else '<='} {frac(cost)}"
    if len(coeff) == 1:                      # un limite su una sola variabile
        (x, k), = coeff.items()
        val = frac(cost / k)
        if k > 0:
            return f"{x} {'<' if stretto else '<='} {val}"
        return f"{x} {'>' if stretto else '>='} {val}"
    return f"{scrivi_espr(coeff, 0)} {'<' if stretto else '<='} {frac(cost)}"


def elimina(vincoli, y):
    sup, inf, altri = [], [], []
    for v in vincoli:
        k = v[0].get(y, 0)
        (sup if k > 0 else inf if k < 0 else altri).append(v)
    print(f"Elimino {y}: {len(inf)} limiti inferiori, {len(sup)} superiori, {len(altri)} vincoli senza {y}")
    nuovi = list(altri)
    for ci, ki, si in inf:
        for cs, ks, ss in sup:
            a, b = -ci[y], cs[y]          # entrambi positivi
            # b*(vincolo inferiore) + a*(vincolo superiore): il coefficiente di y si annulla
            coeff = {}
            for c, f in ((ci, b), (cs, a)):
                for v, k in c.items():
                    coeff[v] = coeff.get(v, 0) + f * k
            coeff = {v: k for v, k in coeff.items() if k != 0}
            n = (coeff, b * ki + a * ks, si or ss)
            print(f"   da  {scrivi((ci, ki, si))}  e  {scrivi((cs, ks, ss))}  ottengo  {scrivi(n)}")
            nuovi.append(n)
    for c, k, s in nuovi:
        if not c and (k < 0 or (k == 0 and s)):
            print(f"   {scrivi((c, k, s))} è falso: l'insieme è INSODDISFACIBILE")
            return None
    return [v for v in nuovi if v[0]]


if __name__ == "__main__":
    if "--" not in sys.argv:
        print(__doc__)
        sys.exit(1)
    i = sys.argv.index("--")
    variabili, testi = sys.argv[1:i], sys.argv[i + 1:]
    vincoli = [v for t in testi for v in leggi_dis(t)]
    print("Vincoli iniziali:")
    for v in vincoli:
        print("  ", scrivi(v))
    for y in variabili:
        vincoli = elimina(vincoli, y)
        if vincoli is None:
            break
        print("Risultato:", ",  ".join(scrivi(v) for v in vincoli) or "nessun vincolo (sempre vero)")
