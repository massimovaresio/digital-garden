% La versione con il default δ2 normale: studente(x) : ¬stipendio(x) / ¬stipendio(x)
dottorando(ugo).
studente(eva).
#defined -studente/1.   % nessuna regola conclude -studente
studente(X) :- dottorando(X), not -studente(X).
-stipendio(X) :- studente(X), not stipendio(X).
stipendio(X) :- dottorando(X), not -stipendio(X).
