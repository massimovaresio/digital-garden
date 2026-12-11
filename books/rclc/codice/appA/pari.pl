% Simulazione 1, domanda 3: numeri pari con i numerali di Peano.
pari(0).
pari(s(s(X))) :- pari(X).
