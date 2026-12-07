# Exact checks of combinatorial/algebraic steps (Fractions), plus exact sign-lemma check.
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb
import random
random.seed(1)

# Lemma incidences: sum_F Xbar_F^2 = q sum_F A_F when sum X_p = 0, and C(n-2,d-1) identity
ok = True
for n in range(3, 9):
    for d in range(2, n):
        X = [Fr(random.randint(-50, 50), random.randint(1, 20)) for _ in range(n)]
        m = sum(X)/n; X = [x-m for x in X]
        q = Fr(n-d, d*(n-1))
        S1 = sum((sum(X[p] for p in F)/d)**2 for F in combinations(range(n), d))
        S2 = sum(sum(X[p]**2 for p in F)/d for F in combinations(range(n), d))
        ok &= (S1 == q*S2)
        ok &= comb(n-1, d-1)-comb(n-2, d-2) == comb(n-2, d-1)
        ok &= Fr(comb(n-2, d-1)) == Fr(n-d, n-1)*comb(n-1, d-1)
print("incidences identity, n=3..8, all d in [2,n):", ok)

# Lemma incidences pointwise inequality: (1-q) delta^2 <= s^2 - A + Xbar^2/q whenever s^2 >= A+2 delta Xbar+delta^2
ok = True
for _ in range(20000):
    d = random.randint(2, 6); n = random.randint(d+1, 12); q = Fr(n-d, d*(n-1))
    A = Fr(random.randint(0, 100), 37); Xb = Fr(random.randint(-60, 60), 41)
    if Xb**2 > A: continue
    de = Fr(random.randint(-100, 100), 29)
    s2 = A+2*de*Xb+de**2 + Fr(random.randint(0, 10), 7)
    ok &= (1-q)*de**2 <= s2-A+Xb**2/q
print("incidences pointwise step:", ok)

# Lemma bang sign argument with exact rational unit vectors (Pythagorean triples), d=2
trip = [(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29),(1,0,1),(0,1,1)]
def unit():
    a,b,c = random.choice(trip)
    sa, sb = random.choice([1,-1]), random.choice([1,-1])
    if random.random()<0.5: a,b = b,a
    return (Fr(sa*a,c), Fr(sb*b,c))
ok = True; trials = 0
for _ in range(400):
    k = random.randint(1, 7)
    U = [unit() for _ in range(k)]; M = [Fr(random.randint(-20,20),10) for _ in range(k)]
    ep = Fr(random.randint(1, 30), 40)
    best = None
    for xi in product([1,-1], repeat=k):
        x = (ep*sum(xi[i]*U[i][0] for i in range(k)), ep*sum(xi[i]*U[i][1] for i in range(k)))
        f = x[0]**2+x[1]**2 - 2*ep*sum(xi[i]*M[i] for i in range(k))
        if best is None or f > best[0]: best = (f, xi, x)
    f, xi, x = best
    for l in range(k):
        ok &= xi[l]*(x[0]*U[l][0]+x[1]*U[l][1]-M[l]) >= ep
        # flip formula
        xi2 = list(xi); xi2[l] = -xi2[l]
        x2 = (ep*sum(xi2[i]*U[i][0] for i in range(k)), ep*sum(xi2[i]*U[i][1] for i in range(k)))
        f2 = x2[0]**2+x2[1]**2 - 2*ep*sum(xi2[i]*M[i] for i in range(k))
        ok &= (f2-f) == 4*ep*xi[l]*(M[l]-(x[0]*U[l][0]+x[1]*U[l][1]))+4*ep**2
    trials += 1
print("Bang sign lemma (maximiser property and flip formula), exact, trials", trials, ":", ok)

# Lemma two-caps endgame: Phi(1) > (1-e^2-2e^3)/(6e) for e in (0,1), and convexity Phi(1+m)+Phi(1-m) >= 2 Phi(1)
def Phi(a, e):
    s = Fr(0); j = 1
    while (2*j-1)*e < a:
        s += (a-(2*j-1)*e)**2; j += 1
    return s
ok = True; worst = None
for den in range(2, 200):
    for num in range(1, den):
        e = Fr(num, den)
        lhs = Phi(Fr(1), e); rhs = (1-e**2-2*e**3)/(6*e)
        ok &= lhs > rhs
        rat = lhs - rhs
        if worst is None or rat < worst[0]: worst = (rat, e)
print("Phi(1) > (1-e^2-2e^3)/(6e), all e=num/den, den<200:", ok, " min gap", float(worst[0]), "at e =", worst[1])
ok = True
for _ in range(3000):
    e = Fr(random.randint(1, 99), 100); m = Fr(random.randint(-100, 100), 100)
    ok &= Phi(1+m, e)+Phi(1-m, e) >= 2*Phi(Fr(1), e)
print("Phi(1+m)+Phi(1-m) >= 2Phi(1):", ok)
# (L)_+^2+(U)_+^2 <= 2(s^2+delta^2)
ok = True
for _ in range(20000):
    s = Fr(random.randint(0, 50), 17); de = Fr(random.randint(-80, 80), 23)
    L, U = s+de, s-de
    ok &= max(L, 0)**2+max(U, 0)**2 <= 2*(s**2+de**2)
print("(L)+^2+(U)+^2 <= 2(s^2+delta^2):", ok)
