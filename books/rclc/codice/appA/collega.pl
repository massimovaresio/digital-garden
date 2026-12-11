% Esercizio A.8: raggiungibilità su un grafo.
collega(X, Y) :- arco(X, Y).
collega(X, Y) :- arco(X, Z), collega(Z, Y).
arco(a, b).
arco(b, c).
arco(a, d).
