% Fattoriale con i vincoli: fatt(N, F) vale se F = N!.
% In clpr i numeri nella testa si confrontano per unificazione sintattica
% (0.0 e 0 sono termini diversi): per questo i casi si scrivono con
% vincoli espliciti nel corpo.
:- use_module(library(clpr)).

fatt(N, F) :- {N = 0, F = 1}.
fatt(N, F) :- {N >= 1, F = N * F1, N1 = N - 1}, fatt(N1, F1).

% Lo stesso con l'aritmetica del Prolog, per confronto.
fatt_is(0, 1).
fatt_is(N, F) :- N >= 1, N1 is N - 1, fatt_is(N1, F1), F is N * F1.

% Con un vincolo ridondante (vero per ogni fattoriale, ma non necessario
% per definirlo): F >= N permette di scartare i rami in cui N supera F.
fatt_r(N, F) :- {N = 0, F = 1}.
fatt_r(N, F) :- {N >= 1, F >= N, F = N * F1, N1 = N - 1}, fatt_r(N1, F1).
