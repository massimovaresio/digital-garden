"""Ricontrolla calcoli, tavole di verità ed esercizi della parte I.

Uso: python3 books/matematica/verifiche/parte1.py   (non è pubblicato nel sito)
"""
from itertools import product, permutations, combinations
from math import comb, factorial, floor, log2, gcd, lcm, isqrt
import networkx as nx
import sympy as sp

x, a, b, r = sp.symbols("x a b r")
B = (True, False)
imp = lambda p, q: (not p) or q
equiv = lambda f, g, n: all(f(*v) == g(*v) for v in product(B, repeat=n))

# 1. Algebra
assert sp.factor(x**2 - 5*x + 6) == (x - 2)*(x - 3)
assert sp.simplify((x**2 - 9)/(x**2 - 6*x + 9) - (x + 3)/(x - 3)) == 0
assert set(sp.solve(2*x**2 - 5*x - 3)) == {3, sp.Rational(-1, 2)}
assert sp.expand((a - b)**3 - (a**3 - 3*a**2*b + 3*a*b**2 - b**3)) == 0
for s in (1, -1):
    assert sp.expand((a + s*b)*(a**2 - s*a*b + b**2) - (a**3 + s*b**3)) == 0
def confronti(n):  # caso peggiore della ricerca binaria
    return 0 if n == 0 else 1 + confronti(n // 2)
assert confronti(10**6) == 20 and confronti(1000) == 10
assert all(confronti(n) == n.bit_length() == floor(log2(n)) + 1 for n in range(1, 5000))
assert 6 + 4 == 10 and 4*6 + 16*4 == 88
assert 4**2.5 == 32
assert (16**2, 8*16*4, 1024**2, 8*1024*10) == (256, 512, 1048576, 81920)
assert round(1048576/81920) == 13
assert floor(-3.2) == -4

# 2. Insiemi
A, C = {1, 3, 4}, {0, 3, 4, 6}
bit = lambda s: format(sum(1 << i for i in s), "08b")
assert [bit(s) for s in (A, C, A | C, A & C, A - C)] == \
    ["00011010", "01011001", "01011011", "00011000", "00000010"]
assert 100 - (60 + 55 - 25) == 10 and 18 + 15 - (30 - 5) == 8
assert 0.1 + 0.2 != 0.3
for u in product(B, repeat=2):
    assert (u[0] and not (u[0] and not u[1])) == (u[0] and u[1])

# 3. Relazioni e funzioni
R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (2, 3)}
assert all((i, i) in R for i in (1, 2, 3))
assert not all((q, p) in R for p, q in R)
assert not all(p == q for p, q in R if (q, p) in R)
assert not all((p, s) in R for p, q in R for t, s in R if q == t)
f = list(product((0, 1), repeat=3))
assert len(f) == 8 and sum(set(g) == {0, 1} for g in f) == 6
div = [d for d in range(1, 13) if 12 % d == 0]
cop = {(p, q) for p in div for q in div if p < q and q % p == 0
       and not any(p < m < q and m % p == 0 and q % m == 0 for m in div)}
assert cop == {(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)}

# 4. Logica proposizionale
assert equiv(lambda p, q: imp(imp(p, q) and p, q), lambda p, q: True, 2)
assert equiv(lambda p, q: not (p and q), lambda p, q: not p or not q, 2)
assert equiv(lambda p, q, s: p or (q and s), lambda p, q, s: (p or q) and (p or s), 3)
assert equiv(lambda p, q, s: p and (q or s), lambda p, q, s: (p and q) or (p and s), 3)
assert equiv(lambda p, q: p and (p or q), lambda p, q: p, 2)
assert equiv(lambda p, q: not imp(p, q), lambda p, q: p and not q, 2)
assert equiv(imp, lambda p, q: imp(not q, not p), 2)
assert not equiv(imp, lambda p, q: imp(q, p), 2)
assert equiv(lambda p, q: p != q, lambda p, q: (p and not q) or (not p and q), 2)
assert equiv(lambda n, t: not (n or not t), lambda n, t: not n and t, 2)
assert equiv(lambda p, q: imp(p, q) and p and not q, lambda p, q: False, 2)
assert [v for v in product(B, repeat=2) if not imp(imp(*v), imp(v[1], v[0]))] == [(False, True)]
assert equiv(lambda p, q, s: p + q + s >= 2, lambda p, q, s: (p and q) or (p and s) or (q and s), 3)
assert equiv(lambda p, q: not (p and q), lambda p, q: imp(p, not q), 2)

# 5. Predicati
assert all(n*n >= n for n in range(-50, 50)) and not 0.25 >= 0.5
assert all([]) is True and all(any(v > 0 for v in q) for q in [[]]) is False

# 6. Dimostrazioni
assert all(sp.isprime(n*n + n + 41) for n in range(40)) and 40*40 + 40 + 41 == 41**2
for n in range(1, 40):
    assert sum(range(1, n + 1)) == n*(n + 1)//2 and sum(2*i - 1 for i in range(1, n + 1)) == n*n
    assert sum(3**i for i in range(n)) == (3**n - 1)//2 and 2**n > n
