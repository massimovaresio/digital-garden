% Il giro più corto che parte da casa, visita tutti i luoghi una volta
% e torna a casa (ciclo hamiltoniano di costo minimo).
luogo(casa; posta; banca; farmacia; mercato).
strada(casa, posta, 4).    strada(casa, banca, 7).    strada(casa, mercato, 3).
strada(posta, banca, 2).   strada(posta, farmacia, 5). strada(banca, farmacia, 3).
strada(farmacia, mercato, 6). strada(banca, mercato, 8).
collegati(X, Y, D) :- strada(X, Y, D).
collegati(Y, X, D) :- strada(X, Y, D).

% GENERATE: da ogni luogo si esce una volta e in ogni luogo si entra una volta
1 { va(X, Y) : collegati(X, Y, _) } 1 :- luogo(X).
1 { va(X, Y) : collegati(X, Y, _) } 1 :- luogo(Y).

% DEFINE: raggiungibilità da casa lungo il giro scelto
raggiunto(casa).
raggiunto(Y) :- raggiunto(X), va(X, Y).

% TEST: niente sottocicli, tutti i luoghi sono sul giro che parte da casa
:- luogo(X), not raggiunto(X).

% OTTIMIZZAZIONE
#minimize { D, X, Y : va(X, Y), collegati(X, Y, D) }.
#show va/2.
