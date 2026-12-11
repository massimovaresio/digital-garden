% Simulazione 1, domanda 4.
:- use_module(library(clpr)).
q(X) :- {X >= 10}.
q(X) :- {X =< 0}.
r(X, Y) :- q(X), {Y = X - 4}.
