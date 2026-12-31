"""Ricontrolla calcoli ed esercizi della parte III (algebra lineare).

Uso: python3 books/matematica/verifiche/parte3.py   (non è pubblicato nel sito)
"""
import numpy as np
import sympy as sp

M, R = sp.Matrix, sp.Rational
V = lambda *a: M(a)
vic = lambda a, b, tol=6e-3: abs(float(a) - b) < tol
cosn = lambda u, v: u.dot(v)/(u.norm()*v.norm())
x, y, z, k, a, b, t = sp.symbols("x y z k a b t", real=True)

# 23. Vettori
assert V(3, 4).norm() == 5 and V(3, 1) + V(1, 2) == V(4, 3)
assert cosn(V(2, 1, 0), V(4, 2, 0)) == 1 and vic(cosn(V(2, 1, 0), V(0, 1, 3)), .14) and vic((V(2, 1, 0) - V(4, 2, 0)).norm(), 2.24)
u, v = V(2, 1), V(1, 3)
assert u.dot(v) == 5 and u.dot(v)/u.dot(u)*u == u and v - u == V(-1, 2) and (v - u).dot(u) == 0
u, v = V(1, -2, 2), V(4, 0, 3)
assert (2*u - v, u.norm(), v.norm(), u.dot(v), cosn(u, v)) == (V(-2, -4, 1), 3, 5, 10, R(2, 3))
assert sp.solve(V(k, 3).dot(V(2, -4))) == [6]
assert cosn(V(5, 1, 4), V(4, 1, 5)) == R(41, 42) and vic(cosn(V(5, 1, 4), V(1, 5, 2)), .51)

# 24. Matrici
A = M([[1, 2, 0], [3, -1, 4]])
assert A*V(2, 1, 1) == V(4, 9) and A[1, 0] == 3
A, B = M([[1, 2], [3, 4]]), M([[0, 1], [1, 0]])
assert A*B == M([[2, 1], [4, 3]]) and B*A == M([[3, 4], [1, 2]])
assert 10*1000*10 + 10*10*1000 == 200_000 and 1000*10*1000 + 10*1000*1000 == 20_000_000
G = M([[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]])
assert (G**2)[0, 3] == 1 and [(G**2)[i, i] for i in range(4)] == [2, 2, 3, 1]
assert M([[1, 0, 2], [-1, 3, 1]])*M([[3, 1], [2, 1], [1, 0]]) == M([[5, 1], [4, 2]])
assert M([[1, 0], [0, 0]])*M([[0, 0], [0, 1]]) == sp.zeros(2)

# 25. Trasformazioni
Rq, S = M([[0, -1], [1, 0]]), M([[2, 0], [0, 1]])
assert S*Rq == M([[0, -2], [1, 0]]) and Rq*S == M([[0, -1], [2, 0]]) and S*Rq*V(1, 0) == V(0, 1) and Rq*S*V(1, 0) == V(0, 2)
T = lambda p, q: M([[1, 0, p], [0, 1, q], [0, 0, 1]])
assert T(2, 1)*sp.diag(Rq, 1)*T(-2, -1)*V(3, 1, 1) == V(2, 2, 1)
assert M([[2, -1], [1, 3]])*V(2, 1) == V(3, 5)
rot = lambda g: M([[sp.cos(g), -sp.sin(g)], [sp.sin(g), sp.cos(g)]])
assert sp.simplify(rot(b)*rot(a) - rot(a + b)) == sp.zeros(2)

# 26. Sistemi
A = M([[1, 1, 1], [2, 1, -1], [1, -1, 2]]); bb = V(6, 1, 5)
assert A.solve(bb) == V(1, 2, 3) and A.rank() == 3
C = A.row_join(bb); C[1, :] -= 2*C[0, :]; C[2, :] -= C[0, :]
assert C == M([[1, 1, 1, 6], [0, -1, -3, -11], [0, -2, 1, -1]])
C[2, :] -= 2*C[1, :]
assert C == M([[1, 1, 1, 6], [0, -1, -3, -11], [0, 0, 7, 21]])
s = V(1 - t, 1, t)
assert sp.simplify(M([[1, 1, 1], [1, -1, 1]])*s) == V(2, 0)
assert M([[1, 2], [3, -1]]).solve(V(5, 1)) == V(1, 2) and M([[2, 8], [4, 32]]).solve(V(44, 160)) == V(4, R(9, 2))
assert M([[1, 1, 2], [2, 2, 4]]).rank() == 1 and M([[1, 1, 2], [2, 2, 5]]).rank() == 2

