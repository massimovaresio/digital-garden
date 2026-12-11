% Colorare la cartina del capitolo 11 con "genera e verifica" in Prolog.
confina(a, b). confina(a, c). confina(b, c). confina(b, d).
confina(c, d). confina(c, e). confina(d, e).

colore(rosso). colore(verde). colore(blu).

% genera: un colore per ogni regione; verifica: confinanti diverse.
colora([A, B, C, D, E]) :-
    colore(A), colore(B), colore(C), colore(D), colore(E),
    \+ conflitto([a-A, b-B, c-C, d-D, e-E]).

conflitto(Assegn) :-
    confina(X, Y), member(X-Col, Assegn), member(Y-Col, Assegn).
