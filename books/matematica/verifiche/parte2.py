"""Ricontrolla calcoli ed esercizi della parte II (analisi).

Uso: python3 books/matematica/verifiche/parte2.py   (non è pubblicato nel sito)
"""
from math import (atan, cos, degrees, dist, e, exp, factorial, isclose, log, log2, pi, radians, sin, sqrt)
import sympy as sp

x, y, h, n, r, t, m, q, w, b = sp.symbols("x y h n r t m q w b", real=True)
i, k = sp.symbols("i k", integer=True)
N = sp.symbols("N", integer=True, positive=True)
lam, p = sp.symbols("lambda p", positive=True)
oo, R = sp.oo, sp.Rational
zero = lambda z: sp.simplify(z) == 0
vic = lambda a, c, tol=6e-3: abs(float(a) - c) < tol

# 11. Geometria
assert dist((-1, 3), (5, -5)) == 10 and dist((1, 2), (4, 6)) == 5 and 5 > 4.5 and 4.5**2 == 20.25
assert 2*(R(-1, 2)) == -1 and R(-1, 2)*1 + R(5, 2) == 2
assert vic(3/sqrt(5), 1.34) and (3 + 4 - 4, 1 - 4) == (3, -3)
assert zero(x**2 + y**2 - 4*x + 2*y - 4 - ((x-2)**2 + (y+1)**2 - 9))
assert zero(x**2 + y**2 + 6*x - 8*y - ((x+3)**2 + (y-4)**2 - 25))
A, B, C = sp.symbols("A B C")
assert zero((A*x**2 + B*x + C).subs(x, -B/(2*A)) + (B**2 - 4*A*C)/(4*A))
assert sp.solve([y - 3*x + 1, y + x - 7]) == {x: 2, y: 5}
assert sp.solve(sp.diff(x*(20 - x))) == [10]

# 12. Trigonometria
assert [sp.sin(v) for v in (pi*0, sp.pi/6, sp.pi/4, sp.pi/3, sp.pi/2, sp.pi)] == [0, R(1, 2), sp.sqrt(2)/2, sp.sqrt(3)/2, 1, 0]
assert vic(degrees(atan(.1)), 5.7, .02) and sp.tan(sp.pi/6) == sp.sqrt(3)/3
assert zero(sp.expand_trig(sp.sin(x + y)) - sp.sin(x)*sp.cos(y) - sp.cos(x)*sp.sin(y))
rot = lambda a, c, g: (a*cos(g) - c*sin(g), a*sin(g) + c*cos(g))
assert all(isclose(u, v) for u, v in zip(rot(2, 1, pi/2), (-1, 2)))
assert sp.cos(3*sp.pi/4) == -sp.sqrt(2)/2 and vic(50*sqrt(3), 86.6, .01)
assert sp.solveset(2*sp.sin(x) - 1, x, sp.Interval.Ropen(0, 2*sp.pi)) == {sp.pi/6, 5*sp.pi/6}

# 13. Funzioni
f = (2*x + 1)/(x - 3)
assert zero(f.subs(x, (3*y + 1)/(y - 2)) - y)
assert zero((x**2 - 4)/(x**2 + 1) - (1 - 5/(x**2 + 1)))
S = 1/(1 + sp.exp(-x))
assert zero(S.subs(x, -x) - 1 + S) and zero(S.subs(x, sp.log(y/(1 - y))) - y)
assert vic(log(100)/log(1.5), 11.36) and 1000*1.5**11 < 1e5 < 1000*1.5**12
assert zero((sp.exp(2*x) - 1).subs(x, sp.log(y + 1)/2) - y)

# 14. Successioni
a = 1
for j in range(12):
    assert a == 2**(j + 1) - 1
    a = 2*a + 1
assert [round((1 + 1/v)**v, 4) for v in (1, 10, 100, 10000)] == [2, 2.5937, 2.7048, 2.7181]
z = [1.0]
for _ in range(5):
    z.append((z[-1] + 2/z[-1])/2)
assert [round(v, 6) for v in z[:4]] == [1, 1.5, 1.416667, 1.414216] and isclose(z[-1], sqrt(2))
for v in range(1, 30):
    assert sum(R(1, j*(j + 1)) for j in range(1, v + 1)) == 1 - R(1, v + 1)
    assert sum(j*j for j in range(1, v + 1)) == v*(v + 1)*(2*v + 1)//6
    assert sum(j*2**j for j in range(v)) == (v - 2)*2**v + 2
H = sum(1/j for j in range(1, 100001))
assert vic(H - log(100000), .577, 1e-3)
assert sp.limit((3*N**2 + N)/(2*N**2 - 5), N, oo) == R(3, 2) and sp.limit(N/2**N, N, oo) == 0
assert sp.limit(sp.sqrt(N + 1) - sp.sqrt(N), N, oo) == 0
assert 1/(1 - R(2, 3)) == 3 and R(7, 10)/(1 - R(1, 10)) == R(7, 9) and 1/(1 - R(1, 10)) == R(10, 9)
assert all(3*v*v + 10*v <= 4*v*v for v in range(10, 500))
assert round(10**6*(10**6 - 1)/2/1e9) == 500

