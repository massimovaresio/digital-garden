% Turni in biblioteca: per ogni giorno servono esattamente 2 volontari
% tra quelli disponibili; nessuno fa più di 'max' turni.
#const max = 2.

volontario(anna; bea; carlo; dino).
giorno(lun; mar; mer).
indisponibile(bea, lun).
indisponibile(carlo, mer).
esperto(anna). esperto(dino).

% scelta con limiti: esattamente 2 volontari al giorno, tra i disponibili
2 { turno(V, G) : volontario(V), not indisponibile(V, G) } 2 :- giorno(G).

% aggregato #count: al più max turni a testa
:- volontario(V), #count { G : turno(V, G) } > max.

% letterale condizionale nel corpo: ogni giorno almeno un esperto
ha_esperto(G) :- turno(V, G), esperto(V).
:- giorno(G), not ha_esperto(G).

#show turno/2.
