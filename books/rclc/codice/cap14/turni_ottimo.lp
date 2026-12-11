% Aggiunge preferenze con priorità ai turni.
preferisce(anna, mar). preferisce(bea, mer). preferisce(carlo, lun).

% priorità 2 (più importante): il minor numero di turni non preferiti
#minimize { 1@2, V, G : turno(V, G), not preferisce(V, G) }.

% priorità 1: il minor carico per il più occupato. Se qualcuno ha N turni,
% le tuple 1, ..., N contano 1 ciascuna: la somma è il carico massimo.
carico(V, N) :- volontario(V), N = #count { G : turno(V, G) }.
#minimize { 1@1, K : carico(_, N), K = 1..N }.
