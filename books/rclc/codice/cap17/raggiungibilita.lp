% Datalog: EDB (i collegamenti diretti) e IDB (la raggiungibilità).
% EDB
collegamento(torino, milano).  collegamento(milano, bologna).
collegamento(bologna, firenze). collegamento(firenze, roma).
collegamento(genova, milano).

% IDB: regole ricorsive, nessun simbolo di funzione, nessuna negazione
raggiunge(X, Y) :- collegamento(X, Y).
raggiunge(X, Z) :- raggiunge(X, Y), collegamento(Y, Z).

#show raggiunge/2.
