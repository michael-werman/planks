# FLOATING POINT summary (not part of any proof): for each (d,n) with small K, the constant c(d,n)
# that the two-cap bound kappa - 1/kappa >= f(rho)/(2+theta) gives; and the K -> infinity limits.
from math import comb, sqrt
def f(r):
    s, j = 0.0, 1
    while (2*j-1)*r < 1: s += (1-(2*j-1)*r)**2; j += 1
    return r*s
def c_of(d, n):
    K = comb(n, d); A = 2 + (n-d)/(n*(d-1))
    lo, hi = 0.0, 1.0                     # largest c with A*gamma(c) <= inf_{rho<(1+c)/K} f
    for _ in range(30):
        c = (lo+hi)/2; r = (1+c)/K
        g = min(f(r*k/300) for k in range(1, 301))
        (lo, hi) = (c, hi) if A*((1+c)-1/(1+c)) <= g else (lo, c)
    return lo
for d in [2, 3, 4, 8, 11]:
    print(d, [(n, comb(n, d), round(1/c_of(d, n), 2)) for n in range(d+1, d+5)])
for d0 in [2, 3, 8, 11, 10**9]:
    g = (d0-1)/(6*(2*d0-1)); k = (g + sqrt(g*g+4))/2
    print(f"K->inf, d>={d0}: kappa_inf = {k:.6f}, c = 1/{1/(k-1):.3f}")
