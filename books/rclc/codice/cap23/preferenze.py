"""Tipicità su un'interpretazione preferenziale finita.

Il file dell'interpretazione ha il formato di ../cap18/alc.py, più una riga
    rango: a=0 b=0 c=1
(rango più basso = elemento più normale; gli elementi non elencati hanno
rango 0). T(C) è l'insieme degli elementi di C di rango minimo.

Uso: python3 preferenze.py interpretazione.txt "T(C) sub D" "C sub D" ...
Le inclusioni hanno la forma [T(C) | C] sub D, con concetti di ALC.
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cap18"))
from alc import Interpretazione, concetto, scrivi, insieme  # noqa: E402


def leggi(percorso):
    righe, rango = [], {}
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            testo = riga.split("#", 1)[0].strip()
            if testo.startswith("rango:"):
                for coppia in testo[len("rango:"):].split():
                    x, r = coppia.split("=")
                    rango[x] = int(r)
            else:
                righe.append(riga)
    return Interpretazione(righe), rango


def tipici(I, rango, c):
    elementi = I.ext(c)
    if not elementi:
        return set()
    minimo = min(rango.get(x, 0) for x in elementi)
    return {x for x in elementi if rango.get(x, 0) == minimo}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    I, rango = leggi(argv[0])
    for testo in argv[1:]:
        m = re.fullmatch(r"\s*(T\((.+)\)|(.+?))\s+sub\s+(.+)", testo)
        d = concetto(m.group(4))
        if m.group(2):
            c = concetto(m.group(2))
            sinistra, nome = tipici(I, rango, c), f"T({scrivi(c)})"
        else:
            c = concetto(m.group(3))
            sinistra, nome = I.ext(c), scrivi(c)
        destra = I.ext(d)
        vale = sinistra <= destra
        print(f"{nome} ⊑ {scrivi(d)}: {'vale' if vale else 'NON vale'}"
              f"   ({nome} = {insieme(sinistra)}, {scrivi(d)} = {insieme(destra)})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
