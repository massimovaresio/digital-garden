% Gli aggregati lavorano su INSIEMI di tuple.
spesa(pane, 3). spesa(latte, 3). spesa(uova, 4).

totale_sbagliato(S) :- S = #sum { P : spesa(_, P) }.     % {3, 4}: somma 7
totale(S)           :- S = #sum { P, X : spesa(X, P) }.  % tuple distinte: 10
quanti(N)           :- N = #count { X : spesa(X, _) }.
piu_cara(M)         :- M = #max { P : spesa(_, P) }.

#show totale_sbagliato/1. #show totale/1. #show quanti/1. #show piu_cara/1.
