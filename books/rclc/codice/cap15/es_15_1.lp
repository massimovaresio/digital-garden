corso(logica, 1). corso(analisi, 1). corso(reti, 2). corso(ia, 2).
aula(a1, 120). aula(a2, 60). aula(a3, 40).
iscritti(logica, 100). iscritti(analisi, 50). iscritti(reti, 40). iscritti(ia, 35).

1 { assegnata(C, A) : aula(A, P), iscritti(C, N), P >= N } 1 :- corso(C, _).
:- assegnata(C1, A), assegnata(C2, A), corso(C1, Y), corso(C2, Y), C1 < C2.
#show assegnata/2.
