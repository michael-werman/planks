# EXACT checks (Python ints / Fractions); pi enclosed by rationals 333/106 < pi < 355/113
from fractions import Fraction as F
from math import comb, factorial, isqrt
from itertools import combinations
PI_LO, PI_HI = F(333,106), F(355,113)
# 1. n^d >= n/(n-1) d! C(n,d) and n*pi^2 <= 24 C(n,d)^2 for n>d>=2
bad=[]
for d in range(2,9):
    for n in range(d+1,60):
        K=comb(n,d)
        if not (F(n**d) >= F(n,n-1)*factorial(d)*K): bad.append(('a',d,n))
        if not (n*PI_HI**2 <= 24*n*n <= 24*K*K): bad.append(('b',d,n))
        # lower bound n^d * (x - x^3/6), x=pi/(2K), vs pi/2 d!  (monotone in pi? check at both ends)
        for p in (PI_LO,PI_HI):
            x=p/(2*K); lhs=n**d*(x-x**3/6)
            if lhs < p/2*factorial(d): bad.append(('c',d,n,float(lhs/(p/2*factorial(d)))))
print('intro inequality chain failures:',bad)
# 2. regular simplex antipode: 1-1/d >= 2/d (d>=3), 2/d > pi/(2(d+1))
print('simplex:',all(F(1)-F(1,d)>=F(2,d) and F(2,d)>PI_HI/(2*(d+1)) for d in range(3,200)))
# 3. sigma_d >= 1/(d+1)^(d-1) from p_d(d+1)>=d+1: check p_d(d+1)=d+1 via Z_{d+1}
for d in range(2,8):
    n=d+1; S={sum(c)%n for c in combinations(range(n),d)}
    assert len(S)==n
# Prop B-blowup(a) n<=p_d(n): Z_n itself is a basis for small n>d
fails=[(d,n) for d in range(2,6) for n in range(d+1,13) if len({sum(c)%n for c in combinations(range(n),d)})!=n]
print('Z_n is restricted d-basis failures:',fails)
# 4. Haanpaa seed and p2(5) example
A=[0,1,12,15,22,29,32,43,44,48,50,52]
print('seed (12,56):',len(A)==12 and {(a+b)%56 for a,b in combinations(A,2)}==set(range(56)), F(56,144))
print('{0,1,2,4,7} covers Z9:',{(a+b)%9 for a,b in combinations([0,1,2,4,7],2)}==set(range(9)))
print('{0,1,2,4} covers Z6:',{(a+b)%6 for a,b in combinations([0,1,2,4],2)}==set(range(6)))
# p2(5)<=9: brute force no 5-subset of Z10 covers
print('p2(5)=9 (no 5-subset of Z_10):',not any({(a+b)%10 for a,b in combinations(S,2)}==set(range(10)) for S in combinations(range(10),5)))
# 5. kappa_d: kappa - 1/kappa = (d-1)/(6(2d-1)); kappa_2 = (1+sqrt1297)/36, limit (1+sqrt577)/24
for d in (2,):
    c=F(d-1,6*(2*d-1)); # kappa^2 - c kappa -1 =0 -> kappa=(c+sqrt(c^2+4))/2
    print('d=2 disc*1296:', (c*c+4)*1296)  # should be 1297*... check
c=F(1,12); print('limit disc*576:',(c*c+4)*576)
print('46/45 < kappa_2 ? ', F(46,45)**2 < F(1297+1+2*36*1,1296) )  # rough; float below
print('23/135 =',F(46,45)/6)
