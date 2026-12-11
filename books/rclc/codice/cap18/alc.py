"""Concetti ALC su interpretazioni finite.

Sintassi dei concetti (in ordine di precedenza crescente):
    C or D      C and D      not C      some r.C      all r.C
    top   bottom   NomeConcetto   ( C )
Esempio: "Persona and some haFiglio.(Medico or Avvocato)"

File di interpretazione (una riga per voce, # per i commenti):
    dominio: a b c
    concetto Medico: c
    ruolo haFiglio: a,c a,b
    individuo maria: a

File di KB:
    C sub D          inclusione C ⊑ D
    C eq D           equivalenza C ≡ D
    C(x)             asserzione di concetto (C anche complesso)
    r(x, y)          asserzione di ruolo

Uso:
    python3 alc.py interpretazione.txt "concetto" ...   estensioni dei concetti
    python3 alc.py interpretazione.txt --kb kb.txt      è un modello della KB?
"""
import re
import sys

sys.dont_write_bytecode = True

# ---------------------------------------------------------------- parser

TOKEN = re.compile(r"\s*(\(|\)|\.|,|[A-Za-z_][A-Za-z0-9_]*)")
PAROLE = {"and", "or", "not", "some", "all", "top", "bottom"}


def tokenizza(testo):
    pos, out = 0, []
    testo = testo.strip()
    while pos < len(testo):
        m = TOKEN.match(testo, pos)
        if not m:
            raise SyntaxError(f"carattere inatteso in {testo!r}: {testo[pos:]!r}")
        out.append(m.group(1))
        pos = m.end()
        while pos < len(testo) and testo[pos].isspace():
            pos += 1
    return out


