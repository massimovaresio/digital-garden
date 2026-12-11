% Classificazione: per ogni nome di concetto A un individuo testimone c(A)
% con inst(c(A), A). Allora A ⊑ B vale se e solo se si deriva inst(c(A), B).
concetto(A) :- subClass(A, _).   concetto(B) :- subClass(_, B).
concetto(A) :- subConj(A, _, _). concetto(B) :- subConj(_, B, _).
concetto(C) :- subConj(_, _, C).
concetto(A) :- subEx(_, A, _).   concetto(C) :- subEx(_, _, C).
concetto(A) :- supEx(A, _, _, _). concetto(B) :- supEx(_, _, B, _).
inst(c(A), A) :- concetto(A).
sussunto(A, B) :- concetto(A), concetto(B), A != B, inst(c(A), B), B != top,
                 not ausiliario(A), not ausiliario(B).
#defined ausiliario/1.
#show.
#show sussunto/2.
