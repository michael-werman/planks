# Exact (Fraction) bisection: best constant x with K*eps >= x from Lemma second-moment using exact K, theta, for (d,n)=(2,4).
from fractions import Fraction as Fr
K, th = 6, Fr(1, 2)
def contra(x):  # True if K*eps = x (and all smaller) contradicts the lemma
    e = x / K
    return x - 1/x <= (1 - e**2 - 2*e**3) / (6*(2+th))
lo, hi = Fr(1), Fr(2)
for _ in range(50):
    mid = (lo+hi)/2
    if contra(mid): lo = mid
    else: hi = mid
print('K*lambda_2(4) >=', float(lo), ' lambda_2(4) >=', float(lo/K))
assert contra(Fr(10325, 10000)) and Fr(10325, 10000)/6 > Fr(172, 1000)
print('exact: K*eps<1.0325 is contradicted, so lambda_2(4) >= 0.172 (via exact theta=1/2, K=6)')
