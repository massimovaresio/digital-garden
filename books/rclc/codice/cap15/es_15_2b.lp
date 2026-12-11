% revisori.lp senza il docente fabio
docente(ana, ia). docente(bea, ia). docente(cesare, ia).
docente(dora, reti). docente(elio, reti). docente(gino, reti).
relazione(r1, ana, ia). relazione(r2, bea, ia).
relazione(r3, dora, reti). relazione(r4, ana, ia).

2 { revisore(R, D) : docente(D, Settore), D != Relatore } 2 :- relazione(R, Relatore, Settore).
carico(D, N) :- docente(D, _), N = #count { R : revisore(R, D) }.
:- carico(D, N), N > 2.

#show revisore/2.
