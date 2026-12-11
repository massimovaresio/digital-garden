"""Servizi di ragionamento su una KB ALC, con il reasoner HermiT (owlready2).

La KB si scrive nel formato di alc.py. Ogni domanda si riduce alla
consistenza di una KB, come si fa in teoria:
  - conseguenza C(a):      KB ∪ {¬C(a)} inconsistente
  - sussunzione C ⊑ D:     KB ∪ {(C ⊓ ¬D)(n)} inconsistente, n nuovo
  - concetto C consistente: KB ∪ {C(n)} consistente, n nuovo

Uso:
    python3 verifica_owl.py kb.txt                      la KB è consistente?
    python3 verifica_owl.py kb.txt --conseguenza "C(a)" ...  (una o più)
    python3 verifica_owl.py kb.txt --sussume "C" "D"    vale C ⊑ D?
    python3 verifica_owl.py kb.txt --concetto "C" ...   C è consistente?
Nomi di individui distinti NON sono assunti diversi (come in OWL).
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alc import leggi_kb, concetto, scrivi, scrivi_assioma  # noqa: E402

import owlready2 as owl  # noqa: E402


def consistente(assiomi):
    """True se l'insieme di assiomi ha un modello (secondo HermiT)."""
    mondo = owl.World()
    onto = mondo.get_ontology("http://esempio.org/kb.owl")
    with onto:
        classi, ruoli, individui = {}, {}, {}

        def classe(nome):
            if nome not in classi:
                classi[nome] = owl.types.new_class(nome, (owl.Thing,))
            return classi[nome]

        def ruolo(nome):
            if nome not in ruoli:
                ruoli[nome] = owl.types.new_class(nome, (owl.ObjectProperty,))
            return ruoli[nome]

        def ind(nome):
            if nome not in individui:
                individui[nome] = owl.Thing("i_" + nome)
            return individui[nome]

        def owl_c(c):
            k = c[0]
            if k == "atomo":
                return classe(c[1])
            if k == "top":
                return owl.Thing
            if k == "bottom":
                return owl.Nothing
            if k == "not":
                return owl.Not(owl_c(c[1]))
            if k == "and":
                return owl_c(c[1]) & owl_c(c[2])
            if k == "or":
                return owl_c(c[1]) | owl_c(c[2])
            if k == "some":
                return ruolo(c[1]).some(owl_c(c[2]))
            return ruolo(c[1]).only(owl_c(c[2]))

        for n, a in enumerate(assiomi):
            if a[0] in ("sub", "eq"):
                # C ⊑ D diventa X ≡ C, X ⊑ D con X nuovo: copre anche C complesso
                x = owl.types.new_class(f"Assioma{n}", (owl.Thing,))
                x.equivalent_to.append(owl_c(a[1]))
                if a[0] == "sub":
                    x.is_a.append(owl_c(a[2]))
                else:
                    x.equivalent_to.append(owl_c(a[2]))
            elif a[0] == "inst":
                ind(a[2]).is_a.append(owl_c(a[1]))
            else:
                getattr(ind(a[2]), ruolo(a[1]).name).append(ind(a[3]))
    try:
        owl.sync_reasoner(mondo, debug=0)
    except owl.OwlReadyInconsistentOntologyError:
        return False
    finally:
        mondo.close()
    return True


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    with open(argv[0], encoding="utf-8") as f:
        kb = leggi_kb(f)
    if len(argv) == 1:
        print("La KB è consistente." if consistente(kb) else "La KB è INCONSISTENTE.")
        return 0
    opzione = argv[1]
    if opzione == "--conseguenza":
        for testo in argv[2:]:
            m = re.fullmatch(r"(.+)\(\s*(\w+)\s*\)", testo.strip())
            c, a = concetto(m.group(1)), m.group(2)
            segue = not consistente(kb + [("inst", ("not", c), a)])
            risposta = "è" if segue else "NON è"
            print(f"{scrivi_assioma(('inst', c, a))} {risposta} conseguenza della KB.")
    elif opzione == "--sussume":
        c, d = concetto(argv[2]), concetto(argv[3])
        vale = not consistente(kb + [("inst", ("and", c, ("not", d)), "nuovo_")])
        print(f"{scrivi(c)} ⊑ {scrivi(d)}: {'vale' if vale else 'NON vale'} nella KB.")
    elif opzione == "--concetto":
        for testo in argv[2:]:
            c = concetto(testo)
            ok = consistente(kb + [("inst", c, "nuovo_")])
            print(f"{scrivi(c)} è {'consistente' if ok else 'INCONSISTENTE'} rispetto alla KB.")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
