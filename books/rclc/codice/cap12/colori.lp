% La stessa cartina in ASP: generate, define, test.
regione(a; b; c; d; e).
confina(a, b). confina(a, c). confina(b, c). confina(b, d).
confina(c, d). confina(c, e). confina(d, e).
colore(rosso; verde; blu).

% generate: esattamente un colore per regione
1 { colorata(R, C) : colore(C) } 1 :- regione(R).

% test: regioni confinanti hanno colori diversi
:- confina(X, Y), colorata(X, C), colorata(Y, C).

#show colorata/2.
