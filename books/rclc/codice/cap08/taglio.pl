% Il taglio (!) elimina le alternative ancora aperte.

% Massimo di due numeri: tre versioni.
max1(X, Y, X) :- X >= Y.
max1(X, Y, Y) :- X < Y.

max2(X, Y, X) :- X >= Y, !.     % taglio "verde": non cambia le risposte
max2(_, Y, Y).                  % ... ma solo se usato con il terzo argomento libero!

max3(X, Y, Z) :- ( X >= Y -> Z = X ; Z = Y ).   % if-then-else

% Il taglio impegna la scelta della clausola e dei goal alla sua sinistra.
colore(rosso).
colore(verde).
colore(blu).

primo_colore(C) :- colore(C), !.

% La negazione per fallimento definita con il taglio.
non(G) :- call(G), !, fail.
non(_).
