"""Ricontrolla calcoli ed esercizi della parte IV (probabilità e statistica).

Uso: python3 books/matematica/verifiche/parte4.py   (non è pubblicato nel sito)
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, exp, log, log2, pi, prod, sqrt
import numpy as np
import sympy as sp
from scipy import stats

vic = lambda a, b, tol=6e-3: abs(float(a) - b) < tol
x, y, lam = sp.symbols("x y lambda", positive=True)
I = sp.integrate
rng = np.random.default_rng(0)

# 32. Probabilità
due = list(product(range(1, 7), repeat=2))
assert Q(sum(a + b == 7 for a, b in due), 36) == Q(1, 6) and sum(a + b == 2 for a, b in due) == 1
assert (comb(16, 3), comb(20, 3)) == (560, 1140) and vic(560/1140, .49)
comple = lambda k: 1 - prod((365 - i)/365 for i in range(k))
assert comple(22) < .5 < comple(23) and vic(comple(23), .51) and comple(50) > .97
assert vic(sqrt(2*log(2)), 1.2, .03) and Q(5040, 10**4) == Q(504, 1000) and vic(1 - (5/6)**4, .518, 1e-3)

# 33. Bayes
bay = lambda pr, a, b: pr*a/(pr*a + (1 - pr)*b)
assert vic(95/1085, .088, 5e-4) and vic(bay(.01, .95, .10), 95/1085, 1e-9) and vic(bay(95/1085, .95, .10), .48, 5e-3)
assert vic(bay(.4, .5, .05), .87) and vic(bay(.4, .5*.1, .05*.3), .69)
assert Q(4*3, 40*39) == Q(1, 130) and vic(.7*.01 + .3*.04, .019, 1e-9) and vic(.012/.019, .63)
assert Q(sum(p != s for p, s in product(range(3), repeat=2)), 9) == Q(2, 3)

# 34. Variabili aleatorie
D = range(1, 7)
assert Q(sum(D), 6) == Q(7, 2) and Q(sum(d*d for d in D), 6) - Q(49, 4) == Q(35, 12) and vic(sqrt(35/12), 1.71)
assert vic(100*.99**100, 36.6, .05) and vic(1/9, .11) and vic(2*stats.norm.sf(3), .003, 5e-4)
assert vic(.1*15 - 2, -.5) and vic(sqrt(.1*225 - 1.5**2), 4.5)
assert I(2*x*x, (x, 0, 1)) == sp.Rational(2, 3) and I(2*x**3, (x, 0, 1)) - sp.Rational(4, 9) == sp.Rational(1, 18)
assert vic(sum(1/i for i in range(1, 10**6 + 1)), 14.4, .01)
assert I(x*sp.exp(-x), (x, 0, sp.oo)) == 1

# 35. Distribuzioni
for d, m, v in [(stats.binom(20, .3), 6, 4.2), (stats.geom(.25), 4, 12), (stats.poisson(3), 3, 3), (stats.uniform(2, 6), 5, 3), (stats.expon(scale=1/3), 1/3, 1/9)]:
    assert vic(d.mean(), m, 1e-9) and vic(d.var(), v, 1e-9)
assert vic(.98**10, .817, 1e-3) and vic(10*.02*.98**9, .167, 1e-3) and vic(stats.binom.cdf(1, 10, .02), .984, 1e-3)
assert vic(exp(-3), .05) and vic(stats.poisson.sf(5, 3), .084, 1e-3) and vic(stats.norm.sf(2), .023, 5e-4)
assert [round(1 - 2*stats.norm.sf(k), 3) for k in (1, 2, 3)] == [.683, .954, .997]
assert vic(1 - .75**8, .90) and vic(exp(-1), .37) and vic(stats.norm.ppf(.975, 50, 10), 69.6, .01)

# 36. Due variabili
T = np.array([[.54, .06], [.32, .08]]); pX, pY = T.sum(1), T.sum(0)
cov = T[1, 1] - pX[1]*pY[1]
assert np.allclose(pX, [.6, .4]) and np.allclose(pY, [.86, .14]) and vic(cov, .024, 1e-9) and vic(cov/sqrt(.4*.6*.14*.86), .14)
assert I(x + y, (y, 0, 1)) == x + sp.Rational(1, 2) and sp.simplify(I(x + y, (y, 0, 1 - x)) - (1 - x**2)/2) == 0
assert I((1 - x**2)/2, (x, 0, 1)) == sp.Rational(1, 3) and I(x + y, (x, 0, 1), (y, 0, 1)) == 1
assert np.allclose(np.outer([.5, .5], [.6, .4]), [[.3, .2], [.3, .2]]) and 4 + 9 + 2*(-.5*2*3) == 7

# 37. Grandi numeri
assert 80/10 == 8 and (6/.5)**2 == 144 and sqrt(400/4) == 10
assert vic(stats.binom.sf(5, 10, .5), .38) and .1/sqrt(.25/1000) > 6

# 38. Descrittiva
d = np.array([10, 12, 14, 14, 15, 18, 95.]); q1, q3 = np.percentile(d, [25, 75])
assert d.sum() == 178 and vic(d.mean(), 25.4, .05) and np.median(d) == 14 == np.median(d[:-1]) and vic(d[:-1].mean(), 13.8, .05)
assert (q1, q3, q3 + 1.5*(q3 - q1), q1 - 1.5*(q3 - q1)) == (13, 16.5, 21.75, 7.75)
assert vic(d.std(ddof=1), 30.8, .05) and vic(d[:-1].std(ddof=1), 2.7, .06)
X, Y = np.array([1, 2, 3, 4, 5.]), np.array([2, 4, 5, 4, 5.])
assert vic(np.corrcoef(X, Y)[0, 1], 6/sqrt(60), 1e-9) and vic(6/sqrt(60), .77)
assert 18 + 48 == 66 and 64 + 8 == 72 and 18/20 > 64/80 and 48/80 > 8/20
assert vic(np.var([3, 5, 7, 8, 10], ddof=1), 7.3, 1e-9)

# 39. Verosimiglianza
P = sp.symbols("P", positive=True)
assert sp.solve(sp.diff(7*sp.log(P) + 3*sp.log(1 - P), P)) == [sp.Rational(7, 10)]
assert sp.solve(sp.diff(4*sp.log(lam) - 4*lam, lam)) == [1] and np.isclose(np.mean([.5, 1.2, .3, 2]), 1)
z = rng.normal(0, 1, (200_000, 5))
assert vic(z.var(axis=1).mean(), 4/5, .01) and vic(z.var(axis=1, ddof=1).mean(), 1, .01)
assert vic(-log(.9), .11) and vic(-log(.01), 4.6, .01) and vic(-.9*log2(.9) - .1*log2(.1), .47)
assert vic(stats.beta.mean(8, 4), 8/12, 1e-9) and stats.beta.mean(4, 1) == .8 and vic(91/102, .89)
b = lambda k, n: I(P**k*(1 - P)**(n - k), (P, 0, 1))
assert sp.simplify(b(8, 11)/b(7, 10)) == sp.Rational(2, 3)

# 40. Intervalli e test
m = np.array([52, 48, 50, 55, 47, 51, 49, 56.]); se = m.std(ddof=1)/sqrt(8); ts = stats.t.ppf(.975, 7)
assert m.mean() == 51 and ((m - 51)**2).sum() == 72 and vic(se, 1.13) and vic(ts, 2.365, 1e-3)
assert vic(51 - ts*se, 48.3, .05) and vic(51 + ts*se, 53.7, .05)
r = stats.ttest_1samp(m, 48); assert vic(r.statistic, 2.65) and vic(r.pvalue, .033, 1e-3)
pc = 450/4000; s = sqrt(pc*(1 - pc)*2/2000); zz = .025/s
assert vic(s, .01, 1e-4) and vic(zz, 2.5) and vic(2*stats.norm.sf(zz), .012, 5e-4)
assert vic(1.96*sqrt(.1*.9/2000 + .125*.875/2000), .020, 5e-4) and vic(1.96*sqrt(.25/1000), .031, 1e-3)
c2, pv, gl, att = stats.chi2_contingency([[200, 1800], [250, 1750]], correction=False)
assert vic(c2, 6.26) and vic(c2, zz**2, 1e-9) and gl == 1 and np.allclose(att, [[225, 1775]]*2)
assert vic(1 - .95**20, .64) and 14_500 < 16*.105*.895/.01**2 < 15_500 and vic(2*(1.96 + .8416)**2, 16, .35)
assert vic(1.96*.02, .039, 5e-4)

# 41. ANOVA e regressione
g = [[10, 12, 11], [14, 15, 16], [11, 13, 12]]; F = stats.f_oneway(*g); gm = np.mean(g)
assert vic(F.statistic, 13, 1e-9) and vic(F.pvalue, .007, 6e-4) and vic(3*((np.mean(g, 1) - gm)**2).sum(), 26, 1e-9)
assert vic(stats.f_oneway(*g[:2]).statistic, stats.ttest_ind(*g[:2]).statistic**2, 1e-9)
L = stats.linregress(X, Y)
assert vic(L.slope, .6, 1e-9) and vic(L.intercept, 2.2, 1e-9) and vic(L.rvalue**2, .6, 1e-9) and vic(((Y - .6*X - 2.2)**2).sum(), 2.4, 1e-9)
assert vic(L.stderr, .28) and vic(L.slope/L.stderr, 2.1, .03) and vic(L.pvalue, .12)
assert vic(stats.f.sf(2.5, 3, 20), .09) and vic(exp(.7), 2.01) and vic(exp(.7)/(1 + exp(.7)), .67)

# 42. Simulazione
assert vic(4*sqrt(pi/4*(1 - pi/4)), 1.64) and 1.642/1000 < .002 and vic((1 - 1/60)**60, .37)
u = rng.random(1_000_000); assert vic((-np.log(1 - u)/3).mean(), 1/3) and vic(np.exp(-u*u).mean(), .747, 2e-3)
def jack(d, f):
    n = len(d); t = np.array([f(np.delete(d, i)) for i in range(n)])
    return t, (n - 1)*(t.mean() - f(d)), sqrt((n - 1)/n*((t - t.mean())**2).sum())
d = np.array([2, 4, 9.])
t, dist, _ = jack(d, np.var); assert np.allclose(t, [6.25, 12.25, 1]) and np.isclose(dist, -13/3) and np.isclose(d.var() - dist, 13) and np.isclose(d.var(ddof=1), 13)
t, _, es = jack(d, np.mean); assert np.allclose(t, [6.5, 5.5, 3]) and np.isclose(es, sqrt(13/3)) and vic(es, 2.08)
v = [10, 12, 11, 14, 15, 16]
assert sum(abs(sum(c)/3 - (sum(v) - sum(c))/3) >= 4 for c in combinations(v, 3)) == 2 and comb(6, 3) == 20
assert vic(sqrt(.16/10_000), .004, 1e-9) and vic(.16/.001**2, 160_000, 1e-3)

# 43. Catene di Markov
M = np.array([[.9, .5, .6], [.08, .3, 0], [.02, .2, .4]]); pi_ = np.array([70, 8, 5])/83
assert np.allclose(M.sum(0), 1) and np.allclose(M @ pi_, pi_) and vic((M @ M)[0, 0], .862, 1e-9)
assert np.allclose(np.linalg.matrix_power(M, 60)[:, 2], pi_)
W = np.array([[.8, .4], [.2, .6]]); assert vic((W @ W)[0, 0], .72, 1e-9) and np.allclose(W @ [2/3, 1/3], [2/3, 1/3])
def metropolis(log_f, x, passi, ampiezza, rng):
    campione = []
    for _ in range(passi):
        nuovo = x + rng.normal(0, ampiezza)
        if np.log(1 - rng.random()) < log_f(nuovo) - log_f(x):
            x = nuovo
        campione.append(x)
    return np.array(campione)
c = metropolis(lambda v: -(v - 3)**2/8, 0., 60_000, 4., rng)[1000:]
assert vic(c.mean(), 3, .12) and vic(c.std(), 2, .1)

print("Parte IV: tutti i controlli superati")
