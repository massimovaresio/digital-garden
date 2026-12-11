% Negazione per default (not) e negazione esplicita (-).
% Un treno è "in orario" se si sa che lo è; è "in ritardo" (-in_orario)
% solo se lo si sa. Per gli altri non si conclude nulla.
treno(r1; r2; r3).
in_orario(r1).
-in_orario(r2).

sconosciuto(T) :- treno(T), not in_orario(T), not -in_orario(T).
% Ipotesi del mondo chiuso solo dove la vogliamo:
non_arrivato(T) :- treno(T), not in_orario(T).

#show in_orario/1. #show -in_orario/1. #show sconosciuto/1. #show non_arrivato/1.
