:- use_module(library(clpr)).
a(X, Y) :- {X + Y < 20}, b(X, Z), c(Z, Y).
b(X, _Z) :- {X > 15}.
c(Z, Y) :- {Z = Y}.
