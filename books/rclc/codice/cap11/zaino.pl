% Lo spuntino per un'escursione: una bevanda, un panino e un frutto con
% al massimo 650 kcal in tutto. Due versioni dello stesso modello.
:- use_module(library(clpr)).

bevanda(succo, 250).    bevanda(the, 90).      bevanda(acqua, 0).
panino(salame, 520).    panino(formaggio, 430). panino(verdure, 310).
frutto(banana, 110).    frutto(mela, 80).       frutto(fichi, 290).

% Sceglie un elemento e conta quante scelte vengono provate (per
% confrontare le due versioni). Le calorie si collegano con un vincolo e
% non per unificazione: se il risolutore ha già dedotto K = 80.0, il
% fatto con 80 deve andare bene (80.0 e 80 sono termini diversi!).
:- initialization(nb_setval(prove, 0)).
prova(Tipo, Nome, K) :-
    call(Tipo, Nome, K0), {K = K0},
    nb_getval(prove, P), P1 is P + 1, nb_setval(prove, P1).

% Genera e verifica: prima si sceglie tutto, poi si controlla il totale.
spuntino_gt(B, P, F) :-
    prova(bevanda, B, KB), prova(panino, P, KP), prova(frutto, F, KF),
    Tot is KB + KP + KF, Tot =< 650.

% Vincola e genera: il vincolo sul totale è posto PRIMA delle scelte;
% il risolutore scarta una scelta parziale appena il totale non può più
% restare sotto il limite (il frutto ha almeno 80 kcal).
spuntino_cg(B, P, F) :-
    {KB + KP + KF =< 650, KF >= 80},
    prova(bevanda, B, KB), prova(panino, P, KP), prova(frutto, F, KF).

conta(Goal, Soluzioni, Prove) :-
    nb_setval(prove, 0),
    aggregate_all(count, Goal, Soluzioni),
    nb_getval(prove, Prove).
