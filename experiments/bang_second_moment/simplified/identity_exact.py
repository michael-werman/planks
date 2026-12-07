"""Exact check (Fractions) of the counting identity used in the new incidence lemma.

For reals X_1..X_n with sum 0 and 2 <= d < n, over all d-subsets F:
  sum_F (mean_F X)^2 = q * sum_F (mean_F X^2),   q = (n-d)/(d(n-1)),
and 1/(1-q) = 1 + theta, theta = (n-d)/(n(d-1)).
"""
from fractions import Fraction as F
from itertools import combinations
import random

random.seed(1)
ok = True
for d in range(2, 6):
    for n in range(d + 1, d + 5):
        for _ in range(3):
            X = [F(random.randint(-50, 50), random.randint(1, 9)) for _ in range(n)]
            m = sum(X) / n
            X = [x - m for x in X]
            q = F(n - d, d * (n - 1))
            theta = F(n - d, n * (d - 1))
            S1 = sum((sum(X[i] for i in Fs) / d) ** 2 for Fs in combinations(range(n), d))
            S2 = sum(sum(X[i] ** 2 for i in Fs) / d for Fs in combinations(range(n), d))
            ok = ok and S1 == q * S2 and 1 / (1 - q) == 1 + theta
print("identity and 1/(1-q) = 1+theta:", ok)
raise SystemExit(0 if ok else 1)
