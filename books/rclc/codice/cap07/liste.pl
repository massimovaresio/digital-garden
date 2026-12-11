% Predicati sulle liste scritti da zero (i nomi hanno il prefisso "mia_"
% per non confonderli con quelli predefiniti di SWI-Prolog).

% mio_member(X, L): X è un elemento di L.
mio_member(X, [X|_]).
mio_member(X, [_|T]) :- mio_member(X, T).

% mia_append(L1, L2, L3): L3 è L1 seguita da L2.
mia_append([], L, L).
mia_append([H|T], L, [H|R]) :- mia_append(T, L, R).

% mia_lunghezza(L, N): N è il numero di elementi di L (aritmetica predefinita).
mia_lunghezza([], 0).
mia_lunghezza([_|T], N) :- mia_lunghezza(T, N0), N is N0 + 1.

% Inversione ingenua (quadratica) e con accumulatore (lineare).
inversa([], []).
inversa([H|T], R) :- inversa(T, RT), mia_append(RT, [H], R).

inversa_acc(L, R) :- inversa_acc(L, [], R).
inversa_acc([], Acc, Acc).
inversa_acc([H|T], Acc, R) :- inversa_acc(T, [H|Acc], R).

% ultimo(X, L): X è l'ultimo elemento di L, definito con append.
ultimo(X, L) :- mia_append(_, [X], L).

% somma(L, S): somma degli elementi di una lista di numeri.
somma([], 0).
somma([H|T], S) :- somma(T, S0), S is S0 + H.

% mio_select(X, L, R): R è L senza una occorrenza di X.
mio_select(X, [X|T], T).
mio_select(X, [H|T], [H|R]) :- mio_select(X, T, R).

% permutazione(L, P)
permutazione([], []).
permutazione(L, [X|P]) :- mio_select(X, L, R), permutazione(R, P).
