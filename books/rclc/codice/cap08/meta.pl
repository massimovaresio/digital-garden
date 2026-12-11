% Metaprogrammazione: i goal sono termini e si possono costruire e chiamare.

% Applica un predicato a ogni elemento di una lista (come maplist/2).
per_ogni(_, []).
per_ogni(P, [X|Xs]) :- G =.. [P, X], call(G), per_ogni(P, Xs).

positivo(X) :- X > 0.

% Un interprete di Prolog scritto in Prolog ("vanilla" meta-interprete).
risolvi(true) :- !.
risolvi((A, B)) :- !, risolvi(A), risolvi(B).
risolvi(H) :- predicate_property(H, built_in), !, call(H).
risolvi(H) :- clause(H, Corpo), risolvi(Corpo).

% Variante che conta la profondità della dimostrazione.
risolvi(true, 0) :- !.
risolvi((A, B), D) :- !, risolvi(A, DA), risolvi(B, DB), D is max(DA, DB).
risolvi(H, 0) :- predicate_property(H, built_in), !, call(H).
risolvi(H, D) :- clause(H, Corpo), risolvi(Corpo, D0), D is D0 + 1.

:- dynamic genitore/2.
genitore(ugo, vera).
genitore(vera, zeno).
antenato(X, Y) :- genitore(X, Y).
antenato(X, Y) :- genitore(X, Z), antenato(Z, Y).

% Costruzione e scomposizione di termini.
% ?- T =.. [f, a, b].       T = f(a,b)
% ?- functor(f(a,b), N, A). N = f, A = 2
