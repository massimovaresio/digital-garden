% Strumento usato solo per generare le pagine del libro:
% carica un file, esegue una domanda e stampa le risposte, una alla volta,
% in un formato simile a quello dell'interprete interattivo.
%
% Uso: swipl -q _domanda.pl -- <file.pl> "<domanda>" [<max risposte>]

:- initialization(main, main).

main :-
    current_prolog_flag(argv, [File, Testo|Altri]),
    ( Altri = [M|_] -> atom_number(M, Max) ; Max = 50 ),
    consult(File),
    term_string(Goal, Testo, [variable_names(Nomi)]),
    nb_setval(conta, 0),
    catch(forall(call_nth(Goal, K),
                 ( testo(Nomi, S),
                   ( K > 1 -> format(" ;~n") ; true ),
                   format("~w", [S]), flush_output,
                   nb_setval(conta, K),
                   ( K >= Max -> format(" ;~n% (le altre risposte non sono mostrate)"), throw(basta) ; true ) )),
          E, true),
    nb_getval(conta, N),
    (   nonvar(E), E \== basta
    ->  ( N > 0 -> format(" ;~n") ; true ),
        message_to_codes(E, Msg), format("ERROR: ~s~n", [Msg])
    ;   N == 0 -> writeln('false.')
    ;   N < Max -> writeln('.')
    ;   nl
    ),
    halt.

message_to_codes(E, Codes) :-
    '$messages':translate_message(E, Lines, []),
    with_output_to(codes(Codes), print_message_lines(current_output, '', Lines)),
    !.
message_to_codes(E, Codes) :- format(codes(Codes), "~q", [E]).

testo(Nomi, Testo) :-
    include(visibile, Nomi, Vis),
    term_variables(Vis, Vs),
    vincoli_clpr(Vis, Clpr),
    copy_term(Vis+Vs, Vis1+_, Residui00),
    exclude(di_clpr, Residui00, Residui0),
    bind_nomi(Vis1),
    term_variables(Vis1+Residui0, Liberi),
    nomina_liberi(Liberi, 0),
    findall(S, (member(Nome=Val, Vis1), Val \== '$VAR'(Nome),
                format(string(S), "~w = ~W", [Nome, Val, [quoted(true), numbervars(true), portray(true)]])),
            Leg),
    findall(S, (member(R, Residui0), format(string(S), "~W", [R, [quoted(true), numbervars(true)]])), Res0),
    list_to_set(Res0, Res1),
    append(Res1, Clpr, Res),
    append(Leg, Res, Tutte),
    (   Tutte == [] -> Testo = "true"
    ;   atomic_list_concat(Tutte, ',\n', Testo)
    ).

% Con library(clpr) i vincoli si proiettano sulle variabili della domanda
% con dump/3, come fa l'interprete: le variabili locali non compaiono.
vincoli_clpr(Vis, [S]) :-
    current_predicate(clpr:dump/3),
    include([_=V]>>attvar(V), Vis, Attr), Attr \== [],
    maplist([N=V, V, '$VAR'(N)]>>true, Attr, Vs, Ns),
    clpr:dump(Vs, Ns, Cs), Cs \== [], !,
    format(string(S0), "~W", [Cs, [quoted(true), numbervars(true)]]),
    sub_string(S0, 1, _, 1, Dentro),
    format(string(S), "{~w}", [Dentro]).
vincoli_clpr(_, []).

di_clpr(clpr:_).
di_clpr({_}) :- current_predicate(clpr:dump/3).

visibile(Nome=_) :- \+ sub_atom(Nome, 0, 1, _, '_').

nomina_liberi([], _).
nomina_liberi([V|T], I) :-
    C is 0'A + I mod 26, char_code(L, C), atom_concat('_', L, Nome),
    V = '$VAR'(Nome), I1 is I + 1, nomina_liberi(T, I1).

bind_nomi([]).
bind_nomi([Nome=V|T]) :- ( var(V) -> V = '$VAR'(Nome) ; true ), bind_nomi(T).
