% Esercizio A.14: turni di guardia.
persona(ada; bo; cy; dan).
notte(1..3).
% ogni notte esattamente due persone di guardia
2 { guardia(P, N) : persona(P) } 2 :- notte(N).
% nessuno fa due notti consecutive
:- guardia(P, N), guardia(P, N + 1).
#show guardia/2.
