"""Reti di ereditarietà con eccezioni: estensioni credule e conclusioni scettiche.

Formato della rete (una riga per arco, # per i commenti):
    a -> b       arco positivo: a è (tipicamente) un b
    a -/-> b     arco negativo: a tipicamente non è un b

Un cammino parte dall'individuo x; è positivo se tutti gli archi sono
positivi, negativo se solo l'ultimo è negativo. Un cammino σ è
ereditabile nell'insieme di cammini Φ se è
  - costruibile: è un arco diretto da x, o il suo prefisso positivo è in Φ;
  - non in conflitto: Φ non contiene un cammino di segno opposto da x
    allo stesso nodo finale;
  - non prelazionato: non c'è un nodo v (v = x, oppure v su un cammino
    positivo di Φ da x al penultimo nodo u di σ) con un arco diretto di
    segno opposto verso il nodo finale.
Φ è un'estensione credula se coincide con l'insieme dei cammini
ereditabili in Φ. Le conclusioni scettiche sono quelle comuni a tutte le
estensioni.

Uso: python3 rete.py rete.txt individuo
"""
import sys

sys.dont_write_bytecode = True


def leggi(percorso):
    pos, neg = set(), set()
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            if "-/->" in riga:
                a, b = (s.strip() for s in riga.split("-/->"))
                neg.add((a, b))
            elif "->" in riga:
                a, b = (s.strip() for s in riga.split("->"))
                pos.add((a, b))
            else:
                raise SyntaxError(f"riga non riconosciuta: {riga}")
    return pos, neg


def cammini(x, pos, neg):
    """Tutti i cammini da x: coppie (nodi, segno). La rete deve essere aciclica."""
    out = []

    def visita(nodi):
        u = nodi[-1]
        for (a, b) in sorted(neg):
            if a == u:
                out.append((nodi + (b,), "-"))
        for (a, b) in sorted(pos):
            if a == u:
                if b in nodi:
                    raise ValueError("la rete contiene un ciclo")
                out.append((nodi + (b,), "+"))
                visita(nodi + (b,))

    visita((x,))
    return out


def ereditabile(s, phi, x, pos, neg):
    nodi, segno = s
    y, u = nodi[-1], nodi[-2]
    # costruibile
    if len(nodi) > 2 and (nodi[:-1], "+") not in phi:
        return False
    # non in conflitto
    opposto = "-" if segno == "+" else "+"
    if any(n[-1] == y and sg == opposto for (n, sg) in phi):
        return False
    # non prelazionato
    contrari = neg if segno == "+" else pos
    candidati = {x}
    for (n, sg) in phi:
        if sg == "+" and n[-1] == u:
            candidati.update(n[1:-1])
    return not any((v, y) in contrari for v in candidati)


def estensioni(x, pos, neg):
    tutti = cammini(x, pos, neg)
    figli = {}
    for s in tutti:
        padre = (s[0][:-1], "+") if len(s[0]) > 2 else None
        figli.setdefault(padre, []).append(s)

    # tutti gli insiemi di cammini chiusi per prefisso
    def insiemi(frontiera):
        if not frontiera:
            yield frozenset()
            return
        s, resto = frontiera[0], frontiera[1:]
        for r in insiemi(resto):
            yield r
        for r in insiemi(resto + figli.get(s, [])):
            yield r | {s}

    trovate = set()
    for phi in insiemi(figli.get(None, [])):
        if phi in trovate:
            continue
        if {s for s in tutti if ereditabile(s, phi, x, pos, neg)} == phi:
            trovate.add(phi)
    return sorted(trovate, key=lambda p: sorted(fmt(s) for s in p))


def fmt(s):
    nodi, segno = s
    testa = " -> ".join(nodi[:-1])
    return f"{testa} {'->' if segno == '+' else '-/->'} {nodi[-1]}"


def conclusioni(phi):
    return {("" if sg == "+" else "non ") + n[-1] for (n, sg) in phi}


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 1
    pos, neg = leggi(argv[0])
    x = argv[1]
    est = estensioni(x, pos, neg)
    print(f"Estensioni credule per {x}: {len(est)}")
    for i, phi in enumerate(est, 1):
        print(f"\nEstensione {i}:")
        for s in sorted(phi, key=lambda s: (len(s[0]), fmt(s))):
            print("   ", fmt(s))
        print("  conclusioni:", ", ".join(sorted(conclusioni(phi))))
    if est:
        comuni = set.intersection(*(conclusioni(p) for p in est))
        print("\nConclusioni scettiche:", ", ".join(sorted(comuni)) or "nessuna")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
