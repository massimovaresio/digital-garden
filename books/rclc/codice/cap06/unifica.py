"""Algoritmo di unificazione di Martelli e Montanari, passo per passo.

Si parte da un insieme di equazioni tra termini e si applicano le regole:
  (1) f(s1..sn) = f(t1..tn)   ->  s1 = t1, ..., sn = tn      (decomposizione)
  (2) f(...) = g(...), f != g  ->  fallimento                (conflitto)
  (3) X = X                    ->  si cancella                (eliminazione)
  (4) t = X, t non variabile   ->  X = t                      (scambio)
  (5) X = t, X compare in t    ->  fallimento                 (occur check)
  (6) X = t, X non in t, X compare altrove -> si sostituisce X con t
      in tutte le altre equazioni                             (sostituzione)
Si termina quando nessuna regola è applicabile: le equazioni X = t
rimaste formano l'unificatore più generale (mgu).

Sintassi dei termini: variabili con iniziale maiuscola o _, costanti e
funtori con iniziale minuscola o numeri, es.  f(X, g(a, Y)).
Uso:  python3 unifica.py "termine1" "termine2"
"""
import re
import sys


# ---------- termini: ('var', nome) oppure (funtore, [argomenti]) ----------

def analizza(testo):
    tok = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\d+|[(),\[\]|]", testo)
    i = 0

    def termine():
        nonlocal i
        t = tok[i]
        i += 1
        if t == "[":
            return lista()
        if t[0].isupper() or t[0] == "_":
            return ("var", t)
        if i < len(tok) and tok[i] == "(":
            i += 1
            args = [termine()]
            while tok[i] == ",":
                i += 1
                args.append(termine())
            assert tok[i] == ")"
            i += 1
            return (t, args)
        return (t, [])

    def lista():
        nonlocal i
        if tok[i] == "]":
            i += 1
            return ("[]", [])
        elementi = [termine()]
        while tok[i] == ",":
            i += 1
            elementi.append(termine())
        coda = ("[]", [])
        if tok[i] == "|":
            i += 1
            coda = termine()
        assert tok[i] == "]"
        i += 1
        for e in reversed(elementi):
            coda = (".", [e, coda])
        return coda

    t = termine()
    assert i == len(tok), "simboli in più"
    return t


def scrivi(t):
    if t[0] == "var":
        return t[1]
    f, args = t
    if f == "." and len(args) == 2:
        elementi = []
        while t[0] == "." and len(t[1]) == 2:
            elementi.append(scrivi(t[1][0]))
            t = t[1][1]
        coda = "" if t == ("[]", []) else "|" + scrivi(t)
        return "[" + ", ".join(elementi) + coda + "]"
    if not args:
        return f
    return f + "(" + ", ".join(scrivi(a) for a in args) + ")"


def è_var(t):
    return t[0] == "var"


def compare(x, t):
    if è_var(t):
        return t[1] == x
    return any(compare(x, a) for a in t[1])


def sostituisci(t, x, s):
    if è_var(t):
        return s if t[1] == x else t
    return (t[0], [sostituisci(a, x, s) for a in t[1]])


def scrivi_eq(eqs):
    return "{ " + ",  ".join(f"{scrivi(a)} = {scrivi(b)}" for a, b in eqs) + " }"


def unifica(s, t):
    eqs = [(s, t)]
    print(f"     {scrivi_eq(eqs)}")
    while True:
        for k, (a, b) in enumerate(eqs):
            resto = eqs[:k] + eqs[k + 1:]
            if not è_var(a) and not è_var(b):
                if a[0] != b[0] or len(a[1]) != len(b[1]):
                    print(f"(2) conflitto tra {scrivi(a)} e {scrivi(b)}: NON unificabili")
                    return None
                eqs = resto[:k] + list(zip(a[1], b[1])) + resto[k:]
                regola = f"(1) decompongo {scrivi(a)} = {scrivi(b)}"
                break
            if è_var(a) and è_var(b) and a[1] == b[1]:
                eqs = resto
                regola = f"(3) elimino {scrivi(a)} = {scrivi(b)}"
                break
            if not è_var(a) and è_var(b):
                eqs = resto[:k] + [(b, a)] + resto[k:]
                regola = f"(4) scambio in {scrivi(b)} = {scrivi(a)}"
                break
            if è_var(a):
                x = a[1]
                if compare(x, b):
                    print(f"(5) occur check: {x} compare in {scrivi(b)}: NON unificabili")
                    return None
                if any(compare(x, c) or compare(x, d) for c, d in resto):
                    eqs = [(sostituisci(c, x, b), sostituisci(d, x, b)) for c, d in resto]
                    eqs.insert(k, (a, b))
                    regola = f"(6) sostituisco {x} con {scrivi(b)} nelle altre equazioni"
                    break
        else:
            mgu = "{" + ", ".join(f"{a[1]}/{scrivi(b)}" for a, b in eqs) + "}"
            print(f"Nessuna regola applicabile. mgu = {mgu}")
            return eqs
        print(f"{regola}\n     {scrivi_eq(eqs)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    unifica(analizza(sys.argv[1]), analizza(sys.argv[2]))
