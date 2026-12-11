% Numeri naturali come termini: 0, s(0), s(s(0)), ...

nat(0).
nat(s(X)) :- nat(X).

% somma(X, Y, Z): Z = X + Y.
somma(0, Y, Y).
somma(s(X), Y, s(Z)) :- somma(X, Y, Z).

% prodotto(X, Y, Z): Z = X * Y.
prodotto(0, _, 0).
prodotto(s(X), Y, Z) :- prodotto(X, Y, W), somma(W, Y, Z).

% minore_uguale(X, Y): X =< Y.
minore_uguale(0, _).
minore_uguale(s(X), s(Y)) :- minore_uguale(X, Y).
