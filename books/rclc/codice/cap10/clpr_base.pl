% Piccoli programmi CLP(R) per leggere alberi e risposte.
:- use_module(library(clpr)).

% Un vincolo definito dall'utente con una sola regola.
p(X, Y) :- {X + Y < 20}, q(X).
q(X) :- {X > 5}.

% Due regole: la scelta dà due rami.
r(X) :- {X >= 10}.
r(X) :- {X =< 2}.

% Un vincolo incompatibile con quello del chiamante.
s(X, Y) :- {X + Y =< 8}, t(X).
t(X) :- {X >= 12}.

% Il vincolo su Z non riguarda X: la risposta per p2(X, 10) è solo X < 10.
p2(X, Y) :- {X + Y < 20}, q2(X, Z), {Z >= 0}.
q2(X, Z) :- {Z = 2 * X + 1}.

% Y è locale: la risposta per proj(X) è la proiezione del vincolo su X.
proj(X) :- {X + Y =< 10, Y >= 3, X - Y =< 1}.
