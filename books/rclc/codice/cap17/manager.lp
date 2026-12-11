% Un esistenziale innocuo: "ogni manager supervisiona almeno un dipendente".
% Il termine supervisionato_da(X) rappresenta il dipendente ignoto.
manager(ada). manager(bo).
supervisiona(bo, cy). dipendente(cy).

supervisiona(X, supervisionato_da(X)) :- manager(X), not ha_supervisionato(X).
dipendente(supervisionato_da(X)) :- manager(X), not ha_supervisionato(X).
ha_supervisionato(X) :- supervisiona(X, Y), dipendente(Y), Y != supervisionato_da(X).

% vincolo: nessuno è insieme manager e dipendente
:- manager(X), dipendente(X).
#show supervisiona/2. #show dipendente/1.
