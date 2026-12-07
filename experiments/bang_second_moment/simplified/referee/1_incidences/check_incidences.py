# Exact-arithmetic checks for Lemma lem:incidences and the localisation paragraph.
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import random
random.seed(1)

# 1. constants: q in (0,1), 1/(1-q) = 1+theta = d(n-1)/(n(d-1)), binomial identities
for d in range(2, 12):
    for n in range(d+1, 60):
        q = Fr(n-d, d*(n-1)); th = Fr(n-d, n*(d-1))
        assert 0 < q < 1
        assert 1/(1-q) == 1+th == Fr(d*(n-1), n*(d-1))
        assert comb(n-1,d-1) - comb(n-2,d-2) == comb(n-2,d-1) == Fr(n-d,n-1)*comb(n-1,d-1)
print("constants/binomials OK")

# 2. counting identity sum_F Xbar_F^2 = q sum_F A_F, exact, for X with sum 0
def rX(n):
    X = [Fr(random.randint(-50,50), random.randint(1,9)) for _ in range(n)]
    m = sum(X)/n
    return [x-m for x in X]
for d in range(2, 6):
    for n in range(d+1, d+6):
        q = Fr(n-d, d*(n-1))
        for _ in range(5):
            X = rX(n)
            Fs = list(combinations(range(n), d))
            SX = sum((sum(X[p] for p in F)/d)**2 for F in Fs)
            SA = sum(sum(X[p]**2 for p in F)/d for F in Fs)
            assert SX == q*SA, (n,d)
            assert SA == Fr(comb(n-1,d-1),d)*sum(x*x for x in X)
print("counting identity OK")

# 3. the abstract inequality: X_p sum 0, arbitrary delta_F, s_F^2 := (1/d) sum (X_p+delta_F)^2 (extremal case)
#    => sum delta^2 <= (1+theta) sum s^2. Also test near-extremal choice delta_F = -Xbar_F/q... (worst case)
worst = Fr(0)
for d in range(2, 6):
    for n in range(d+1, d+5):
        q = Fr(n-d, d*(n-1)); th = Fr(n-d, n*(d-1))
        Fs = list(combinations(range(n), d))
        for trial in range(20):
            X = rX(n)
            if trial % 2:
                dl = {F: -sum(X[p] for p in F)/d/q for F in Fs}   # equality case of AM-GM
            else:
                dl = {F: Fr(random.randint(-50,50),7) for F in Fs}
            S = sum(sum((X[p]+dl[F])**2 for p in F)/d for F in Fs)
            Dd = sum(v*v for v in dl.values())
            assert Dd <= (1+th)*S
            if S: worst = max(worst, Dd/S/(1+th))
print("inequality OK; max ratio / (1+theta) =", worst)
