% Calcolo di materializzazione per EL (assiomi in forma normale).
% Traduzione degli assiomi (input translation), come fatti:
%   A(c)          -> inst(c, A)          R(c, d)       -> triple(c, R, d)
%   A ⊑ C         -> subClass(A, C)      A ⊓ B ⊑ C     -> subConj(A, B, C)
%   ∃R.A ⊑ C      -> subEx(R, A, C)      A ⊑ ∃R.B      -> supEx(A, R, B, e)
% dove e è un individuo ausiliario, uno per ogni assioma A ⊑ ∃R.B.

% regole d'inferenza
inst(X, Z)   :- inst(X, Y), subClass(Y, Z).
inst(X, Z)   :- subConj(Y1, Y2, Z), inst(X, Y1), inst(X, Y2).
inst(X, Z)   :- subEx(V, Y, Z), triple(X, V, X1), inst(X1, Y).
triple(X, V, E) :- supEx(Y, V, Z, E), inst(X, Y).
inst(E, Z)   :- supEx(Y, V, Z, E), inst(X, Y).

% ⊤ e ⊥: ogni individuo è in top; un individuo in bottom rende la KB inconsistente
individuo(X) :- inst(X, _).
individuo(X) :- triple(X, _, _).
individuo(Y) :- triple(_, _, Y).
inst(X, top) :- individuo(X).
inconsistente :- inst(_, bottom).
