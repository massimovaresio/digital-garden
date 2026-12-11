"""Calcolo dei modelli stabili con approssimazioni L ⊆ X ⊆ U.

expand(L, U) ripete
    L <- L ∪ Cn(P^U)
    U <- U ∩ Cn(P^L)
finché L e U non cambiano; se L non è contenuto in U fallisce.
solve(L, U): dopo expand, se L = U ha trovato un modello stabile;
altrimenti sceglie un atomo a di U \\ L e prova prima con a in L,
poi con a fuori da U (come i due rami di DPLL).

Regole come in stabili.py:  "a :- b, not c"   "a"
Uso:  python3 expand.py "regola1" "regola2" ...
"""
import sys
import os

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cap13"))
from stabili import leggi, ridotto, cn, fmt  # noqa: E402


def expand(regole, L, U, rientro=""):
    print(f"{rientro}{'L0':<14}{'Cn(P^U0)':<16}{'L':<16}{'U0':<18}{'Cn(P^L)':<18}U")
    while True:
        L0, U0 = L, U
        cu = cn(ridotto(regole, U0))
        L = L0 | cu
        cl = cn(ridotto(regole, L))
        U = U0 & cl
        print(f"{rientro}{fmt(L0):<14}{fmt(cu):<16}{fmt(L):<16}{fmt(U0):<18}{fmt(cl):<18}{fmt(U)}")
        if not L <= U:
            print(f"{rientro}L non è contenuto in U: FALLIMENTO")
            return None
        if L == L0 and U == U0:
            return L, U


def solve(regole, L, U, atomi, livello=0):
    r = "   " * livello
    ris = expand(regole, L, U, r)
    if ris is None:
        return []
    L, U = ris
    if L == U:
        print(f"{r}L = U: {fmt(L)} è un MODELLO STABILE")
        return [L]
    a = min(U - L)
    print(f"{r}scelgo {a}: prima {a} in L, poi {a} fuori da U")
    return (solve(regole, L | {a}, U, atomi, livello + 1)
            + solve(regole, L, U - {a}, atomi, livello + 1))


if __name__ == "__main__":
    regole = [leggi(a) for a in sys.argv[1:]]
    atomi = {t for t, _, _ in regole if t} | {a for _, p, n in regole for a in p + n}
    modelli = solve(regole, set(), set(atomi), atomi)
    print("Modelli stabili:", "  ".join(fmt(m) for m in modelli) or "nessuno")