# 15. Limiti
L = sp.limit
assert L((x**2 - 1)/(x - 1), x, 1) == 2 and L((x**2 - 9)/(x**2 - 3*x), x, 3) == 2
assert L((2*x**2 - x)/(5*x**2 + 3), x, oo) == R(2, 5) and L(sp.sin(3*x)/x, x, 0) == 3
assert [L(g, x, 0) for g in (sp.sin(x)/x, (1 - sp.cos(x))/x**2, (sp.exp(x) - 1)/x, sp.log(1 + x)/x)] == [1, R(1, 2), 1, 1]
assert L((x**2 - 5*x + 6)/(x - 2), x, 2) == -1 and L((sp.sqrt(1 + x) - 1)/x, x, 0) == R(1, 2)
assert L(x**10*sp.exp(-x), x, oo) == 0 and L((x**2 + 1)/(x - 1) - x, x, oo) == 1 == L((x**2 + 1)/(x - 1) - x, x, -oo)
def bisezione(f, a, b, tol=1e-6):
    passi = 0
    while b - a > tol:
        c = (a + b)/2
        if f(a)*f(c) <= 0:
            b = c
        else:
            a = c
        passi += 1
    return (a + b)/2, passi
z, passi = bisezione(lambda v: v**3 - v - 2, 1, 2)
assert vic(z, 1.52138, 1e-5) and passi == 20
assert vic(bisezione(lambda v: cos(v) - v, 0, 1)[0], .739, 1e-3)

# 16. Derivate
D = sp.diff
X = sp.symbols("X", positive=True)
for g, d in [(X**p, p*X**(p - 1)), (sp.sqrt(X), 1/(2*sp.sqrt(X))), (1/X, -1/X**2), (p**X, p**X*sp.log(p)), (sp.log(X)/sp.log(p), 1/(X*sp.log(p))),
             (sp.tan(x), 1 + sp.tan(x)**2), (sp.atan(x), 1/(1 + x**2)), (x**2*sp.sin(x), 2*x*sp.sin(x) + x**2*sp.cos(x)),
             (sp.exp(-x**2), -2*x*sp.exp(-x**2)), (sp.log(1 + x**2), 2*x/(1 + x**2)), (S, S*(1 - S)),
             (3*X**4 - 2*sp.sqrt(X) + 7, 12*X**3 - 1/sp.sqrt(X)), (x*sp.exp(x), (1 + x)*sp.exp(x)),
             (x/(x**2 + 1), (1 - x**2)/(x**2 + 1)**2), (sp.sin(3*x**2), 6*x*sp.cos(3*x**2))]:
    assert zero(D(g, X if g.has(X) else x) - d), g
E = (1/(1 + sp.exp(-(w*2 + b))) - 1)**2
v0 = {w: R(1, 2), b: -1}
assert (E.subs(v0), D(E, w).subs(v0), D(E, b).subs(v0)) == (R(1, 4), R(-1, 2), R(-1, 4))
assert vic(sqrt(4.1), 2.02485, 1e-5) and vic(log(1.05), .04879, 1e-5)
assert L((sp.exp(x) - 1 - x)/x**2, x, 0) == R(1, 2) and L(sp.log(x)/x, x, oo) == 0

# 17. Studio di funzione
f = x*sp.exp(-x)
assert zero(D(f) - (1 - x)*sp.exp(-x)) and zero(D(f, x, 2) - (x - 2)*sp.exp(-x))
assert vic(1/e, .37) and vic(2/e**2, .27) and L(f, x, -oo) == -oo and L(f, x, oo) == 0
g = x**2/(x - 1)
assert zero(D(g) - x*(x - 2)/(x - 1)**2) and zero(D(g, x, 2) - 2/(x - 1)**3) and zero(g - (x + 1 + 1/(x - 1))) and g.subs(x, 2) == 4
c = 4000/X + 10*X
assert sp.solve(D(c)) == [20] and c.subs(X, 20) == 400 and zero(D(c, X, 2) - 8000/X**3)
for g, s in [(sp.exp(x), 1 + x + x**2/2 + x**3/6), (sp.sin(x), x - x**3/6), (sp.cos(x), 1 - x**2/2), (sp.log(1 + x), x - x**2/2 + x**3/3), (1/(1 - x), 1 + x + x**2 + x**3)]:
    assert zero(sp.series(g, x, 0, 4).removeO() - s)
assert 0 < exp(.1) - 1.105 < 2e-4
g = x**3 - 3*x
assert [g.subs(x, v) for v in (-2, -1, 1, 3)] == [-2, 2, -2, 18]
assert abs(1 - .04/2 + .0016/24 - cos(.2)) < 1e-6 and vic(cos(.2), .98006657, 1e-8)

# 18. Integrali
I = sp.integrate
assert I(x**2, (x, 0, 3)) == 9 and zero(I(2*x*sp.exp(x**2), (x, 0, 2)) - (sp.exp(4) - 1)) and vic(e**4 - 1, 53.6, .01)
for F, g in [((x - 1)*sp.exp(x), x*sp.exp(x)), (X*sp.log(X) - X, sp.log(X)), (sp.log(x**2 + 1)/2, x/(x**2 + 1)), (x*sp.sin(x) + sp.cos(x), x*sp.cos(x)),
             (p**X/sp.log(p), p**X), (sp.tan(x), 1 + sp.tan(x)**2)]:
    assert zero(D(F, X if F.has(X) else x) - g)
