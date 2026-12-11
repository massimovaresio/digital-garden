% Due default in conflitto: chi studia di solito non ha un reddito,
% chi lavora di solito sì. Per chi fa entrambe le cose i default si
% contraddicono e ci sono due modelli stabili.
studente(lia). lavoratore(lia).
studente(ugo).

reddito(X)    :- lavoratore(X), not no_reddito(X).
no_reddito(X) :- studente(X), not reddito(X).

#show reddito/1.
#show no_reddito/1.
