"""Estensioni di una teoria di default proposizionale, con l'albero dei processi.

Formato (una voce per riga, # per i commenti):
    W: uccello                    fatto (letterale; -p è la negazione di p)
    W: pinguino -> -vola          regola di W: se pinguino allora -vola
    W: a, b -> c                  regola con più premesse
    D: uccello : vola / vola      default α : β / γ
    D: adulto : lavora, -studente / lavora    giustificazione congiunta
    D: : -p / q                   prerequisito vuoto (vero)
Limiti: W contiene letterali e regole con letterali (si applicano solo in
avanti, senza contrapposizione); α e β sono congiunzioni di letterali,
γ un letterale.

Un processo è una sequenza di default, ognuno applicabile quando viene
usato: prerequisito in In, giustificazione consistente con In.
In = chiusura di W e dei conseguenti usati; Out = negazioni delle
giustificazioni usate. Il processo FALLISCE se una giustificazione già
usata diventa inconsistente con In; è CHIUSO se nessun altro default è
applicabile. In di un processo chiuso e non fallito è un'estensione.

Uso: python3 default.py teoria.txt
"""
import sys

sys.dont_write_bytecode = True


def neg(l):
    return l[1:] if l.startswith("-") else "-" + l


def lista(testo):
    return [t.strip() for t in testo.split(",") if t.strip()]


def leggi(percorso):
    fatti, regole, default = [], [], []
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.split("#", 1)[0].strip()
            if not riga:
                continue
            tipo, _, resto = riga.partition(":")
            tipo = tipo.strip()
            if tipo == "W":
                if "->" in resto:
                    corpo, testa = resto.split("->")
                    regole.append((lista(corpo), testa.strip()))
                else:
                    fatti.append(resto.strip())
            elif tipo == "D":
                pre, resto2 = resto.split(":", 1)
                giu, con = resto2.split("/")
                default.append((lista(pre), lista(giu), con.strip()))
            else:
                raise SyntaxError(f"riga non riconosciuta: {riga}")
    return fatti, regole, default


def chiusura(letterali, regole):
    s = set(letterali)
    cambiato = True
    while cambiato:
        cambiato = False
        for corpo, testa in regole:
            if testa not in s and all(b in s for b in corpo):
                s.add(testa)
                cambiato = True
    return s


def consistente(s):
    return not any(neg(l) in s for l in s)


def compatibile(giu, In, regole):
    """La giustificazione (congiunzione) è consistente con In?"""
    return consistente(chiusura(In | set(giu), regole))


def fmt_d(d):
    pre, giu, con = d
    return f"{' ∧ '.join(pre) or '⊤'} : {' ∧ '.join(giu)} / {con}"


def insieme(s):
    return "{" + ", ".join(sorted(s)) + "}"


def esplora(fatti, regole, default):
    estensioni = []
    righe = []

    def passo(usati, rientro):
        In = chiusura(set(fatti) | {default[i][2] for i in usati}, regole)
        out = {"¬(" + " ∧ ".join(default[i][1]) + ")" for i in usati}
        nome = "".join(f"δ{i + 1}" for i in usati) or "()"
        stato = f"{'  ' * rientro}{nome}: In = {insieme(In)}, Out = {insieme(out)}"
        if not consistente(In):
            if not usati:
                righe.append(stato + "  -> W inconsistente: l'unica estensione"
                             " è l'insieme di tutte le formule")
                estensioni.append(In)
            else:
                righe.append(stato + "  -> FALLITO (In inconsistente)")
            return
        falliti = [i for i in usati if not compatibile(default[i][1], In, regole)]
        if falliti:
            righe.append(stato + f"  -> FALLITO (giustificazione di δ{falliti[0] + 1})")
            return
        applicabili = [i for i, (pre, giu, con) in enumerate(default)
                       if i not in usati and all(p in In for p in pre)
                       and compatibile(giu, In, regole)]
        if not applicabili:
            righe.append(stato + "  -> CHIUSO: estensione")
            if In not in estensioni:
                estensioni.append(In)
            return
        righe.append(stato)
        for i in applicabili:
            passo(usati + [i], rientro + 1)

    passo([], 0)
    return estensioni, righe


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 1
    fatti, regole, default = leggi(argv[0])
    for i, d in enumerate(default, 1):
        print(f"δ{i} = {fmt_d(d)}")
    estensioni, righe = esplora(fatti, regole, default)
    print("\nAlbero dei processi:")
    print("\n".join(righe))
    print(f"\nEstensioni: {len(estensioni)}")
    for i, e in enumerate(estensioni, 1):
        print(f"  E{i} = Th({insieme(e)})")
    if estensioni:
        scettiche = set.intersection(*estensioni)
        credule = set.union(*estensioni)
        print("Conseguenze scettiche (letterali):", insieme(scettiche))
        print("Conseguenze credule (letterali):  ", insieme(credule))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
