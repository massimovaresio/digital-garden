:- use_module(library(clpfd)).

amici(A, B, C) :-
    [A, B, C] ins 18..25,          % domini
    all_different([A, B, C]),      % vincoli
    A + B + C #= 63,
    A #> B,
    C #= B + 1,
    label([A, B, C]).              % ricerca
