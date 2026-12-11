% La stessa regola di scelta scritta con la sola negazione per default:
% nq(X) è un atomo nuovo che significa "q(X) non è stato scelto".
p(1). p(2). p(3).
q(X)  :- p(X), not nq(X).
nq(X) :- p(X), not q(X).
:- q(1), q(3).
#show q/1.
