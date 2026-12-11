% Default con eccezioni: di solito un negozio è aperto di sabato,
% salvo che sia in ferie o che si sappia che chiude.
negozio(forno; libreria; ferramenta).
in_ferie(libreria).
chiude_sabato(ferramenta).

aperto(N) :- negozio(N), not chiuso(N).
chiuso(N) :- in_ferie(N).
chiuso(N) :- chiude_sabato(N).

#show aperto/1.
