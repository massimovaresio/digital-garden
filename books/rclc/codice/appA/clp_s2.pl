% Simulazione 2, domanda 4.
:- use_module(library(clpr)).
s(X) :- {X = 2}.
s(X) :- {X >= 5}, t(X).
t(X) :- {X =< 6}.
