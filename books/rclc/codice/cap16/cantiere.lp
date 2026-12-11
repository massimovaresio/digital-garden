% Constraint ASP con clingcon: lavori di ristrutturazione.
% La parte ASP sceglie la squadra di ogni lavoro e l'ordine dei lavori
% della stessa squadra; gli orari di inizio sono variabili intere
% gestite dal risolutore di vincoli (&sum, &dom, &minimize).

lavoro(demolizione, 2). lavoro(impianti, 3). lavoro(intonaco, 2).
lavoro(pavimento, 4).   lavoro(pittura, 1).
precede(demolizione, impianti). precede(impianti, intonaco).
precede(intonaco, pittura).     precede(demolizione, pavimento).
squadra(1; 2).

% ASP: ogni lavoro a una squadra; due lavori della stessa squadra in un ordine
1 { fa(L, S) : squadra(S) } 1 :- lavoro(L, _).
1 { prima(A, B); prima(B, A) } 1 :- fa(A, S), fa(B, S), A < B.

% vincoli interi sugli orari (giorni dall'inizio del cantiere)
&dom { 0..30 } = inizio(L) :- lavoro(L, _).
&dom { 0..30 } = fine.
&sum { inizio(A) - inizio(B) } <= -D :- precede(A, B), lavoro(A, D).
&sum { inizio(A) - inizio(B) } <= -D :- prima(A, B), lavoro(A, D).
&sum { inizio(L) - fine } <= -D :- lavoro(L, D).

&minimize { fine }.
#show fa/2.
