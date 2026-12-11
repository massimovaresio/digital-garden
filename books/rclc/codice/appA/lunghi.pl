% Esercizio A.6: piu_lungo(X, Y) se la lista X ha più elementi della lista Y.
piu_lungo([_ | _], []).
piu_lungo([_ | X], [_ | Y]) :- piu_lungo(X, Y).
