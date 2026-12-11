% Un prestito restituito a rate mensili costanti.
% prestito(C, T, R, N, D): con capitale iniziale C, tasso mensile T,
% rata R e N mesi, il debito residuo finale è D.
:- use_module(library(clpr)).

prestito(C, _, _, N, C) :- {N = 0}.
prestito(C, T, R, N, D) :-
    {N >= 1, N1 = N - 1, C1 = C + C * T - R},
    prestito(C1, T, R, N1, D).
