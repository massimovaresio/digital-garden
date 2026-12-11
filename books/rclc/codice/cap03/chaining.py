"""Forward e backward chaining su clausole definite proposizionali.

Il file della KB contiene una clausola per riga:
    a & b -> c      (regola: corpo -> testa)
    a               (fatto)
Le righe che iniziano con # sono commenti.
Uso:  python3 chaining.py kb.txt simbolo [fc | bc | tutto]
      (fc: forward chaining, il default; bc: backward chaining;
       tutto: tutti i simboli derivati)
"""
import sys
from collections import deque


def leggi(percorso):
    regole = []
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#")[0].strip()
            if not riga:
                continue
            if "->" in riga:
                corpo, testa = riga.split("->")
                premesse = [p.strip() for p in corpo.split("&")]
            else:
                premesse, testa = [], riga
            regole.append((premesse, testa.strip()))
    return regole


def scrivi(r):
    premesse, testa = r
    return f"{' & '.join(premesse)} -> {testa}" if premesse else testa


def forward(regole, q, fermati=True):
    """Versione con contatori e agenda. Con fermati=False deriva tutto."""
    conta = [len(p) for p, _ in regole]
    agenda = deque(t for p, t in regole if not p)
    inferito = set()
    passo = 0
    while agenda:
        s = agenda.popleft()
        if s in inferito:
            continue
        passo += 1
        print(f"{passo:2}. estraggo {s} dall'agenda")
        if s == q and fermati:
            return True, inferito | {s}
        inferito.add(s)
        for i, (premesse, testa) in enumerate(regole):
            if s in premesse:
                conta[i] -= 1
                if conta[i] == 0:
                    print(f"      la regola {scrivi(regole[i])} ha tutte le premesse: aggiungo {testa}")
                    agenda.append(testa)
    return q in inferito, inferito


def backward(regole, q, in_corso=(), livello=0):
    """Backward chaining con controllo dei cicli (non riapre un goal già aperto)."""
    rientro = "   " * livello
    if q in in_corso:
        print(f"{rientro}{q}: già in corso di dimostrazione, ciclo evitato")
        return False
    for premesse, testa in regole:
        if testa != q:
            continue
        print(f"{rientro}{q}: provo {scrivi((premesse, testa))}")
        if all(backward(regole, p, in_corso + (q,), livello + 1) for p in premesse):
            print(f"{rientro}{q}: dimostrato")
            return True
    print(f"{rientro}{q}: fallito")
    return False


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    regole = leggi(sys.argv[1])
    q = sys.argv[2]
    modo = sys.argv[3] if len(sys.argv) > 3 else "fc"
    if modo == "fc":
        ok, _ = forward(regole, q)
        print(f"Forward chaining: {q} {'è' if ok else 'non è'} conseguenza della KB")
    elif modo == "tutto":
        _, derivati = forward(regole, q, fermati=False)
        print("Simboli derivati:", ", ".join(sorted(derivati)))
    else:
        ok = backward(regole, q)
        print(f"Backward chaining: {q} {'è' if ok else 'non è'} conseguenza della KB")
