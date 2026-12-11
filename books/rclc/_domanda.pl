% Strumento usato solo per generare le pagine del libro:
% carica un file, esegue una domanda e stampa tutte le risposte
% in un formato simile a quello dell'interprete interattivo.
%
% Uso: swipl -q _domanda.pl -- <file.pl> "<domanda>"

:- initialization(main, main).

main :-
    current_prolog_flag(argv, [File, Testo|_]),
    consult(File),
    term_string(Goal, Testo, [variable_names(Nomi)]),
    (   catch(risposte(Goal, Nomi, N), E, (print_message(error, E), N = errore))
    ->  true
    ;   N = 0
    ),
    (   N == 0 -> writeln('false.') ; true ),
    halt.

risposte(Goal, Nomi, N) :-
    findall(S, (limite(Goal), testo(Nomi, S)), L),
    length(L, N),
    stampa_tutte(L).

stampa_tutte([]).
stampa_tutte([S]) :- !, format("~w.~n", [S]).
stampa_tutte([S|T]) :- format("~w ;~n", [S]), stampa_tutte(T).

limite(Goal) :- call_nth(Goal, K), ( K > 50 -> !, fail ; true ).

testo(Nomi, Testo) :-
    include(visibile, Nomi, Vis),
    term_variables(Vis, Vs),
    copy_term(Vis+Vs, Vis1+_, Residui0),
    bind_nomi(Vis1),
    term_variables(Vis1+Residui0, Liberi),
    nomina_liberi(Liberi, 0),
    findall(S, (member(Nome=Val, Vis1), Val \== '$VAR'(Nome),
                format(string(S), "~w = ~W", [Nome, Val, [quoted(true), numbervars(true), portray(true)]])),
            Leg),
    findall(S, (member(R, Residui0), format(string(S), "~W", [R, [quoted(true), numbervars(true)]])), Res),
    append(Leg, Res, Tutte),
    (   Tutte == [] -> Testo = "true"
    ;   atomic_list_concat(Tutte, ',\n', Testo)
    ).

visibile(Nome=_) :- \+ sub_atom(Nome, 0, 1, _, '_').

nomina_liberi([], _).
nomina_liberi([V|T], I) :-
    C is 0'A + I mod 26, char_code(L, C), atom_concat('_', L, Nome),
    V = '$VAR'(Nome), I1 is I + 1, nomina_liberi(T, I1).

bind_nomi([]).
bind_nomi([Nome=V|T]) :- ( var(V) -> V = '$VAR'(Nome) ; true ), bind_nomi(T).
