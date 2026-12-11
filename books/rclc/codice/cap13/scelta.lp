% Una regola di scelta e un vincolo d'integrità.
p(1). p(2). p(3).
{ q(X) } :- p(X).        % per ogni X si può scegliere q(X) oppure no
:- q(1), q(3).           % ma non insieme q(1) e q(3)
#show q/1.
