parente(X, Y) :- fratello(X, Y).
parente(X, Y) :- cugino(X, Y).
fratello(leo, mia).
fratello(mia, leo).
cugino(leo, nora).
cugino(nora, olga).
