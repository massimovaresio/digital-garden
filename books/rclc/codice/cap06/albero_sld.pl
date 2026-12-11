% Stampa l'albero SLD completo di una query con la strategia del Prolog:
% si seleziona l'atomo più a sinistra e si provano le clausole nell'ordine
% in cui compaiono nel programma. Ogni ramo finisce con un successo
% (clausola vuota □, con la risposta calcolata), con un fallimento, oppure
% viene troncato quando supera la profondità massima.
%
% Uso:
%   swipl -q albero_sld.pl programma.pl -g 'albero("query")' -t halt
%   swipl -q albero_sld.pl programma.pl -g 'albero("query", 6)' -t halt
%
% Le etichette dei rami indicano la clausola usata: [genitore/2 #1] è la
% prima clausola di genitore/2 nel programma.

albero(Testo) :- albero(Testo, 12).

albero(Testo, Max) :-
    term_string(Query, Testo, [variable_names(Nomi)]),
    format("?- ~w.~n", [Testo]),
    goal_lista(Query, Goals),
    nb_setval(risposte, []),
    nodo(Goals, Nomi, "", 0, Max),
    nb_getval(risposte, R0), reverse(R0, R),
    (   R == []
    ->  writeln("Nessuna risposta: la query fallisce finitamente.")
    ;   length(R, N), format("Risposte calcolate (~d), nell'ordine:~n", [N]),
        forall(member(X, R), format("   ~w~n", [X]))
    ).

goal_lista((A, B), L) :- !, goal_lista(A, LA), goal_lista(B, LB), append(LA, LB, L).
goal_lista(true, []) :- !.
goal_lista(A, [A]).

nodo([], Nomi, R, _, _) :- !,
    risposta(Nomi, Testo),
    format("~w   SUCCESSO: ~w~n", [R, Testo]),
    nb_getval(risposte, L), nb_setval(risposte, [Testo|L]).
nodo(_, _, R, P, Max) :- P >= Max, !,
    format("~w   … ramo troncato (profondità ~d): potrebbe essere infinito~n", [R, Max]).
nodo([G|Resto], Nomi, R, P, Max) :-
    candidati(G, Cs),
    (   Cs == []
    ->  format("~w   FALLIMENTO~n", [R])
    ;   length(Cs, NC), P1 is P + 1,
        forall(nth1(K, Cs, C),
               ( applica(C, G, Etichetta, Corpo),
                 append(Corpo, Resto, Nuovo),
                 ( K == NC -> Ramo = "└─", Sotto = "   " ; Ramo = "├─", Sotto = "│  " ),
                 scrivi_goal(Nuovo, Nomi, TG),
                 format("~w~w~w  ~w~n", [R, Ramo, Etichetta, TG]),
                 string_concat(R, Sotto, R1),
                 nodo(Nuovo, Nomi, R1, P1, Max) ))
    ).

% candidati(+G, -Cs): le clausole (o le soluzioni di un predefinito)
% la cui testa unifica con G, nell'ordine in cui il Prolog le prova.
candidati(G, Cs) :-
    predicate_property(G, built_in), !,
    findall(sol(G), call(G), Cs).
candidati(G, Cs) :-
    functor(G, N, A), functor(T, N, A),
    findall(cl(I), ( catch(nth_clause(T, I, Ref), _, fail),
                     clause(H, _, Ref), \+ \+ G = H ), Cs).

applica(sol(S), G, Et, []) :-
    G = S, functor(G, N, A), format(atom(Et), "[~w/~w]", [N, A]).
applica(cl(I), G, Et, Corpo) :-
    functor(G, N, A), functor(T, N, A),
    nth_clause(T, I, Ref), clause(H, B, Ref),
    G = H, goal_lista(B, Corpo),
    format(atom(Et), "[~w/~w #~d]", [N, A, I]).

% Scrittura con i nomi delle variabili della query; le altre si chiamano _1, _2, ...
scrivi_goal([], _, "□") :- !.
scrivi_goal(L, Nomi, Testo) :-
    lista_goal(L, T),
    copy_term(Nomi-T, Nomi1-T1),
    nomina(Nomi1, T1),
    format(string(Testo), "~W", [T1, [quoted(true), numbervars(true), spacing(next_argument)]]).

lista_goal([A], A) :- !.
lista_goal([A|B], (A, C)) :- lista_goal(B, C).

nomina(Nomi, T) :-
    maplist([N=V]>>( var(V) -> V = '$VAR'(N) ; true ), Nomi),
    term_variables(T, Vs),
    foldl([V, I0, I]>>(I is I0 + 1, format(atom(A), "_~d", [I]), V = '$VAR'(A)), Vs, 0, _).

risposta(Nomi, Testo) :-
    copy_term(Nomi, Nomi1),
    nomina(Nomi1, Nomi1),
    findall(S, ( member(N=V, Nomi1), V \== '$VAR'(N),
                 format(string(S), "~w = ~W", [N, V, [quoted(true), numbervars(true)]]) ), Ss),
    (   Ss == [] -> Testo = "true" ; atomic_list_concat(Ss, ", ", Testo) ).
