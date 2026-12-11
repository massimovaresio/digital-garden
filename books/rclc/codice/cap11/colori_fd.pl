% Colorare una cartina con CLP(FD): regioni confinanti, colori diversi.
:- use_module(library(clpfd)).

confina(a, b). confina(a, c). confina(b, c). confina(b, d).
confina(c, d). confina(c, e). confina(d, e).

colora(K, Colori) :-
    Regioni = [a, b, c, d, e],
    length(Regioni, N), length(Colori, N),
    Colori ins 1..K,                                % domini
    pairs_keys_values(Coppie, Regioni, Colori),
    findall(X-Y, confina(X, Y), Archi),
    vincoli(Archi, Coppie),                         % vincoli
    Colori = [1|_],                                 % rompe la simmetria
    label(Colori).                                  % ricerca

vincoli([], _).
vincoli([X-Y|T], Coppie) :-
    memberchk(X-CX, Coppie), memberchk(Y-CY, Coppie),
    CX #\= CY,
    vincoli(T, Coppie).

% La propagazione da sola, prima della ricerca.
solo_vincoli(Colori) :-
    Colori = [A, B, C, D, E],
    Colori ins 1..3,
    A #\= B, A #\= C, B #\= C, B #\= D, C #\= D, C #\= E, D #\= E,
    A = 1, B = 2.
