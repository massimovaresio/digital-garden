% Negazione per fallimento: \+ G riesce se G fallisce finitamente.

volo(X) :- uccello(X), \+ eccezione(X).
eccezione(X) :- pinguino(X).
eccezione(X) :- ferito(X).

uccello(pio).
uccello(kiwi).
uccello(rondo).
pinguino(kiwi).
ferito(rondo).

% Ordine degli atomi e variabili non legate.
studente(lia).
studente(max).
lavoratore(max).

solo_studente1(X) :- studente(X), \+ lavoratore(X).   % sicuro: X è già legata
solo_studente2(X) :- \+ lavoratore(X), studente(X).   % \+ con X libera

% Un programma in cui la negazione per fallimento non termina.
p :- \+ q.
q :- q.
