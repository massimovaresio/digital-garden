"""SATPlan: un problema di planning tradotto in SAT, orizzonte dopo orizzonte.

Formato del dominio (una voce per riga, # per i commenti):
    init: robot_a pacco_b                  fluenti veri all'inizio (gli altri falsi)
    goal: pacco_a -in_mano                 letterali da rendere veri
    azione va_ab: pre robot_a ; add robot_b ; del robot_a
Nelle precondizioni si può usare -f (f deve essere falso).

Per un orizzonte T le variabili sono f_t (t = 0..T) e a_t (t = 0..T-1):
  stato iniziale    f_0 oppure ~f_0 per ogni fluente
  goal              i letterali del goal al tempo T
  precondizioni     a_t -> p_t per ogni precondizione p di a
  stato successore  f_{t+1} <-> (OR delle azioni che aggiungono f)_t
                                 oppure (f_t AND nessuna azione che lo toglie)
  esclusione        ~a_t | ~b_t per ogni coppia di azioni (una per passo)

Uso: python3 satplan.py dominio.txt [Tmax]          cerca il piano più corto
     python3 satplan.py dominio.txt --clausole T    stampa le clausole per T
"""
import itertools
import sys

sys.dont_write_bytecode = True
sys.setrecursionlimit(10000)


def leggi(percorso):
    init, goal, azioni = set(), [], {}
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            testa, _, resto = riga.partition(":")
            if testa == "init":
                init = set(resto.split())
            elif testa == "goal":
                goal = resto.split()
            elif testa.startswith("azione"):
                nome = testa.split()[1]
                parti = {"pre": [], "add": [], "del": []}
                for pezzo in resto.split(";"):
                    chiave, *valori = pezzo.split()
                    parti[chiave] = valori
                azioni[nome] = parti
    fluenti = set(init) | {g.lstrip("-") for g in goal}
    for a in azioni.values():
        for k in ("pre", "add", "del"):
            fluenti |= {x.lstrip("-") for x in a[k]}
    return sorted(fluenti), init, goal, azioni


def lett(x, t):
    """Letterale x (eventualmente -f) al tempo t."""
    return f"~{x[1:]}_{t}" if x.startswith("-") else f"{x}_{t}"


def clausole(fluenti, init, goal, azioni, T):
    C = []
    for f in fluenti:
        C.append([f"{f}_0" if f in init else f"~{f}_0"])
    for g in goal:
        C.append([lett(g, T)])
    for t in range(T):
        for a, d in azioni.items():
            for p in d["pre"]:
                C.append([f"~{a}_{t}", lett(p, t)])
        for f in fluenti:
            add = [a for a, d in azioni.items() if f in d["add"]]
            dele = [a for a, d in azioni.items() if f in d["del"]]
            # f_{t+1} -> OR(add) | f_t ; f_{t+1} -> OR(add) | ~del per ogni del
            C.append([f"~{f}_{t+1}"] + [f"{a}_{t}" for a in add] + [f"{f}_{t}"])
            for b in dele:
                C.append([f"~{f}_{t+1}"] + [f"{a}_{t}" for a in add] + [f"~{b}_{t}"])
            # add -> f_{t+1} ; f_t AND nessun del -> f_{t+1}
            for a in add:
                C.append([f"~{a}_{t}", f"{f}_{t+1}"])
            C.append([f"~{f}_{t}"] + [f"{b}_{t}" for b in dele] + [f"{f}_{t+1}"])
        for a, b in itertools.combinations(sorted(azioni), 2):
            C.append([f"~{a}_{t}", f"~{b}_{t}"])
    return C


def dpll(C, modello):
    C2 = []
    for c in C:
        if any(modello.get(l.lstrip("~")) == (not l.startswith("~")) for l in c):
            continue
        resto = [l for l in c if l.lstrip("~") not in modello]
        if not resto:
            return None
        C2.append(resto)
    if not C2:
        return modello
    for c in C2:
        if len(c) == 1:
            l = c[0]
            return dpll(C2, {**modello, l.lstrip("~"): not l.startswith("~")})
    v = C2[0][0].lstrip("~")
    for val in (True, False):
        m = dpll(C2, {**modello, v: val})
        if m is not None:
            return m
    return None


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    fluenti, init, goal, azioni = leggi(argv[0])
    if len(argv) == 3 and argv[1] == "--clausole":
        for c in clausole(fluenti, init, goal, azioni, int(argv[2])):
            print(" | ".join(c))
        return 0
    tmax = int(argv[1]) if len(argv) > 1 else 10
    for T in range(tmax + 1):
        C = clausole(fluenti, init, goal, azioni, T)
        nvar = len({l.lstrip("~") for c in C for l in c})
        m = dpll(C, {})
        print(f"T = {T}: {nvar} variabili, {len(C)} clausole -> "
              + ("soddisfacibile" if m else "insoddisfacibile"))
        if m:
            piano = [a for t in range(T) for a in sorted(azioni) if m.get(f"{a}_{t}")]
            print("Piano:", ", ".join(piano) if piano else "(vuoto)")
            return 0
    print(f"Nessun piano entro {tmax} passi.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
