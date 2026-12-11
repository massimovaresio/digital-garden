% Situation calculus in Prolog: un bollitore.
% Fluenti: pieno, bollente, acceso.  Azioni: riempi, accendi, spegni, svuota.
% Una situazione è s0 oppure result(A, S).  holds(F, S): F vale in S.
:- discontiguous holds/2.

% situazione iniziale: vuoto, freddo, spento (mondo chiuso: vale solo ciò che è elencato)
iniziale([]).
holds(F, s0) :- iniziale(L), memberchk(F, L).

% precondizioni (assiomi di possibilità)
poss(riempi, S)  :- \+ holds(pieno, S).
poss(accendi, S) :- holds(pieno, S), \+ holds(acceso, S).
poss(spegni, S)  :- holds(acceso, S).
poss(svuota, S)  :- holds(pieno, S), \+ holds(acceso, S).

% successor state axioms: F vale dopo A se e solo se
% A la rende vera, oppure valeva prima e A non la rende falsa
holds(pieno, result(A, S)) :-
    poss(A, S), ( A = riempi ; holds(pieno, S), A \= svuota ).
holds(acceso, result(A, S)) :-
    poss(A, S), ( A = accendi ; holds(acceso, S), A \= spegni ).
holds(bollente, result(A, S)) :-
    poss(A, S), ( A = accendi ; holds(bollente, S), A \= svuota ).

% eseguire una sequenza di azioni: result_seq([a1,...,ak], s0, S)
result_seq([], S, S).
result_seq([A | As], S0, S) :- poss(A, S0), result_seq(As, result(A, S0), S).

% proiezione: dopo la sequenza vale il fluente?
proiezione(Azioni, F) :- result_seq(Azioni, s0, S), holds(F, S).

% pianificazione: la sequenza più corta (al più 6 azioni) che soddisfa i goal;
% un goal è un fluente F oppure non(F)
azione(riempi). azione(accendi). azione(spegni). azione(svuota).
piano(Goal, Piano) :-
    between(0, 6, N), length(Piano, N),
    maplist(azione, Piano),
    result_seq(Piano, s0, S),
    forall(member(G, Goal), soddisfatto(G, S)), !.

soddisfatto(non(F), S) :- !, \+ holds(F, S).
soddisfatto(F, S) :- holds(F, S).

% i fluenti veri dopo una sequenza eseguibile di azioni
stato(Azioni, L) :-
    result_seq(Azioni, s0, S),
    findall(F, (member(F, [pieno, acceso, bollente]), holds(F, S)), L).