assert I(x - x**2, (x, 0, 1)) == R(1, 6) and I(100 + 60*t, (t, 0, 10)) == 4000
assert zero(I(sp.log(X), (X, 1, p)) - (p*sp.log(p) - p + 1))
assert .98 < sum(log(j) for j in range(1, 1001))/(1000*log(1000) - 999) < 1.02
assert I(3*x**2 - 2*x, (x, 1, 2)) == 4 and I(sp.sin(x), (x, 0, sp.pi)) == 2 and I(1/x, (x, 1, sp.E)) == 1
assert 2*I(x**3, (x, 0, 1)) == R(1, 2) and I(30 + 40*sp.sin(sp.pi*t)**2, (t, 0, 1)) == 50

# 19. Due variabili
f = x**2*y + 3*x*y**2 - 5*y
assert (D(f, x), D(f, y)) == (2*x*y + 3*y**2, x**2 + 6*x*y - 5)
assert (D(f, x).subs({x: 1, y: 2}), D(f, y).subs({x: 1, y: 2})) == (16, 8)
assert isclose(1.1**2 + 3*.9**2, 3.64) and vic(sqrt(40), 6.3, .03) and vic(sqrt(37), 6.08)
dati = [(0, 1), (1, 3), (2, 5)]
Er = sum((m*u + q - v)**2 for u, v in dati)/3
P = {m: 1, q: 1}
assert (Er.subs(P), D(Er, m).subs(P), D(Er, q).subs(P)) == (R(5, 3), R(-10, 3), -2)
assert sp.solve([D(Er, m), D(Er, q)]) == {m: 2, q: 1}
assert zero(D(sp.log(x**2 + y**2), x) - 2*x/(x**2 + y**2)) and D(sp.exp(x*y), y) == x*sp.exp(x*y)

# 20. Hessiana
def classifica(f):
    ris = {}
    for s in sp.solve([D(f, x), D(f, y)], [x, y], dict=True):
        if not all(v.is_real for v in s.values()):
            continue
        Hs = sp.hessian(f, (x, y)).subs(s); d = Hs.det()
        ris[(s[x], s[y])] = ("sella" if d < 0 else "?" if d == 0 else "min" if Hs[0, 0] > 0 else "max", f.subs(s))
    return ris
assert classifica(x**3 - 3*x + y**2) == {(1, 0): ("min", -2), (-1, 0): ("sella", 2)}
assert classifica(x**2 + x*y + y**2 - 3*x) == {(2, -1): ("min", -3)}
assert classifica(x**3 + y**3 - 3*x*y) == {(0, 0): ("sella", 0), (1, 1): ("min", -1)}
assert classifica(x**2 + y**2)[(0, 0)][0] == "min" and classifica(x**2 - y**2)[(0, 0)][0] == "sella"
dopo = Er.subs({m: 1 + R(1, 3), q: R(6, 5)})
assert vic(dopo, .514, 1e-3)
def discesa(eta, passi=200):
    u, v = -4.0, 2.0
    for _ in range(passi):
        u, v = u - eta*2*u, v - eta*6*v
    return u*u + 3*v*v
assert discesa(.33) < 1e-2 and discesa(.34) > 100
assert D((x**2 + (2 - x)**2), x, 2) > 0 and sp.solve(D(x**2 + (2 - x)**2)) == [1]
assert max((u*(12 - u)**2, u) for u in [j/100 for j in range(1201)]) == (256, 4)

# 21. Impropri e doppi
assert I(1/x**2, (x, 1, oo)) == 1 and I(1/x, (x, 1, oo)) == oo and I(1/x**3, (x, 1, oo)) == R(1, 2) and I(1/sp.sqrt(X), (X, 0, 1)) == 2
assert zero(I(lam*sp.exp(-lam*t), (t, 0, oo)) - 1) and zero(I(t*lam*sp.exp(-lam*t), (t, 0, oo)) - 1/lam) and vic(exp(-2), .135, 1e-3)
assert I(sp.exp(-x**2), (x, -oo, oo)) == sp.sqrt(sp.pi)
for v in (1, 5, 50, 500):
    Hn = sum(1/j for j in range(1, v + 1))
    assert log(v + 1) <= Hn <= 1 + log(v)
assert I(x + 2*y, (y, 0, 1), (x, 0, 2)) == 4 and I(x*y, (y, 0, x), (x, 0, 1)) == R(1, 8)
assert I(x/8, (x, 0, 4)) == 1 and I(x/8, (x, 0, 2)) == R(1, 4) and I(x**2*y, (x, 0, 3), (y, 0, 2)) == 18
assert I((4 - r**2)*r, (r, 0, 2))*2*sp.pi == 8*sp.pi and I(sp.exp(-r**2)*r, (r, 0, oo)) == R(1, 2)

print("Parte II: tutti i controlli superati")