# 27. Determinante e inversa
assert M([[2, 1], [1, 3]]).det() == 5 and M([[2, 4], [1, 2]]).det() == 0 and M([[2, 0, 1], [1, 3, 2], [0, 1, 1]]).det() == 3
A = M([[2, 1], [5, 3]])
assert A.inv() == M([[3, -1], [-5, 2]]) and A.inv()*V(4, 11) == V(1, 2)
E = M([[1, 1], [1, R(10001, 10000)]])
assert E.solve(V(2, R(20001, 10000))) == V(1, 1) and E.solve(V(2, R(20002, 10000))) == V(0, 2)
assert 39_900 < np.linalg.cond(np.array(E, float)) < 40_100 and np.isclose(np.linalg.cond(np.eye(2)*.01), 1)
assert M([[3, -2], [4, 1]]).det() == 11 and M([[1, 2, 3], [0, 4, 5], [0, 0, 6]]).det() == 24
assert set(sp.solve(M([[k, 2], [8, k]]).det())) == {4, -4} and M([[5, 2], [8, 5]]).inv() == M([[5, -2], [-8, 5]])/9

# 28. Basi e rango
assert M([[1, 1], [1, -1]]).solve(V(4, 1)) == V(R(5, 2), R(3, 2))
A = M([[1, 2, 3], [2, 4, 6], [1, 0, 1]])
assert A.rank() == 2 and A*V(1, 1, -1) == sp.zeros(3, 1) and len(A.nullspace()) == 1
assert 10_000*5000 == 50_000_000 and 20*15_000 == 300_000
assert V(1, 2, 0) + V(0, 1, 1) == V(1, 3, 1)

# 29. Autovalori
def coppie(A, *c):
    assert A.eigenvals().keys() == {l for l, _ in c}, A.eigenvals()
    assert all(A*v == l*v for l, v in c)
coppie(M([[2, 1], [1, 2]]), (3, V(1, 1)), (1, V(1, -1)))
coppie(M([[4, 1], [2, 3]]), (5, V(1, 1)), (2, V(1, -2)))
coppie(M([[1, 2], [3, 2]]), (4, V(2, 3)), (-1, V(1, -1)))
coppie(M([[R(9, 10), R(1, 5)], [R(1, 10), R(4, 5)]]), (1, V(R(2, 3), R(1, 3))), (R(7, 10), V(1, -1)))
coppie(M([[2, 4], [4, 2]]), (6, V(1, 1)), (-2, V(1, -1)))
assert not M([[1, 1], [0, 1]]).is_diagonalizable() and M([[0, -1], [1, 0]]).eigenvals().keys() == {sp.I, -sp.I}
assert M([[1, 1], [1, 0]]).eigenvals().keys() == {(1 + sp.sqrt(5))/2, (1 - sp.sqrt(5))/2} and vic((1 + 5**.5)/2, 1.618, 1e-3)
D = sp.diag(2, -3)
assert (D**2, D.inv(), D + sp.eye(2)) == (sp.diag(4, 9), sp.diag(R(1, 2), R(-1, 3)), sp.diag(3, -2))
assert sp.hessian(x**2 + 3*y**2, (x, y)) == sp.diag(2, 6) and sp.hessian(x**2 + 4*x*y + y**2, (x, y)) == M([[2, 4], [4, 2]])
P = np.array([[.7, .2], [.3, .8]])
assert np.allclose(np.linalg.matrix_power(P, 200) @ [1, 0], [.4, .6])

# 30. Minimi quadrati, SVD
A, bb = M([[0, 1], [1, 1], [2, 1]]), V(1, 3, 4)
assert A.T*A == M([[5, 3], [3, 3]]) and A.T*bb == V(11, 8)
s = (A.T*A).solve(A.T*bb); e = A*s - bb
assert s == V(R(3, 2), R(7, 6)) and e == V(R(1, 6), R(-1, 3), R(1, 6)) and e.dot(e) == R(1, 6) and A.T*e == sp.zeros(2, 1)
A, bb = M([[-1, 1], [0, 1], [1, 1]]), V(0, 1, 4)
assert A.T*A == sp.diag(2, 3) and A.T*bb == V(4, 5) and (A.T*A).solve(A.T*bb) == V(2, R(5, 3))
assert 50*1801 == 90_050 and vic(90_050/800_000, .11)
assert np.allclose(np.linalg.svd(np.diag([3., -2.]))[1], [3, 2])
rng = np.random.default_rng(0); X = rng.normal(size=(40, 3)) @ rng.normal(size=(3, 3)); X -= X.mean(0)
U, S_, Vt = np.linalg.svd(X)
assert np.allclose(S_**2/39, np.linalg.eigvalsh(np.cov(X.T))[::-1])
A2 = (U[:, :2]*S_[:2]) @ Vt[:2]
assert np.isclose(((X - A2)**2).sum(), S_[2]**2)

print("Parte III: tutti i controlli superati")
