"""Ricontrolla calcoli ed esercizi della parte V (calcolo numerico).

Uso: python3 books/matematica/verifiche/parte5.py   (non è pubblicato nel sito)
"""
from decimal import Decimal, getcontext
from math import acos, cos, e, erf, exp, expm1, isclose, log, pi, sin, sqrt
import numpy as np
import scipy.linalg as sl
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import BarycentricInterpolator, CubicSpline
from scipy.optimize import brentq

vic = lambda a, b, tol=6e-3: abs(float(a) - b) < tol
getcontext().prec = 50

# 45. Virgola mobile
assert repr(.1 + .2) == "0.30000000000000004" and .1 + .2 != .3 and .5 + .25 == .75
for t, p, mx in ((np.float16, 11, 65504), (np.float32, 24, 3.4e38), (np.float64, 53, 1.797e308)):
    assert np.finfo(t).eps == 2.**(1 - p), (t, "eps")
    assert isclose(float(np.finfo(t).max), mx, rel_tol=2e-3), (t, "max")
assert float(2**53 + 1) == 2**53 and (1e16 + 1) - 1e16 == 0 and float("nan") != float("nan")
v = Decimal(10)**12; esatto = (v + 1).sqrt() - v.sqrt()
dir_, buona = sqrt(1e12 + 1) - sqrt(1e12), 1/(sqrt(1e12 + 1) + sqrt(1e12))
assert str(dir_).startswith("5.00003807") and f"{esatto:.14e}" == "4.99999999999875e-7" and abs(Decimal(buona)/esatto - 1) < 1e-15
assert 1e-6 < abs(Decimal(dir_)/esatto - 1) < 1e-5
h = np.logspace(-16, 0, 161)
av = abs((np.sin(1 + h) - np.sin(1))/h - cos(1)); ce = abs((np.sin(1 + h) - np.sin(1 - h))/(2*h) - cos(1))
lis = lambda z: np.convolve(np.log10(z + 1e-17), np.ones(9)/9, "same")
assert -9 < np.log10(h[lis(av)[5:-5].argmin() + 5]) < -7 and -7 < np.log10(h[lis(ce)[5:-5].argmin() + 5]) < -4.5
assert 1 - cos(1e-8) == 0 and isclose(2*sin(5e-9)**2, 5e-17)
x = 0
for _ in range(10): x += .1
assert repr(x) == "0.9999999999999999"

# 46. Zeri
f, d = lambda x: x**3 - x - 2, lambda x: 3*x**2 - 1
xs = [1.5]
for _ in range(3): xs.append(xs[-1] - f(xs[-1])/d(xs[-1]))
r = brentq(f, 1, 2, xtol=1e-15)
assert [round(z, 7) for z in xs[1:]] == [1.5217391, 1.5213798, 1.5213797] and f"{r:.10f}" == "1.5213797068"
assert f(1.5) == -.125 and d(1.5) == 5.75 and vic(1/np.log10(2), 3.3, .03)
n = lambda x: x - (x**3 - 2*x + 2)/(3*x*x - 2); assert n(0) == 1 and n(1) == 0
x = .5
for _ in range(100): x = cos(x)
assert vic(x, .739, 1e-3) and vic((1 + sqrt(5))/2, 1.62)
a = .5*(2 + 5/2); b = .5*(a + 5/a); assert a == 2.25 and vic(b, 2.23611, 5e-6) and vic(sqrt(5), 2.23607, 5e-6)
assert 10/2**13 > 1e-3 > 10/2**14

# 47. Fattorizzazioni
A = np.array([[2, 1, 1], [4, 3, 3], [8, 7, 9.]]); L = np.array([[1, 0, 0], [2, 1, 0], [4, 3, 1.]]); U = np.array([[2, 1, 1], [0, 1, 1], [0, 0, 2.]])
assert np.array_equal(L @ U, A) and np.allclose(sl.solve_triangular(L, [4, 10, 24], lower=True), [4, 2, 2]) and np.allclose(np.linalg.solve(A, [4, 10, 24]), 1) and np.isclose(np.linalg.det(A), 4)
assert vic(2/3*1e9/1e8, 6.7, .04) and vic((2/3*1e9 + 100*2e6)/1e8, 8.7, .1) and vic(100*2/3*1e9/1e10, 6.7, .04)
m = 1/1e-20; u22, y2 = 1 - m, 2 - m*1; x2 = y2/u22; x1 = (1 - x2)/1e-20; assert (x1, x2) == (0, 1)
P = np.array([[1e-20, 1], [1, 1]]); assert np.allclose(np.linalg.solve(P, [1, 2]), 1) and np.linalg.cond(P) < 3
assert np.allclose(np.linalg.cholesky(np.array([[4, 2], [2, 5.]])), [[2, 0], [1, 2]])
A, Q, Rr = np.array([[3, 1], [4, 2.]]), np.array([[.6, -.8], [.8, .6]]), np.array([[5, 2.2], [0, .4]])
assert np.allclose(Q @ Rr, A) and np.allclose(Q.T @ Q, np.eye(2)) and np.allclose(Q.T @ [5, 8], [9.4, .8]) and np.allclose(np.linalg.solve(A, [5, 8]), [1, 2])
rng = np.random.default_rng(0); B = rng.normal(size=(30, 4)); c = rng.normal(size=30); q, s = np.linalg.qr(B)
assert np.allclose(sl.solve_triangular(s, q.T @ c), np.linalg.lstsq(B, c, rcond=None)[0]) and np.isclose(np.linalg.cond(B.T @ B), np.linalg.cond(B)**2)
S = B.T @ B; T = S.copy()
for _ in range(500): q, s = np.linalg.qr(T); T = s @ q
assert np.allclose(np.sort(np.diag(T)), np.linalg.eigvalsh(S))
J, G = [(0., 0.)], [(0., 0.)]
for _ in range(3):
    a, b = J[-1]; J.append(((6 - b)/4, (7 - a)/3)); a, b = G[-1]; a = (6 - b)/4; G.append((a, (7 - a)/3))
