"""Modelli stabili di un programma normale proposizionale, per definizione.

Per ogni insieme candidato X di atomi:
  1. si calcola il ridotto P^X: si cancellano le regole con un "not a"
     tale che a sta in X, e si tolgono i "not" rimasti dalle altre;
  2. si calcola Cn(P^X), il modello minimo del ridotto (punto fisso di T_P);
  3. X è stabile se Cn(P^X) = X.

Sintassi delle regole (una per argomento):
    "a :- b, not c"     "a"  (fatto)     ":- a, b"  (vincolo)
Uso:  python3 stabili.py [--traccia] "regola1" "regola2" ...
"""
import itertools
import sys


def leggi(testo):
    testo = testo.strip().rstrip(".")
    if ":-" in testo:
        testa, corpo = testo.split(":-")
        letterali = [l.strip() for l in corpo.split(",") if l.strip()]
    else:
        testa, letterali = testo, []
    testa = testa.strip() or None            # None: vincolo d'integrità
    pos = [l for l in letterali if not l.startswith("not ")]
    neg = [l[4:].strip() for l in letterali if l.startswith("not ")]
    return testa, pos, neg


def scrivi(r):
    testa, pos, neg = r
    corpo = ", ".join(pos + ["not " + n for n in neg])
    if not corpo:
        return f"{testa}."
    return f"{testa or ''} :- {corpo}.".lstrip()


def ridotto(regole, X):
    return [(t, p, []) for t, p, n in regole if not any(a in X for a in n)]


def cn(definite):
    """Modello minimo di un programma definito (senza vincoli)."""
    m = set()
    while True:
        nuovi = {t for t, p, _ in definite if t and all(a in m for a in p)} - m
        if not nuovi:
            return m
        m |= nuovi


def stabili(regole, traccia=False):
    atomi = sorted({t for t, _, _ in regole if t} |
                   {a for _, p, n in regole for a in p + n})
    risultati = []
    for k in range(len(atomi) + 1):
        for X in itertools.combinations(atomi, k):
            X = set(X)
            pr = ridotto(regole, X)
            c = cn(pr)
            # un vincolo :- corpo è violato se il corpo è vero in X
            violato = any(t is None and all(a in X for a in p) and not any(a in X for a in n)
                          for t, p, n in regole)
            ok = c == X and not violato
            if traccia:
                rid = " ".join(scrivi(r) for r in pr if r[0]) or "(vuoto)"
                nota = "STABILE" if ok else ("vincolo violato" if c == X else "no")
                print(f"X = {fmt(X):<16} P^X: {rid:<40} Cn = {fmt(c):<16} {nota}")
            if ok:
                risultati.append(X)
    return risultati


def fmt(s):
    return "{" + ", ".join(sorted(s)) + "}"


if __name__ == "__main__":
    args = sys.argv[1:]
    traccia = "--traccia" in args
    regole = [leggi(a) for a in args if a != "--traccia"]
    ris = stabili(regole, traccia)
    print(f"Modelli stabili ({len(ris)}):", "  ".join(fmt(x) for x in ris) or "nessuno")
