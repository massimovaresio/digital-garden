"""Conseguenza logica per enumerazione dei modelli (tabella di verità).

Formule in sintassi ASCII:  ~ (non), & (e), | (o), -> (implica), <-> (sse).
Uso:  python3 modelli.py "KB1" "KB2" ... "?alpha"
"""
import itertools
import re
import sys

TOKEN = re.compile(r"\s*(<->|->|[~&|()]|[A-Za-z_][A-Za-z0-9_]*)")


def tokenizza(testo):
    pos, out = 0, []
    testo = testo.strip()
    while pos < len(testo):
        m = TOKEN.match(testo, pos)
        if not m:
            raise SyntaxError(f"carattere inatteso: {testo[pos:]}")
        out.append(m.group(1))
        pos = m.end()
    return out


def analizza(testo):
    """Restituisce un albero: ('var', P) | ('~', f) | (op, f, g)."""
    tok = tokenizza(testo)
    i = 0

    def guarda():
        return tok[i] if i < len(tok) else None

    def prendi():
        nonlocal i
        i += 1
        return tok[i - 1]

    # precedenze: ~  >  &  >  |  >  ->  >  <->   (-> associa a destra)
    def sse():
        f = impl()
        while guarda() == "<->":
            prendi()
            f = ("<->", f, impl())
        return f

    def impl():
        f = disg()
        if guarda() == "->":
            prendi()
            return ("->", f, impl())
        return f

    def disg():
        f = cong()
        while guarda() == "|":
            prendi()
            f = ("|", f, cong())
        return f

    def cong():
        f = neg()
        while guarda() == "&":
            prendi()
            f = ("&", f, neg())
        return f

    def neg():
        t = prendi()
        if t == "~":
            return ("~", neg())
        if t == "(":
            f = sse()
            assert prendi() == ")", "manca )"
            return f
        return ("var", t)

    f = sse()
    if i != len(tok):
        raise SyntaxError("simboli in più alla fine")
    return f


def simboli(f):
    if f[0] == "var":
        return {f[1]}
    return set().union(*(simboli(g) for g in f[1:]))


def vero(f, m):
    op = f[0]
    if op == "var":
        return m[f[1]]
    if op == "~":
        return not vero(f[1], m)
    a, b = vero(f[1], m), vero(f[2], m)
    return {"&": a and b, "|": a or b, "->": (not a) or b, "<->": a == b}[op]


def conseguenza(kb, alfa, stampa=True):
    formule = [analizza(t) for t in kb]
    goal = analizza(alfa)
    sim = sorted(set().union(*(simboli(f) for f in formule + [goal])))
    esito = True
    if stampa:
        print(" ".join(sim), "| KB | alfa")
    for valori in itertools.product([False, True], repeat=len(sim)):
        m = dict(zip(sim, valori))
        kb_vera = all(vero(f, m) for f in formule)
        a = vero(goal, m)
        if stampa:
            riga = " ".join("V" if m[s] else "F" for s in sim)
            nota = "  <- controesempio" if kb_vera and not a else ""
            print(riga, "|", "V " if kb_vera else "F ", "|", "V" if a else "F", nota)
        if kb_vera and not a:
            esito = False
    return esito


if __name__ == "__main__":
    if not any(a.startswith("?") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(1)
    kb = [a for a in sys.argv[1:] if not a.startswith("?")]
    alfa = [a[1:] for a in sys.argv[1:] if a.startswith("?")][0]
    ok = conseguenza(kb, alfa)
    print("KB |= alfa" if ok else "KB non implica alfa")
