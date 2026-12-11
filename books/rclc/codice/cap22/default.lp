% Default con variabili tradotti in ASP.
% Un default  α : β1 ∧ ... ∧ βn / γ  diventa la regola
%     γ :- α, not ¬β1, ..., not ¬βn.
% (-p è la negazione classica di p in clingo). I modelli stabili
% corrispondono alle estensioni (per teorie con soli letterali e regole).
dottorando(ugo).
studente(eva).
#defined -studente/1.   % nessuna regola conclude -studente

% δ1 = dottorando(x) : studente(x) / studente(x)
studente(X) :- dottorando(X), not -studente(X).
% δ2 = studente(x) : ¬stipendio(x) ∧ ¬dottorando(x) / ¬stipendio(x)
-stipendio(X) :- studente(X), not stipendio(X), not dottorando(X).
% δ3 = dottorando(x) : stipendio(x) / stipendio(x)
stipendio(X) :- dottorando(X), not -stipendio(X).
