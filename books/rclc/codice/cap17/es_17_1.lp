% Esercizio 17.1: da aggiungere a raggiungibilita.lp.
collegamento(roma, torino).
numero_fatti(N) :- N = #count { X, Y : raggiunge(X, Y) }.
#show numero_fatti/1.
