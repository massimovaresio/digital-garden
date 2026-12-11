% Stampa l'albero di derivazione di un goal CLP(R) con stati <G | C>.
%
% Regole di passo (selezione del letterale più a sinistra):
%  - vincolo primitivo c ({...} oppure t1 = t2): un solo figlio,
%    <resto | C /\ c> se il solver trova C /\ c soddisfacibile,
%    altrimenti lo stato di fallimento <□ | false>;
%  - vincolo definito dall'utente p(t1,...,tn): un figlio per ogni regola
%    p(s1,...,sn) :- B del programma (nell'ordine), ridenominata, con goal
%    t1 = s1, ..., tn = sn, B, resto.
% Il risolutore è quello di library(clpr). Il vincolo C mostrato in ogni
% stato è in forma semplificata: la proiezione sulle variabili della
% query e del goal corrente (come negli alberi semplificati).
%
% Uso:
%   swipl -q -g 'albero_clp("goal")' -t halt albero_clp.pl programma.pl
%   swipl -q -g 'albero_clp("goal", semplificato)' -t halt albero_clp.pl programma.pl
% Nella modalità "semplificato" si stampano solo gli stati critici: il
% primo, gli stati finali e quelli il cui primo letterale è un vincolo
% definito dall'utente.

:- use_module(library(clpr)).

albero_clp(Testo) :- albero_clp(Testo, completo).

albero_clp(Testo, Modo) :-
    term_string(Goal, Testo, [variable_names(Nomi)]),
    lista(Goal, G),
    nb_setval(risposte, []),
    scrivi_stato(G, Nomi, S0),
    format("~w~n", [S0]),
    nodo(G, Nomi, Modo, "", 0),
    nb_getval(risposte, R0), reverse(R0, R),
    (   R == [] -> writeln("Nessuna risposta: l'albero è finitamente fallito.")
    ;   length(R, N), format("Risposte (~d):~n", [N]),
        forall(member(X, R), format("   ~w~n", [X]))
    ).

lista((A, B), L) :- !, lista(A, LA), lista(B, LB), append(LA, LB, L).
lista(true, []) :- !.
lista(A, [A]).

primitivo({_}).
primitivo(_ = _).

% Un'equazione con un numero da un lato è un vincolo aritmetico (0.0 = 0
% è vero), le altre equazioni sono vincoli sugli alberi (unificazione).
esegui(T = S) :- ( number(T) ; number(S) ), !, {T = S}.
esegui(C) :- call(C).

nodo([], Nomi, _, R, _) :- !,
    risposta(Nomi, Testo),
    format("~w   SUCCESSO, risposta: ~w~n", [R, Testo]),
    nb_getval(risposte, L), nb_setval(risposte, [Testo|L]).
nodo(_, _, _, R, P) :- P >= 40, !,
    format("~w   … ramo troncato~n", [R]).
nodo([L|Resto], Nomi, Modo, R, P) :-
    primitivo(L), !,
    P1 is P + 1,
    (   \+ \+ esegui(L)
    ->  esegui(L),
        (   Modo == semplificato, Resto = [Q|_], primitivo(Q)
        ->  nodo(Resto, Nomi, Modo, R, P1)          % stato non critico: non lo stampo
        ;   scrivi_stato(Resto, Nomi, S),
            format("~w└─ ~w~n", [R, S]),
            string_concat(R, "   ", R1),
            nodo(Resto, Nomi, Modo, R1, P1)
        )
    ;   format("~w└─ ⟨ □ | false ⟩   FALLIMENTO (vincolo insoddisfacibile)~n", [R])
    ).
