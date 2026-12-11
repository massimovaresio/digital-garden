"""KB pesate con tipicità: peso di ogni individuo rispetto a un concetto.

File (una voce per riga, # per i commenti):
    tipicita BiciCorsa: Leggera 5     T(BiciCorsa) ⊑ Leggera con peso 5
    individuo b1: BiciCorsa Leggera   concetti (atomici) a cui appartiene b1

Per un concetto C con inclusioni T(C) ⊑ D_h di peso w_h:
    W_C(x) = somma dei w_h con x in D_h,   se x è in C
    W_C(x) = -inf                          se x non è in C
e x <_C y (x è più tipico di y come C) se e solo se W_C(x) > W_C(y).
Gli elementi tipici di C sono quelli con il peso massimo.

Uso: python3 pesi.py kb.txt
"""
import sys

sys.dont_write_bytecode = True


def leggi(percorso):
    tip, ind = {}, {}
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            testa, _, resto = riga.partition(":")
            tipo, nome = testa.split()
            if tipo == "tipicita":
                d, w = resto.split()
                tip.setdefault(nome, []).append((d, float(w)))
            elif tipo == "individuo":
                ind[nome] = set(resto.split())
            else:
                raise SyntaxError(f"riga non riconosciuta: {riga}")
    return tip, ind


def peso(c, incl, concetti):
    if c not in concetti:
        return float("-inf")
    return sum(w for d, w in incl if d in concetti)


def fmt(w):
    return "-inf" if w == float("-inf") else f"{w:g}"


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 1
    tip, ind = leggi(argv[0])
    for c, incl in tip.items():
        print(f"Concetto {c}: " + ", ".join(f"T({c}) ⊑ {d} ({w:g})" for d, w in incl))
        pesi = {x: peso(c, incl, cs) for x, cs in ind.items()}
        for x in sorted(pesi, key=lambda x: -pesi[x]):
            termini = [w for d, w in incl if d in ind[x] and c in ind[x]]
            dettaglio = "".join((" - " if w < 0 else " + ") + f"{abs(w):g}" for w in termini)
            dettaglio = ("-" if termini and termini[0] < 0 else "") + dettaglio[3:]
            print(f"   W_{c}({x}) = {fmt(pesi[x])}" + (f"  = {dettaglio}" if dettaglio else ""))
        ordine = sorted((x for x in pesi if pesi[x] > float("-inf")), key=lambda x: -pesi[x])
        catena = ordine[0] if ordine else ""
        for prima, dopo in zip(ordine, ordine[1:]):
            catena += (" ≈ " if pesi[prima] == pesi[dopo] else f" <_{c} ") + dopo
        print(f"   ordine: {catena}")
        massimo = max(pesi[x] for x in ordine) if ordine else None
        print(f"   tipici: {', '.join(x for x in ordine if pesi[x] == massimo)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
