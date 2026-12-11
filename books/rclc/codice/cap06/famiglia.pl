% Un piccolo albero genealogico (nomi di fantasia).
genitore(X, Y) :- padre(X, Y).
genitore(X, Y) :- madre(X, Y).

padre(bruno, dario).
padre(bruno, elsa).
padre(dario, gaia).
madre(anna, dario).
madre(elsa, ivo).

nonno(X, Z) :- genitore(X, Y), genitore(Y, Z).

antenato(X, Y) :- genitore(X, Y).
antenato(X, Y) :- genitore(X, Z), antenato(Z, Y).
