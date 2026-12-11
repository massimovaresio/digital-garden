"""Tre costruttori oltre ALC, provati con il reasoner HermiT (owlready2).

1. ruolo transitivo: parteDi
2. ruolo inverso: cura come inverso di haCuratore
3. ruolo funzionale: haSede, con identificazione di due nomi
Uso: python3 espressive.py
"""
import sys

sys.dont_write_bytecode = True
import owlready2 as owl  # noqa: E402


def nuovo_mondo():
    mondo = owl.World()
    return mondo, mondo.get_ontology("http://esempio.org/espressive.owl")


def nome(i):
    return i.name


# 1. transitività
mondo, onto = nuovo_mondo()
with onto:
    class parteDi(owl.ObjectProperty, owl.TransitiveProperty):
        pass
    pistone, motore, auto = owl.Thing("pistone"), owl.Thing("motore"), owl.Thing("auto")
    pistone.parteDi = [motore]
    motore.parteDi = [auto]
owl.sync_reasoner(mondo, infer_property_values=True, debug=0)
print("1. parteDi transitivo; asserito: pistone->motore, motore->auto")
print("   il pistone è parte di:", sorted(nome(x) for x in pistone.parteDi))

# 2. ruolo inverso
mondo, onto = nuovo_mondo()
with onto:
    class haCuratore(owl.ObjectProperty):
        pass
    class cura(owl.ObjectProperty):
        inverse_property = haCuratore
    class Dipendente(owl.Thing):
        pass
    # chi cura qualcosa è un dipendente: ∃cura.⊤ ⊑ Dipendente
    class CuraQualcosa(owl.Thing):
        equivalent_to = [cura.some(owl.Thing)]
    CuraQualcosa.is_a.append(Dipendente)
    m1, ugo = owl.Thing("m1"), owl.Thing("ugo")
    m1.haCuratore = [ugo]
owl.sync_reasoner(mondo, infer_property_values=True, debug=0)
print("2. cura = inverso di haCuratore; asserito: haCuratore(m1, ugo)")
print("   ugo cura:", sorted(nome(x) for x in ugo.cura),
      "| ugo è Dipendente:", Dipendente in ugo.is_a or ugo in Dipendente.instances())

# 3. ruolo funzionale: due nomi per la stessa sede vengono identificati
def sedi(diversi):
    mondo, onto = nuovo_mondo()
    with onto:
        class haSede(owl.ObjectProperty, owl.FunctionalProperty):
            pass
        class Citta(owl.Thing):
            pass
        acme, torino, capoluogo = owl.Thing("acme"), Citta("torino"), owl.Thing("capoluogo")
        # due asserzioni haSede(acme, torino) e haSede(acme, capoluogo)
        for sede in (torino, capoluogo):
            onto._add_obj_triple_spo(acme.storid, haSede.storid, sede.storid)
        if diversi:
            owl.AllDifferent([torino, capoluogo])
    try:
        owl.sync_reasoner(mondo, debug=0)
    except owl.OwlReadyInconsistentOntologyError:
        return None
    return (sorted(nome(x) for x in torino.equivalent_to),
            Citta in capoluogo.is_a or capoluogo in Citta.instances())


print("3. haSede funzionale; asserito: haSede(acme, torino), haSede(acme, capoluogo)")
uguali, citta = sedi(diversi=False)
print("   Citta(torino) asserito; capoluogo risulta Citta:", citta)
esito = sedi(diversi=True)
print("   dichiarando torino e capoluogo diversi:",
      "KB INCONSISTENTE" if esito is None else esito)
