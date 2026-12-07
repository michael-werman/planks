#!/usr/bin/env python3
"""Independent second check of the vertex lists of check_sixarc.py (written separately: sympy exact rationals, five free
coordinates t_0..t_4 with t_5 = 1 - t_0 - ... - t_4, rank test instead of pivoting). It recomputes the vertices of
the four regions and compares them with the vertex lists printed in check_sixarc.log.txt. It then recomputes every
sine product at every vertex with sympy and checks that it is >= 1/4 (sympy proves equality with a minimal
polynomial; strict inequalities are decided by sympy's is_positive, which uses its numerical evaluation). Exit status 0 iff all agree."""
import itertools, re, sys
import sympy as sp

R = sp.Rational
def unit(i): return [1 if j == i else 0 for j in range(6)]
def w(i): return [1 if (j - i) % 6 in (0, 1, 2) else 0 for j in range(6)]
def sub(a, b): return [x - y for x, y in zip(a, b)]
p, q, r = unit(0), unit(1), unit(2)
h = [2, -1, -1, -1, 1, 1]
base = [sub(w(0), w(i)) for i in range(1, 6)] + [unit(i) for i in range(6)] + [sub(p, r)]
regions = {'I': (base + [sub(q, p)], 1), 'II': (base + [sub(p, q), h], 0),
           'III': (base + [sub(p, q), sub(q, r), [-x for x in h]], 1),
           'IV': (base + [sub(r, q), [-x for x in h]], 2)}

def reduce5(c):  # c.t >= 0 with t_5 = 1 - sum -> (a in Q^5, const)
    return [R(c[i] - c[5]) for i in range(5)], R(c[5])

def verts(cons):
    L = [reduce5(c) for c in cons]
    out = set()
    for S in itertools.combinations(range(len(L)), 5):
        A = sp.Matrix([L[i][0] for i in S])
        if A.rank() < 5:
            continue
        s = A.LUsolve(sp.Matrix([-L[i][1] for i in S]))
        if all(sum(a[j] * s[j] for j in range(5)) + c >= 0 for a, c in L):
            out.add(tuple(list(s) + [1 - sum(s)]))
    return out

log = open(sys.argv[1] if len(sys.argv) > 1 else 'check_sixarc.log.txt').read()
blocks = re.split(r'^Region ', log, flags=re.M)[1:]
logged = {b.split(':')[0]: {tuple(R(x.strip()) for x in m.split(',')) for m in re.findall(r't = \(([^)]*)\)', b)}
          for b in blocks}
X = sp.Symbol('X')
ok = True
for name, (cons, k) in regions.items():
    V = verts(cons)
    same = V == logged.get(name)
    good = 0
    for t in V:
        T = lambda i: t[i % 6]
        hk = T(k) / 2
        for a, b in [(hk, hk + T(k + 1) + T(k + 2)), (hk, hk + T(k - 1) + T(k - 2)), (hk + T(k - 1), hk + T(k + 1))]:
            e = sp.sin(sp.pi * a) * sp.sin(sp.pi * b) - R(1, 4)
            if sp.minimal_polynomial(e, X) == X or e.is_positive:
                good += 1
            else:
                ok = False
                print('  FAIL at', t, a, b)
    ok &= same
    print(f'Region {name}: {len(V)} vertices, {"same as" if same else "DIFFERENT FROM"} the log; '
          f'{good}/{3 * len(V)} sine products >= 1/4')
print('INDEPENDENT CHECK PASSED' if ok else 'INDEPENDENT CHECK FAILED')
sys.exit(0 if ok else 1)
