% Planning a orizzonte fissato in ASP (la stessa idea di SATPlan).
% Il dominio si descrive con fatti: init/1, goal/2, pre/3, add/2, del/2.
#const t = 4.
#const k = 1.   % azioni per passo: 1 = assiomi di esclusione
passo(0..t-1).

% al più k azioni per passo; nessuna azione = attesa
{ fa(A, T) : azione(A) } k :- passo(T).

% precondizioni
:- fa(A, T), pre(A, F, vero), not vale(F, T).
:- fa(A, T), pre(A, F, falso), vale(F, T).

% stato iniziale e stato successore (inerzia con la negazione per default)
vale(F, 0) :- init(F).
vale(F, T + 1) :- fa(A, T), add(A, F).
vale(F, T + 1) :- vale(F, T), passo(T), not tolto(F, T).
tolto(F, T) :- fa(A, T), del(A, F).

% goal al tempo t
:- goal(F, vero), not vale(F, t).
:- goal(F, falso), vale(F, t).

#show fa/2.
