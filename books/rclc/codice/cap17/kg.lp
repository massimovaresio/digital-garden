% Un piccolo knowledge graph come insieme di triple (soggetto, relazione,
% oggetto), con regole che imitano il ragionamento di RDFS/OWL.
% conoscenza fattuale
tripla(roma, capitale_di, italia).
tripla(parigi, capitale_di, francia).
tripla(torino, tipo, citta).
tripla(po, attraversa, torino).
% conoscenza intensionale (lo schema)
tripla(capitale, sottoclasse, citta).
tripla(citta, sottoclasse, luogo).
tripla(capitale_di, dominio, capitale).
tripla(capitale_di, codominio, stato).
tripla(attraversa, dominio, fiume).

% regole: transitività delle sottoclassi, ereditarietà dei tipi,
% tipi dedotti da dominio e codominio delle relazioni
tripla(C, sottoclasse, E) :- tripla(C, sottoclasse, D), tripla(D, sottoclasse, E).
tripla(X, tipo, D) :- tripla(X, tipo, C), tripla(C, sottoclasse, D).
tripla(X, tipo, C) :- tripla(R, dominio, C), tripla(X, R, _).
tripla(Y, tipo, C) :- tripla(R, codominio, C), tripla(_, R, Y).

% interrogazione: quali entità sono città?
citta(X) :- tripla(X, tipo, citta).
#show citta/1.
#show tipo(X, C) : tripla(X, tipo, C).
