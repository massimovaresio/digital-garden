% Esercizio A.10: un vincolo definito da due regole.
:- use_module(library(clpr)).
p(X, Y) :- {X >= 2, Y = X + 3}.
p(X, Y) :- {X < 0, Y = 2 * X}.
