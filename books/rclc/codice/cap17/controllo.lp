% Controllo societario: una regola ricorsiva con un aggregato.
% possiede(Y, Z, W): la società Y possiede il W per cento di Z.
azienda(alfa; beta; gamma; delta; epsilon; zeta).
possiede(alfa, beta, 60).
possiede(alfa, gamma, 30).   possiede(beta, gamma, 25).
possiede(gamma, delta, 51).
possiede(alfa, zeta, 10).    possiede(beta, zeta, 30).  possiede(gamma, zeta, 15).
possiede(epsilon, delta, 49). possiede(epsilon, zeta, 45).

% (1) ogni società controlla sé stessa
controlla(X, X) :- azienda(X).
% (2) X controlla Z se le società controllate da X possiedono in tutto
%     più del 50 per cento di Z
controlla(X, Z) :- azienda(X), azienda(Z), X != Z,
                   #sum { W, Y : controlla(X, Y), possiede(Y, Z, W) } > 50.

#show.
#show controlla(X, Z) : controlla(X, Z), X != Z.
