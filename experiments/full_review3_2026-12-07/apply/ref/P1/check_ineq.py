# Exact (Fraction) checks of the inequality n^d sin(pi/(2K)) >= (pi/2) d!, K=binom(n,d), d>=2, n>d.
# pi enclosed by rationals; sin bounded below by x - x^3/6 (valid x>=0), increasing on [0,sqrt2].
from fractions import Fraction as F
from math import comb, factorial
PI_LO=F(314159265358979323846,10**20); PI_HI=F(314159265358979323847,10**20)
bad_chain=[]; bad_full=[]; tight=[]
for d in range(2,9):
    assert F(d**d) > PI_HI/2*factorial(d)          # n=d case vacuous: d^d*rho>=d^d > (pi/2)d!
    for n in range(d+1, 400 if d<=3 else 60):
        K=comb(n,d)
        # step 1: n^d >= n/(n-1) d! K
        if not F(n**d) >= F(n,n-1)*factorial(d)*K: bad_chain.append(('s1',d,n))
        # step 2: K>=n
        if K<n: bad_chain.append(('s2',d,n))
        # closing step: n pi^2 <= 24 K^2
        if not n*PI_HI**2 <= 24*K*K: bad_chain.append(('s3',d,n))
        # full inequality, rigorous lower bound
        x=PI_LO/(2*K); lhs=F(n**d)*(x-x**3/6); rhs=PI_HI/2*factorial(d)
        if not lhs>=rhs: bad_full.append((d,n))
        if d==2 and n in (3,4,10,100,399): tight.append((n,float(lhs/rhs)))
print('chain failures:',bad_chain); print('full failures:',bad_full)
print('d=2 ratios lhs/rhs (exact Fractions, printed as float):',tight)
