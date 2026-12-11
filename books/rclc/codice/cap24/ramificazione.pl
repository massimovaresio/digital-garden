% Ramificazione: due valvole in serie e il flusso d'acqua.
% Azioni: gira1, gira2 (aprono o chiudono la valvola), ripristina.
% flusso dipende dalle valvole (vincolo di stato, nessuna persistenza);
% allarme (scatta quando parte il flusso) persiste finché non si ripristina.
:- discontiguous holds/2.
holds(F, s0) :- memberchk(F, [aperta2]).

poss(gira1, _). poss(gira2, _). poss(ripristina, _).

holds(aperta1, result(A, S)) :-
    poss(A, S), ( A = gira1, \+ holds(aperta1, S) ; holds(aperta1, S), A \= gira1 ).
holds(aperta2, result(A, S)) :-
    poss(A, S), ( A = gira2, \+ holds(aperta2, S) ; holds(aperta2, S), A \= gira2 ).

% vincolo di stato: il flusso c'è quando entrambe le valvole sono aperte
holds(flusso, S) :- S \= s0, holds(aperta1, S), holds(aperta2, S).

% fluente causato che persiste: SSA scritto in termini delle cause
holds(allarme, result(A, S)) :-
    poss(A, S),
    (   A = gira1, \+ holds(aperta1, S), holds(aperta2, S)
    ;   A = gira2, \+ holds(aperta2, S), holds(aperta1, S)
    ;   holds(allarme, S), A \= ripristina
    ).

% situazione raggiunta con una sequenza di azioni
dopo([], S, S).
dopo([A | As], S0, S) :- dopo(As, result(A, S0), S).
vale(F, Azioni) :- dopo(Azioni, s0, S), once(holds(F, S)).

% i fluenti veri dopo una sequenza di azioni
stato(Azioni, L) :-
    findall(F, (member(F, [aperta1, aperta2, flusso, allarme]), vale(F, Azioni)), L).
