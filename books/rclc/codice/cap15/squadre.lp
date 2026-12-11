% Dividere 8 giocatori in due squadre da 4 per un torneo di pallavolo.
giocatore(ada, alzatore, 6).  giocatore(bruno, attacco, 8). giocatore(carla, attacco, 7).
giocatore(dario, difesa, 5).  giocatore(elena, alzatore, 7). giocatore(fabio, difesa, 6).
giocatore(gina, attacco, 9).  giocatore(ivo, difesa, 4).
squadra(blu; rossa).
amici(ada, gina). amici(bruno, ivo). amici(carla, elena).

% GENERATE: ogni giocatore in una squadra, 4 per squadra
1 { in(G, S) : squadra(S) } 1 :- giocatore(G, _, _).
:- squadra(S), #count { G : in(G, S) } != 4.

% DEFINE
forza(S, F) :- squadra(S), F = #sum { V, G : in(G, S), giocatore(G, _, V) }.
insieme(X, Y) :- amici(X, Y), in(X, S), in(Y, S).

% TEST: in ogni squadra esattamente un alzatore e almeno un difensore
:- squadra(S), #count { G : in(G, S), giocatore(G, alzatore, _) } != 1.
:- squadra(S), not in_difesa(S).
in_difesa(S) :- in(G, S), giocatore(G, difesa, _).
% squadre equilibrate: forze che differiscono al più di 2
:- forza(blu, F1), forza(rossa, F2), |F1 - F2| > 2.
% simmetria: ada gioca nella squadra blu
in(ada, blu).

% OTTIMIZZAZIONE: più coppie di amici possibile nella stessa squadra
#maximize { 1, X, Y : insieme(X, Y) }.
#show in/2. #show forza/2.
