"""Formule modali su un modello di Kripke finito.

Formato del modello (una voce per riga, # per i commenti):
    mondi: w0 w1 w2
    vero w0: p q           proposizioni vere in w0 (le altre sono false)
    R: w0,w1 w0,w2         relazione di accessibilità (unica)
    R a: w0,w1             relazione dell'agente a (più agenti)

Formule: p, ~f, f & g, f | g, f -> g, []f, <>f, [a]f, <a>f, ( f ).
[]f: f vale in tutti i mondi accessibili; <>f: in almeno uno.
Con un nome tra le parentesi si usa la relazione di quell'agente.

Uso: python3 kripke.py modello.txt "formula" ...    mondi in cui vale
     python3 kripke.py modello.txt --proprieta      proprietà delle relazioni
"""
import re
import sys

sys.dont_write_bytecode = True

TOKEN = re.compile(r"\s*(->|\[\w*\]|<\w*>|[~&|()]|\w+)")


def tokenizza(testo):
    out, pos, testo = [], 0, testo.strip()
    while pos < len(testo):
        m = TOKEN.match(testo, pos)
        if not m:
            raise SyntaxError(f"carattere inatteso: {testo[pos:]!r}")
        out.append(m.group(1))
        pos = m.end()
        while pos < len(testo) and testo[pos].isspace():
            pos += 1
    return out


class Parser:
    def __init__(self, testo):
        self.t, self.i = tokenizza(testo), 0

    def vedi(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def prendi(self):
        self.i += 1
        return self.t[self.i - 1]

    def formula(self):              # implicazione, associativa a destra
        f = self.disgiunzione()
        if self.vedi() == "->":
            self.prendi()
            return ("->", f, self.formula())
        return f

    def disgiunzione(self):
        f = self.congiunzione()
        while self.vedi() == "|":
            self.prendi()
            f = ("|", f, self.congiunzione())
        return f

    def congiunzione(self):
        f = self.unaria()
        while self.vedi() == "&":
            self.prendi()
            f = ("&", f, self.unaria())
        return f

    def unaria(self):
        tok = self.vedi()
        if tok == "~":
            self.prendi()
            return ("~", self.unaria())
        if tok and tok[0] in "[<" and tok[-1] in "]>":
            self.prendi()
            return ("box" if tok[0] == "[" else "dia", tok[1:-1], self.unaria())
        if tok == "(":
            self.prendi()
            f = self.formula()
            if self.prendi() != ")":
                raise SyntaxError("manca una parentesi")
            return f
        if tok is None or not re.fullmatch(r"\w+", tok):
            raise SyntaxError(f"formula attesa, trovato {tok}")
        return ("p", self.prendi())


def leggi_formula(testo):
    p = Parser(testo)
    f = p.formula()
    if p.vedi() is not None:
        raise SyntaxError(f"testo in più: {' '.join(p.t[p.i:])}")
    return f


class Modello:
    def __init__(self, righe):
        self.mondi, self.vero, self.R = [], {}, {}
        for riga in righe:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            testa, _, valori = riga.partition(":")
            parti, valori = testa.split(), valori.split()
            if parti[0] == "mondi":
                self.mondi = valori
            elif parti[0] == "vero":
                self.vero[parti[1]] = set(valori)
            elif parti[0] == "R":
                agente = parti[1] if len(parti) > 1 else ""
                self.R[agente] = {tuple(v.split(",")) for v in valori}
            else:
                raise SyntaxError(f"riga non riconosciuta: {riga}")

    def succ(self, agente, w):
        if agente not in self.R:
            raise KeyError(f"nessuna relazione per l'agente {agente!r}")
        return [v for (u, v) in sorted(self.R[agente]) if u == w]

    def vale(self, f, w):
        k = f[0]
        if k == "p":
            return f[1] in self.vero.get(w, set())
        if k == "~":
            return not self.vale(f[1], w)
        if k == "&":
            return self.vale(f[1], w) and self.vale(f[2], w)
        if k == "|":
            return self.vale(f[1], w) or self.vale(f[2], w)
        if k == "->":
            return (not self.vale(f[1], w)) or self.vale(f[2], w)
        succ = self.succ(f[1], w)
        if k == "box":
            return all(self.vale(f[2], v) for v in succ)
        return any(self.vale(f[2], v) for v in succ)


def proprieta(mondi, R):
    rifl = all((w, w) in R for w in mondi)
    seri = all(any((w, v) in R for v in mondi) for w in mondi)
    tran = all((u, z) in R for (u, v) in R for (v2, z) in R if v == v2)
    eucl = all((v, z) in R for (u, v) in R for (u2, z) in R if u == u2)
    simm = all((v, u) in R for (u, v) in R)
    return {"riflessiva (T)": rifl, "seriale (D)": seri, "transitiva (4)": tran,
            "euclidea (5)": eucl, "simmetrica (B)": simm}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    with open(argv[0], encoding="utf-8") as f:
        M = Modello(f)
    if argv[1] == "--proprieta":
        for agente, R in M.R.items():
            nome = f"R {agente}" if agente else "R"
            print(nome + ": " + ", ".join(f"{p} {'sì' if v else 'no'}"
                                          for p, v in proprieta(M.mondi, R).items()))
        return 0
    for testo in argv[1:]:
        f = leggi_formula(testo)
        mondi = [w for w in M.mondi if M.vale(f, w)]
        print(f"{testo}: vera in {{{', '.join(mondi)}}}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
