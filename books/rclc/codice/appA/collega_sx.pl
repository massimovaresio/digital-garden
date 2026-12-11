% Esercizio A.9: la stessa relazione con la ricorsione a sinistra.
collega(X, Y) :- collega(X, Z), arco(Z, Y).
collega(X, Y) :- arco(X, Y).
arco(a, b).
arco(b, c).
arco(a, d).
