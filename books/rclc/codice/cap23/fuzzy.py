"""Tipicità in una interpretazione fuzzy (finita).

File: una riga per concetto atomico con i gradi degli elementi,
    Pinguino: a=0.9 b=0.6 c=0.1
Concetti composti con "and" (minimo), "or" (massimo), "not" (1 - grado).
T(C)(x) = C(x) se nessun y ha grado in C maggiore di x, altrimenti 0.
Grado dell'inclusione C ⊑ D: minimo su x di (C(x) ⇒ D(x)), con
l'implicazione di Gödel: a ⇒ b = 1 se a <= b, altrimenti b.

Uso: python3 fuzzy.py gradi.txt "T(C) sub D" ...
"""
import re
import sys

sys.dont_write_bytecode = True


def leggi(percorso):
    gradi, dominio = {}, set()
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            nome, _, resto = riga.partition(":")
            gradi[nome.strip()] = {}
            for coppia in resto.split():
                x, g = coppia.split("=")
                gradi[nome.strip()][x] = float(g)
                dominio.add(x)
    return gradi, sorted(dominio)


def valuta(testo, gradi, dominio):
    testo = testo.strip()
    if " or " in testo:
        parti = [valuta(t, gradi, dominio) for t in testo.split(" or ")]
        return {x: max(p[x] for p in parti) for x in dominio}
    if " and " in testo:
        parti = [valuta(t, gradi, dominio) for t in testo.split(" and ")]
        return {x: min(p[x] for p in parti) for x in dominio}
    if testo.startswith("not "):
        p = valuta(testo[4:], gradi, dominio)
        return {x: round(1 - p[x], 10) for x in dominio}
    m = re.fullmatch(r"T\((.+)\)", testo)
    if m:
        c = valuta(m.group(1), gradi, dominio)
        massimo = max(c.values())
        return {x: (c[x] if c[x] == massimo else 0.0) for x in dominio}
    return {x: gradi[testo].get(x, 0.0) for x in dominio}


def godel(a, b):
    return 1.0 if a <= b else b


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    gradi, dominio = leggi(argv[0])
    for testo in argv[1:]:
        sinistra, destra = (t.strip() for t in testo.split(" sub "))
        c, d = valuta(sinistra, gradi, dominio), valuta(destra, gradi, dominio)
        print(f"{sinistra}: " + ", ".join(f"{x}={c[x]:g}" for x in dominio))
        print(f"{destra}: " + ", ".join(f"{x}={d[x]:g}" for x in dominio))
        g = min(godel(c[x], d[x]) for x in dominio)
        print(f"grado di {sinistra} ⊑ {destra}: {g:g}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
