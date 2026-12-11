% Simulazione 2, domanda 3.
ultimo([X], X).
ultimo([_ | T], X) :- ultimo(T, X).