assert np.allclose(J[1:], [(1.5, 2.3333), (.9167, 1.8333), (1.0417, 2.0278)], atol=6e-5) and np.allclose(G[1:], [(1.5, 1.8333), (1.0417, 1.9861), (1.0035, 1.9988)], atol=6e-5)
assert np.allclose(np.array([[1, 0], [2, 1]]) @ [[3, 1], [0, 3]], [[3, 1], [6, 5]]) and np.allclose(np.linalg.solve([[3, 1], [6, 5]], [5, 16]), [1, 2])
assert np.allclose(np.linalg.eigvalsh([[1, 2], [2, 1]]), [-1, 3]) and 1e12*8 == 8e12

# 48. Interpolazione e integrazione
p = lambda x: 1 + 3.5*x - 1.5*x*x; assert [p(z) for z in (0, 1, 2)] == [1, 3, 2]
R = lambda x: 1/(1 + 25*x*x); g = np.linspace(-1, 1, 2001); err = lambda t, I: abs(I(t, R(t))(g) - R(g)).max()
assert err(np.linspace(-1, 1, 15), BarycentricInterpolator) > err(np.linspace(-1, 1, 11), BarycentricInterpolator) > 1
assert err(np.linspace(-1, 1, 11), CubicSpline) < .03 and err(np.cos((2*np.arange(15) + 1)*pi/30), BarycentricInterpolator) < .1
def trap(f, a, b, n): y = f(np.linspace(a, b, n + 1)); return (b - a)/n*(y.sum() - (y[0] + y[-1])/2)
def simp(f, a, b, n): y = f(np.linspace(a, b, n + 1)); return (b - a)/n/3*(y[0] + y[-1] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum())
w = lambda x: np.exp(-x**2); V = quad(w, 0, 1)[0]; et, es = abs(trap(w, 0, 1, 4) - V), abs(simp(w, 0, 1, 4) - V)
assert vic(V, .746824, 5e-7) and vic(trap(w, 0, 1, 4), .74298, 6e-6) and vic(simp(w, 0, 1, 4), .74686, 6e-6) and 115 < et/es < 128, et/es
assert np.allclose(w(np.linspace(0, 1, 5)), [1, .93941, .77880, .56978, .36788], atol=6e-6)
assert vic(abs(trap(w, 0, 1, 40) - V)/abs(trap(w, 0, 1, 80) - V), 4, .01) and vic(abs(simp(w, 0, 1, 20) - V)/abs(simp(w, 0, 1, 40) - V), 16, .2)
assert isclose(simp(lambda x: x**3, 0, 2, 2), 4)

# 49. Equazioni differenziali
def eulero(f, y, h, passi):
    valori = [y]
    for n in range(passi):
        y = y + h * f(n * h, y)
        valori.append(y)
    return valori
D = lambda t, y: -y
for h, n, val, er in ((.5, 2, .25, .118), (.1, 10, .3487, .019), (.01, 100, .3660, .0018)):
    z = eulero(D, 1., h, n)[-1]; assert vic(z, val, 6e-5) and vic(abs(z - 1/e), er, 6e-4)
def rk4(f, y, h):
    a = f(0, y); b = f(h/2, y + h/2*a); c = f(h/2, y + h/2*b); d = f(h, y + h*c); return y + h/6*(a + 2*b + 2*c + d)
assert isclose(rk4(D, 1., 1.), .375) and abs(.375 - 1/e) < abs(.9**10 - 1/e)
def ek(n):
    y = 1.
    for _ in range(n): y = rk4(D, y, 1/n)
    return abs(y - 1/e)
assert vic(ek(20)/ek(40), 16, 1)
assert abs(1 - 2*.95) < 1 < abs(1 - 2*1.1) and vic(log(4)/.1, 13.9, .05) and vic(log(2)/.05, 13.9, .05) and isclose(20 + 60*exp(-log(4)), 35)
assert eulero(lambda t, y: 2*t, 1., .5, 2) == [1, 1, 1.5]
s = solve_ivp(lambda t, y: y*(1 - y), (0, 5), [.1], rtol=1e-9, atol=1e-11); assert vic(s.y[0, -1], 1/(1 + 9*exp(-5)), 1e-6)

print("Parte V: tutti i controlli superati")
