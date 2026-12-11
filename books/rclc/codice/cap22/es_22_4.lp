% Esercizio 22.4: la teoria dell'esercizio 22.1 per più persone.
sportivo(ada; bo).
fumatore(bo; cy).
sano(X)     :- sportivo(X), not -sano(X).
-sano(X)    :- fumatore(X), not sano(X).
longevo(X)  :- sano(X), not -longevo(X).
#defined -longevo/1.
#show sano/1. #show -sano/1. #show longevo/1.
