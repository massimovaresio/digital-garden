"""Forma a clausole (CNF) e refutazione per risoluzione proposizionale.

Formule in sintassi ASCII:  ~ (non), & (e), | (o), -> (implica), <-> (sse).
Uso:  python3 risoluzione.py "KB1" "KB2" ... "?alfa"
Il programma aggiunge ~alfa alla KB, la porta in CNF e satura l'insieme di
clausole con la regola di risoluzione; se ottiene la clausola vuota stampa
la sola parte della derivazione che serve per arrivarci.
"""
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



# ---------- trasformazione in CNF -------------------------------------------

def elimina_impl(f):
    op = f[0]
    if op == "var":
        return f
    if op == "~":
        return ("~", elimina_impl(f[1]))
    a, b = elimina_impl(f[1]), elimina_impl(f[2])
    if op == "->":
        return ("|", ("~", a), b)
    if op == "<->":
        return ("&", ("|", ("~", a), b), ("|", ("~", b), a))
    return (op, a, b)


def nnf(f):
    """Porta le negazioni sui simboli (De Morgan e doppia negazione)."""
    op = f[0]
    if op == "var":
        return f
    if op == "~":
        g = f[1]
        if g[0] == "var":
            return f
        if g[0] == "~":
            return nnf(g[1])
        duale = "|" if g[0] == "&" else "&"
        return (duale, nnf(("~", g[1])), nnf(("~", g[2])))
    return (op, nnf(f[1]), nnf(f[2]))


def clausole(f):
    """Da una formula in NNF a un insieme di clausole (frozenset di letterali)."""
    op = f[0]
    if op == "var":
        return {frozenset([f[1]])}
    if op == "~":
        return {frozenset(["~" + f[1][1]])}
    if op == "&":
        return clausole(f[1]) | clausole(f[2])
    # distributività di | su &
    return {a | b for a in clausole(f[1]) for b in clausole(f[2])}


def tautologia(c):
    return any(("~" + l) in c for l in c if not l.startswith("~"))


def cnf(testo):
    return {c for c in clausole(nnf(elimina_impl(analizza(testo)))) if not tautologia(c)}


# ---------- risoluzione ------------------------------------------------------

def opposto(l):
    return l[1:] if l.startswith("~") else "~" + l


def risolventi(c1, c2):
    for l in sorted(c1):
        if opposto(l) in c2:
            r = (c1 - {l}) | (c2 - {opposto(l)})
            if not tautologia(r):
                yield r


def scrivi(c):
    return "{" + ", ".join(sorted(c, key=lambda l: (l.lstrip("~"), l))) + "}" if c else "[]  (clausola vuota)"


def chiave(c):
    """Ordine fisso delle clausole (più corte prima), così la prova è riproducibile."""
    return (len(c), scrivi(c))


def refuta(insieme):
    """Saturazione a livelli; restituisce i genitori di ogni clausola derivata."""
    genitori = {c: None for c in sorted(insieme, key=chiave)}
    nuove = set(insieme)
    while True:
        prodotte = set()
        vecchie = list(genitori)
        for c1 in sorted(nuove, key=chiave):
            for c2 in vecchie:
                for r in risolventi(c1, c2):
                    if r not in genitori and r not in prodotte:
                        genitori.setdefault(r, (c1, c2))
                        prodotte.add(r)
                        if not r:
                            return True, genitori
        if not prodotte:
            return False, genitori
        nuove = prodotte


def stampa_prova(vuota, genitori):
    passi, visti = [], set()

    def visita(c):
        if c in visti or genitori[c] is None:
            return
        visti.add(c)
        a, b = genitori[c]
        visita(a)
        visita(b)
        passi.append((c, a, b))

    visita(vuota)
    for i, (c, a, b) in enumerate(passi, 1):
        print(f"{i}. da {scrivi(a)} e {scrivi(b)}  ottengo  {scrivi(c)}")


if __name__ == "__main__":
    if not any(a.startswith("?") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(1)
    kb = [a for a in sys.argv[1:] if not a.startswith("?")]
    alfa = [a[1:] for a in sys.argv[1:] if a.startswith("?")][0]
    insieme = set()
    for t in kb + [f"~({alfa})"]:
        insieme |= cnf(t)
    print("Clausole di KB e della negazione di alfa:")
    for c in sorted(insieme, key=lambda c: (len(c), scrivi(c))):
        print("  ", scrivi(c))
    trovata, genitori = refuta(insieme)
    if trovata:
        print("Refutazione:")
        stampa_prova(frozenset(), genitori)
        print("Quindi KB |= alfa")
    else:
        derivate = len(genitori) - len(insieme)
        print(f"Saturazione senza clausola vuota ({derivate} risolventi nuovi): KB non implica alfa")