chiamate = 0
def potenza(a, n):
    global chiamate
    if n == 0:
        return 1
    chiamate += 1
    m = potenza(a, n // 2)
    return m*m if n % 2 == 0 else a*m*m
for n in range(1, 300):
    chiamate = 0
    assert potenza(3, n) == 3**n and chiamate == floor(log2(n)) + 1
T = [0]
for _ in range(10):
    T.append(2*T[-1] + 1)
assert T[:5] == [0, 1, 3, 7, 15] and all(t == 2**i - 1 for i, t in enumerate(T))
assert round((2**64 - 1)/(3600*24*365.25)/1e9) == 585
M = {1: 1}
for k in range(1, 8):
    M[2**k] = 2*M[2**(k - 1)] + 2**k
assert all(v == n*log2(n) + n for n, v in M.items()) and (M[2], M[4], M[8]) == (4, 12, 32)

# 7. Combinatoria
assert (36**8, 26**8, 36**8 - 26**8) == (2821109907456, 208827064576, 2612282842880)
assert round(36**4/1e6, 1) == 1.7
assert len({p for p in permutations("ANNA")}) == 6
assert sum(sum(v) == 5 for v in product(range(6), repeat=3)) == comb(7, 2) == 21
assert factorial(10)//factorial(7) == 720 and comb(10, 3) == 120
assert sum(any(k % d == 0 for d in (2, 3, 5)) for k in range(1, 101)) == 74
assert (100//6, 100//10, 100//15, 100//30) == (16, 10, 6, 3)
assert round(factorial(20)/1e9/(3600*24*365.25)) == 77
assert 2**32 == 4294967296 and 22**4*1000 == 234256000
assert comb(8, 3) == 56 and 56*3 == 168 and comb(7, 2) == 21
assert sum(format(k, "b").count("1") >= 2 for k in range(256)) == 247
assert comb(10, 2) == 45 and -(-1001//100) == 11
assert sum(2**k for k in range(8)) == 2**8 - 1

# 8. Numeri
assert (17 % 5, -17 % 5) == (2, 3) and sp.factorint(360) == {2: 3, 3: 2, 5: 1}
assert len(list(sp.primerange(1, 101))) == 25 and isqrt(97) == 9
assert gcd(252, 198) == 18 == 4*252 - 5*198 and gcd(1071, 462) == 21
assert lcm(4, 6) == 4*6//gcd(4, 6)
assert pow(7, 13, 11) == 2 == 7**3 % 11 and [pow(7, k, 11) for k in (2, 4, 8)] == [5, 3, 9]
assert pow(3, -1, 40) == 27 and pow(9, 3, 55) == 14 and pow(14, 27, 55) == 9
assert all(pow(pow(m, 3, 55), 27, 55) == m for m in range(55))
assert int("1101", 2) == 13 and 0b10101111 == 0xAF == 175 and -1 % 256 == 255
assert format(200, "b") == "11001000" and format(200, "X") == "C8"
assert 1000 % 7 == 6 and 27 % 24 == 3
assert [k for k in range(12) if 5*k % 12 == 3] == [3] and not [k for k in range(12) if 4*k % 12 == 3]
assert pow(7, -1, 20) == 3 and pow(2, 7, 33) == 29 and pow(29, 3, 33) == 2
assert [k for k in range(1, 12) if len({k*j % 12 for j in range(12)}) == 12] == [1, 5, 7, 11]
assert sp.totient(55) == 40

# 9. Grafi
G = nx.Graph(["AB", "AC", "BC", "CD"])
assert [G.degree(v) for v in "ABCD"] == [2, 2, 3, 1] and comb(100, 2) == 4950
assert nx.to_numpy_array(G, nodelist="ABCD").astype(int).tolist() == \
    [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
W = nx.Graph()
W.add_weighted_edges_from([("A", "B", 4), ("A", "C", 1), ("B", "C", 2), ("B", "D", 5), ("C", "D", 8), ("D", "E", 3)])
assert nx.single_source_dijkstra_path_length(W, "A") == {"A": 0, "C": 1, "B": 3, "D": 8, "E": 11}
mst = nx.minimum_spanning_tree(W)
assert mst.size("weight") == 11 and {frozenset(e) for e in mst.edges} == {frozenset(e) for e in ("AC", "BC", "DE", "BD")}
assert not nx.is_graphical([3, 3, 2, 2, 1]) and nx.is_graphical([4, 1, 1, 1, 1])
assert [n for n in range(3, 10) if nx.is_eulerian(nx.complete_graph(n))] == [3, 5, 7, 9]
D = nx.DiGraph(["ac", "bc", "cd", "be", "ed"])
ordini = list(nx.all_topological_sorts(D))
assert list("abced") in ordini and list("beacd") in ordini
D.add_edge("d", "b")
assert not nx.is_directed_acyclic_graph(D)
E = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
minimo = min(k for k in range(1, 6) if any(all(c[u-1] != c[v-1] for u, v in E) for c in product(range(k), repeat=5)))
giorno = {1: "A", 4: "A", 2: "B", 5: "B", 3: "C"}
assert minimo == 3 and all(giorno[u] != giorno[v] for u, v in E)

print("Parte I: tutti i controlli superati")