class Parser:
    def __init__(self, testo):
        self.t = tokenizza(testo)
        self.i = 0

    def vedi(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def prendi(self, atteso=None):
        tok = self.vedi()
        if tok is None or (atteso and tok != atteso):
            raise SyntaxError(f"atteso {atteso or 'altro'}, trovato {tok}")
        self.i += 1
        return tok

    def concetto(self):
        c = self.congiunzione()
        while self.vedi() == "or":
            self.prendi()
            c = ("or", c, self.congiunzione())
        return c

    def congiunzione(self):
        c = self.unario()
        while self.vedi() == "and":
            self.prendi()
            c = ("and", c, self.unario())
        return c

    def unario(self):
        tok = self.vedi()
        if tok == "not":
            self.prendi()
            return ("not", self.unario())
        if tok in ("some", "all"):
            self.prendi()
            ruolo = self.prendi()
            self.prendi(".")
            return (tok, ruolo, self.unario())
        if tok == "(":
            self.prendi()
            c = self.concetto()
            self.prendi(")")
            return c
        if tok == "top":
            self.prendi()
            return ("top",)
        if tok == "bottom":
            self.prendi()
            return ("bottom",)
        if tok is None or tok in PAROLE or not re.match(r"[A-Za-z_]", tok):
            raise SyntaxError(f"concetto atteso, trovato {tok}")
        return ("atomo", self.prendi())


def concetto(testo):
    p = Parser(testo)
    c = p.concetto()
    if p.vedi() is not None:
        raise SyntaxError(f"testo in più: {' '.join(p.t[p.i:])}")
    return c


def scrivi(c, esterno=True):
    """Concetto in notazione DL (Unicode)."""
    k = c[0]
    if k == "atomo":
        return c[1]
    if k == "top":
        return "⊤"
    if k == "bottom":
        return "⊥"
    if k == "not":
        return "¬" + scrivi(c[1], False)
    if k in ("some", "all"):
        q = "∃" if k == "some" else "∀"
        return f"{q}{c[1]}.{scrivi(c[2], False)}"
    op = " ⊓ " if k == "and" else " ⊔ "
    s = scrivi(c[1], c[1][0] == k) + op + scrivi(c[2], c[2][0] == k)
    return s if esterno else f"({s})"


def leggi_kb(righe):
    """Restituisce una lista di assiomi: ('sub'|'eq', C, D), ('inst', C, a), ('rel', r, a, b)."""
    assiomi = []
    for riga in righe:
        riga = riga.split("#", 1)[0].strip()
        if not riga:
            continue
        m = re.fullmatch(r"(.+?)\s+(sub|eq)\s+(.+)", riga)
        if m:
            assiomi.append((m.group(2), concetto(m.group(1)), concetto(m.group(3))))
            continue
        m = re.fullmatch(r"([a-z][A-Za-z0-9_]*)\(\s*(\w+)\s*,\s*(\w+)\s*\)", riga)
        if m:
            assiomi.append(("rel", m.group(1), m.group(2), m.group(3)))
            continue
        m = re.fullmatch(r"(.+)\(\s*(\w+)\s*\)", riga)
        if m:
            assiomi.append(("inst", concetto(m.group(1)), m.group(2)))
            continue
        raise SyntaxError(f"assioma non riconosciuto: {riga}")
    return assiomi


def scrivi_assioma(a):
    if a[0] == "sub":
        return f"{scrivi(a[1])} ⊑ {scrivi(a[2])}"
    if a[0] == "eq":
        return f"{scrivi(a[1])} ≡ {scrivi(a[2])}"
    if a[0] == "inst":
        c = scrivi(a[1])
        return f"{c}({a[2]})" if a[1][0] == "atomo" else f"({c})({a[2]})"
    return f"{a[1]}({a[2]}, {a[3]})"

# ------------------------------------------------------- interpretazioni


class Interpretazione:
    def __init__(self, righe):
        self.dominio, self.concetti, self.ruoli, self.individui = [], {}, {}, {}
        for riga in righe:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            testa, _, valori = riga.partition(":")
            parti, valori = testa.split(), valori.split()
            if parti[0] == "dominio":
                self.dominio = valori
            elif parti[0] == "concetto":
                self.concetti[parti[1]] = set(valori)
            elif parti[0] == "ruolo":
                self.ruoli[parti[1]] = {tuple(v.split(",")) for v in valori}
            elif parti[0] == "individuo":
                self.individui[parti[1]] = valori[0]
            else:
                raise SyntaxError(f"riga non riconosciuta: {riga}")

    def ext(self, c):
        """Estensione C^I del concetto c."""
        k, D = c[0], set(self.dominio)
        if k == "atomo":
            return self.concetti.get(c[1], set())
        if k == "top":
            return D
        if k == "bottom":
            return set()
        if k == "not":
            return D - self.ext(c[1])
        if k == "and":
            return self.ext(c[1]) & self.ext(c[2])
        if k == "or":
            return self.ext(c[1]) | self.ext(c[2])
        r, e = self.ruoli.get(c[1], set()), self.ext(c[2])
        if k == "some":
            return {x for x in D if any((x, y) in r for y in e)}
        return {x for x in D if all(y in e for (x2, y) in r if x2 == x)}

    def individuo(self, nome):
        if nome not in self.individui:
            raise KeyError(f"l'individuo {nome} non è interpretato")
        return self.individui[nome]

    def verifica(self, a):
        """(soddisfatto, spiegazione) per l'assioma a."""
        if a[0] in ("sub", "eq"):
            e1, e2 = self.ext(a[1]), self.ext(a[2])
            fuori = sorted(e1 - e2)
            if a[0] == "eq":
                fuori += sorted(e2 - e1)
            if fuori:
                return False, "controesempio: " + ", ".join(fuori)
            return True, f"{insieme(e1)} ⊆ {insieme(e2)}" if a[0] == "sub" else f"entrambi {insieme(e1)}"
        if a[0] == "inst":
            x = self.individuo(a[2])
            return x in self.ext(a[1]), f"{a[2]} = {x}"
        x, y = self.individuo(a[2]), self.individuo(a[3])
        return (x, y) in self.ruoli.get(a[1], set()), f"({x}, {y})"


def insieme(s):
    return "{" + ", ".join(sorted(s)) + "}"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    with open(argv[0], encoding="utf-8") as f:
        I = Interpretazione(f)
    if argv[1] == "--kb":
        with open(argv[2], encoding="utf-8") as f:
            assiomi = leggi_kb(f)
        tutti = True
        for a in assiomi:
            ok, perche = I.verifica(a)
            tutti &= ok
            print(f"{'sì' if ok else 'NO'}  {scrivi_assioma(a):46s} {perche}")
        print("È un modello della KB." if tutti else "Non è un modello della KB.")
        return 0
    for testo in argv[1:]:
        c = concetto(testo)
        print(f"({scrivi(c)})^I = {insieme(I.ext(c))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
