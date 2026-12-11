% Ogni relazione di tirocinio ha un relatore; servono due revisori,
% diversi dal relatore e dello stesso settore della relazione;
% ogni docente rivede al massimo 2 relazioni.
docente(ana, ia). docente(bea, ia). docente(cesare, ia). docente(fabio, ia).
docente(dora, reti). docente(elio, reti). docente(gino, reti).
relazione(r1, ana, ia). relazione(r2, bea, ia).
relazione(r3, dora, reti). relazione(r4, ana, ia).

% GENERATE
2 { revisore(R, D) : docente(D, Settore), D != Relatore } 2 :- relazione(R, Relatore, Settore).
% DEFINE
carico(D, N) :- docente(D, _), N = #count { R : revisore(R, D) }.
% TEST
:- carico(D, N), N > 2.

#show revisore/2.
