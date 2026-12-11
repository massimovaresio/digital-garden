"""LTL su tracce a lazo e verifica limitata di sistemi a stati finiti.

Formule: p, true, false, ~f, f & g, f | g, f -> g, X f, F f, G f, f U g, ( f ).
Precedenza crescente: ->, |, &, U, operatori unari.

Una traccia a lazo è una sequenza finita di stati s_0 ... s_{n-1} in cui
dopo s_{n-1} si torna a s_l e si ripete il ciclo all'infinito.

Uso:
  python3 ltl.py --traccia "p ; p,q ; q" --ciclo 1 "formula" ...
      stati separati da ';', proposizioni vere separate da ',';
      --ciclo l indica lo stato a cui si torna (default: l'ultimo)
  python3 ltl.py --sistema sistema.txt [--lunghezza N] "formula" ...
      cerca, tra le esecuzioni a lazo lunghe al più N stati (default 8),
      una che violi la formula (controesempio). È una verifica limitata:
      un controesempio trovato è certo; se non se ne trovano, la formula
      vale su tutte le esecuzioni a lazo fino a N stati, non per forza
      su tutte (per una garanzia completa N deve essere abbastanza grande
      rispetto al sistema e alla formula)

File del sistema:
  stati: s0 s1 s2
  iniziali: s0
  vero s0: p q
  T: s0,s1 s1,s2 s2,s0
"""
import re
import sys

sys.dont_write_bytecode = True

TOKEN = re.compile(r"\s*(->|[~&|()]|\w+)")
UNARI = {"X", "F", "G", "~"}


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

    def formula(self):
        f = self.disg()
        if self.vedi() == "->":
            self.prendi()
            return ("->", f, self.formula())
        return f

    def disg(self):
        f = self.cong()
        while self.vedi() == "|":
            self.prendi()
            f = ("|", f, self.cong())
        return f

    def cong(self):
        f = self.until()
        while self.vedi() == "&":
            self.prendi()
            f = ("&", f, self.until())
        return f

    def until(self):                 # U associativo a destra
        f = self.unaria()
        if self.vedi() == "U":
            self.prendi()
            return ("U", f, self.until())
        return f

    def unaria(self):
        tok = self.vedi()
        if tok in UNARI:
            self.prendi()
            return (tok, self.unaria())
        if tok == "(":
            self.prendi()
            f = self.formula()
            if self.prendi() != ")":
                raise SyntaxError("manca una parentesi")
            return f
        if tok is None or tok == "U" or not re.fullmatch(r"\w+", tok):
            raise SyntaxError(f"formula attesa, trovato {tok}")
        return ("p", self.prendi())


def leggi_formula(testo):
    p = Parser(testo)
    f = p.formula()
    if p.vedi() is not None:
        raise SyntaxError(f"testo in più: {' '.join(p.t[p.i:])}")
    return f


def vale(f, traccia, ciclo, i=0):
    """f vale nella posizione i della traccia a lazo?"""
    n = len(traccia)

    def succ(j):
        return j + 1 if j + 1 < n else ciclo

    k = f[0]
    if k == "p":
        return f[1] == "true" or (f[1] != "false" and f[1] in traccia[i])
    if k == "~":
        return not vale(f[1], traccia, ciclo, i)
    if k == "&":
        return vale(f[1], traccia, ciclo, i) and vale(f[2], traccia, ciclo, i)
    if k == "|":
        return vale(f[1], traccia, ciclo, i) or vale(f[2], traccia, ciclo, i)
    if k == "->":
        return (not vale(f[1], traccia, ciclo, i)) or vale(f[2], traccia, ciclo, i)
    if k == "X":
        return vale(f[1], traccia, ciclo, succ(i))
    # dalla posizione i, n passi bastano a visitare tutte le posizioni future
    futuro, j = [], i
    for _ in range(n):
        futuro.append(j)
        j = succ(j)
    if k == "F":
        return any(vale(f[1], traccia, ciclo, j) for j in futuro)
    if k == "G":
        return all(vale(f[1], traccia, ciclo, j) for j in futuro)
    # U: esiste j con f[2], e f[1] in tutte le posizioni prima di j
    for j in futuro:
        if vale(f[2], traccia, ciclo, j):
            return True
        if not vale(f[1], traccia, ciclo, j):
            return False
    return False


def mostra_traccia(traccia, ciclo, nomi=None):
    parti = []
    for i, s in enumerate(traccia):
        etichetta = (nomi[i] + " " if nomi else "") + "{" + ",".join(sorted(s)) + "}"
        parti.append(("(" if i == ciclo else "") + etichetta)
    return " ".join(parti) + ")^ω"


def leggi_sistema(percorso):
    stati, iniziali, vero, T = [], [], {}, set()
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            testa, _, valori = riga.partition(":")
            parti, valori = testa.split(), valori.split()
            if parti[0] == "stati":
                stati = valori
            elif parti[0] == "iniziali":
                iniziali = valori
            elif parti[0] == "vero":
                vero[parti[1]] = set(valori)
            elif parti[0] == "T":
                T = {tuple(v.split(",")) for v in valori}
    return stati, iniziali, vero, T


def lazi(iniziali, T, massimo):
    """Tutte le esecuzioni a lazo con al più `massimo` stati, dalle più corte:
    un cammino s_0 ... s_{n-1} (anche con stati ripetuti) e un ritorno da
    s_{n-1} a uno stato s_l del cammino."""
    def cammini(cammino, n):
        if len(cammino) == n:
            yield cammino
            return
        for (a, b) in sorted(T):
            if a == cammino[-1]:
                yield from cammini(cammino + [b], n)
    for n in range(1, massimo + 1):
        for s in iniziali:
            for c in cammini([s], n):
                for l in range(n):
                    if (c[-1], c[l]) in T:
                        yield c, l


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    if argv[0] == "--traccia":
        traccia = [set(x.strip() for x in s.split(",") if x.strip())
                   for s in argv[1].split(";")]
        resto = argv[2:]
        ciclo = len(traccia) - 1
        if resto[:1] == ["--ciclo"]:
            ciclo, resto = int(resto[1]), resto[2:]
        print("traccia:", mostra_traccia(traccia, ciclo))
        for testo in resto:
            ok = vale(leggi_formula(testo), traccia, ciclo)
            print(f"  {testo}: {'vera' if ok else 'falsa'}")
        return 0
    if argv[0] == "--sistema":
        stati, iniziali, vero, T = leggi_sistema(argv[1])
        resto, massimo = argv[2:], 8
        if resto[:1] == ["--lunghezza"]:
            massimo, resto = int(resto[1]), resto[2:]
        for testo in resto:
            f = leggi_formula(testo)
            contro = None
            for cammino, ciclo in lazi(iniziali, T, massimo):
                traccia = [vero.get(s, set()) for s in cammino]
                if not vale(f, traccia, ciclo):
                    contro = mostra_traccia(traccia, ciclo, cammino)
                    break
            if contro:
                print(f"{testo}: VIOLATA, controesempio {contro}")
            else:
                print(f"{testo}: nessun controesempio fino a {massimo} stati")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
