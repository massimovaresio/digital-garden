% Assegnare a ogni studente un tutor: un docente che insegna un corso del
% primo anno in una sede DIVERSA da quella dello studente.
studente(sara, vercelli). studente(tommaso, novara). studente(ugo, alessandria).
insegna(bianchi, logica, vercelli).   insegna(rossi, analisi, novara).
insegna(verdi, basi_dati, alessandria). insegna(neri, programmazione, novara).
anno(logica, 1). anno(analisi, 1). anno(programmazione, 1). anno(basi_dati, 2).

% GENERATE (con DEFINE dentro la condizione): esattamente un tutor ammissibile
1 { tutor(D, S) : insegna(D, C, Sede1), anno(C, 1), Sede1 != Sede } 1 :- studente(S, Sede).

#show tutor/2.
