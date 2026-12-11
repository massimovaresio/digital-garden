% Tre versioni dello stesso predicato: l'ordine di clausole e atomi
% non cambia il significato logico ma cambia il comportamento.

arco(a, b).
arco(b, c).
arco(c, d).

% Versione 1: termina sempre (su un grafo aciclico).
cammino1(X, Y) :- arco(X, Y).
cammino1(X, Y) :- arco(X, Z), cammino1(Z, Y).

% Versione 2: clausole scambiate; stesse risposte, in ordine diverso.
cammino2(X, Y) :- arco(X, Z), cammino2(Z, Y).
cammino2(X, Y) :- arco(X, Y).

% Versione 3: ricorsione a sinistra; il ramo più a sinistra è infinito.
cammino3(X, Y) :- cammino3(Z, Y), arco(X, Z).
cammino3(X, Y) :- arco(X, Y).