nodo([L|Resto], Nomi, Modo, R, P) :-
    functor(L, F, A), functor(T, F, A),
    findall(I, catch(nth_clause(T, I, _), _, fail), Is),
    (   Is == []
    ->  format("~w└─ ⟨ □ | false ⟩   FALLIMENTO (nessuna regola)~n", [R])
    ;   length(Is, N), P1 is P + 1,
        forall(nth1(K, Is, I),
               ( nth_clause(T, I, Ref), clause(H, B, Ref),
                 L =.. [_|Ts], H =.. [_|Ss],
                 maplist([X, Y, X = Y]>>true, Ts, Ss, Eqs),
                 lista(B, LB), append(Eqs, LB, G1), append(G1, Resto, Nuovo),
                 ( K == N -> Ramo = "└─", Sotto = "   " ; Ramo = "├─", Sotto = "│  " ),
                 string_concat(R, Sotto, R1),
                 (   Modo == semplificato
                 ->  format("~w~w[~w/~w regola ~d]~n", [R, Ramo, F, A, I]),
                     nodo(Nuovo, Nomi, Modo, R1, P1)
                 ;   scrivi_stato(Nuovo, Nomi, S),
                     format("~w~w[~w/~w regola ~d] ~w~n", [R, Ramo, F, A, I, S]),
                     nodo(Nuovo, Nomi, Modo, R1, P1)
                 ) ))
    ).

% ---------- scrittura degli stati ------------------------------------------

scrivi_stato(G, Nomi, Testo) :-
    term_variables(G, VG),
    nomi_variabili(Nomi, VG, Coppie),
    proietta(Coppie, Nomi, TC),
    copy_term(G-Coppie, G1-Coppie1, _),
    maplist([V-N]>>(V = N), Coppie1),
    goal_testo(G1, TG),
    format(string(Testo), "⟨ ~w | ~w ⟩", [TG, TC]).

risposta(Nomi, Testo) :-
    nomi_variabili(Nomi, [], Coppie),
    proietta(Coppie, Nomi, Testo).

% Coppie Variabile-'$VAR'(Nome): prima le variabili (libere) della query,
% poi le altre variabili del goal, chiamate _1, _2, ...
nomi_variabili(Nomi, VG, Coppie) :-
    include([_=V]>>var(V), Nomi, NL),
    maplist([N=V, V-'$VAR'(N)]>>true, NL, C0),
    maplist([V-_, V]>>true, C0, VQ0),
    term_variables(VQ0, VQ),
    exclude(contenuta(VQ), VG, Altre),
    foldl([V, V-'$VAR'(A), I0, I]>>(I is I0 + 1, format(atom(A), "_~d", [I])), Altre, C1, 0, _),
    append(C0, C1, Coppie).

contenuta(L, V) :- member(W, L), W == V, !.

% Il vincolo dello stato, proiettato (dump/3 di clpr) sulle variabili
% delle coppie, più i legami delle variabili della query a valori.
proietta(Coppie, Nomi, T) :-
    findall(S, ( member(N=V, Nomi), nonvar(V),
                 copy_term(V-Coppie, V1-Coppie1, _), maplist([X-Y]>>(X = Y), Coppie1),
                 format(string(S), "~w = ~W", [N, V1, [numbervars(true), quoted(true)]]) ), S1),
    include([V-_]>>attvar(V), Coppie, CA),
    (   CA == [] -> S2 = []
    ;   maplist([V-_, V]>>true, CA, Vs), maplist([_-N, N]>>true, CA, Ns),
        dump(Vs, Ns, Cs),
        ( Cs == [] -> S2 = []
        ; format(string(S0), "~W", [Cs, [numbervars(true), quoted(true)]]),
          sub_string(S0, 1, _, 1, Dentro), format(string(SC), "{~w}", [Dentro]), S2 = [SC] )
    ),
    append(S1, S2, Tutti),
    ( Tutti == [] -> T = "true" ; atomic_list_concat(Tutti, " ∧ ", T) ).

goal_testo([], "□") :- !.
goal_testo(G, T) :-
    atomic_list_concat_terms(G, ", ", T).

atomic_list_concat_terms(L, Sep, T) :-
    maplist([X, S]>>format(string(S), "~W", [X, [numbervars(true), quoted(true), spacing(next_argument)]]), L, Ss),
    atomic_list_concat(Ss, Sep, T).

