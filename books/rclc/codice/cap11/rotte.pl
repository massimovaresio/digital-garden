% Il percorso più breve tra due città in un grafo pesato (aciclico).
:- use_module(library(clpr)).

tratta(torino, asti, 60).      tratta(torino, cuneo, 95).
tratta(asti, alessandria, 37). tratta(cuneo, savona, 98).
tratta(asti, genova, 120).     tratta(alessandria, genova, 82).
tratta(savona, genova, 48).

% percorso(Da, A, Lista, Lunghezza)
percorso(A, A, [A], L) :- {L = 0}.
percorso(Da, A, [Da|P], L) :-
    tratta(Da, Via, D), {L = D + L1}, percorso(Via, A, P, L1).

% Il minimo tra tutte le risposte di un goal (come minimize/2 di alcuni
% sistemi CLP): si raccolgono le soluzioni e si sceglie quella con il
% valore più piccolo dell'espressione.
minimo(Goal, Expr) :-
    findall(V-Goal, (call(Goal), {V = Expr}), Coppie),
    keysort(Coppie, [Min-_|_]),
    member(Min-Goal, Coppie).
