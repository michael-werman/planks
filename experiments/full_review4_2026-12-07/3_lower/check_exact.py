# Exact checks for packet 3_lower (Fractions / sympy rationals). Run: python3 -I -B check_exact.py
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import random
import sympy as sp

ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# --- Lemma bang: flip identity f(xi with xi_l flipped) - f(xi) = 4e xi_l (m_l - <x,u_l>) + 4 e^2
e, xl = sp.symbols('e xl')
k, d = 3, 2
U = [sp.Matrix(sp.symbols(f'u{i}_0:{d}')) for i in range(k)]
M = sp.symbols('m0:%d' % k)
xi = sp.symbols('s0:%d' % k)
def f(xs):
    x = sum((e*xs[i]*U[i] for i in range(k)), sp.zeros(d, 1))
    return (x.T*x)[0] - 2*e*sum(xs[i]*M[i] for i in range(k)), x
f0, x0 = f(xi)
for l in range(k):
    xs = list(xi); xs[l] = -xi[l]
    f1, _ = f(xs)
    diff = sp.expand(f1 - f0 - (4*e*xi[l]*(M[l] - (x0.T*U[l])[0]) + 4*e**2))
    # use xi_l^2 = 1, |u_l|^2 = 1
    diff = diff.subs({xi[l]**2: 1})
    diff = sp.expand(diff.subs(U[l][0]**2, 1 - U[l][1]**2))
    chk(f'bang flip identity l={l}', sp.simplify(diff.subs({s**2: 1 for s in xi})) == 0)

# --- localisation algebra: |y'-c|^2 = |y|^2 - <y,u>^2 and |v - a u|^2 = 1 - a^2 (random exact unit vectors via rational param)
def ratunit(t):
    t = Fr(t); return (1 - t*t) / (1 + t*t), 2*t / (1 + t*t)
random.seed(1)
good = True
for _ in range(200):
    u = ratunit(Fr(random.randint(-50, 50), random.randint(1, 50)))
    v = ratunit(Fr(random.randint(-50, 50), random.randint(1, 50)))
    y = (Fr(random.randint(-9, 9), 13), Fr(random.randint(-9, 9), 13))
    m = Fr(random.randint(-20, 20), 21)
    yu = y[0]*u[0] + y[1]*u[1]
    yp = (y[0] - (yu - m)*u[0], y[1] - (yu - m)*u[1])
    c = (m*u[0], m*u[1])
    lhs = (yp[0]-c[0])**2 + (yp[1]-c[1])**2
    a = u[0]*v[0] + u[1]*v[1]
    good &= lhs == y[0]**2 + y[1]**2 - yu**2
    good &= (v[0]-a*u[0])**2 + (v[1]-a*u[1])**2 == 1 - a*a
    good &= ((yp[0]-c[0])*u[0] + (yp[1]-c[1])*u[1]) == 0
chk('localisation identities (200 exact random cases)', good)

# --- Lemma two-caps: Phi(1) > (1-e^2-2e^3)/(6e) for eps in (0,1), exact grid; also J bounds
good = True
for den in range(2, 120):
    for num in range(1, den):
        ep = Fr(num, den)
        J = 0
        while (2*(J+1)-1)*ep < 1: J += 1
        good &= J >= 1 and 1 - ep <= 2*J*ep < 1 + ep
        Phi = sum((1 - (2*j-1)*ep)**2 for j in range(1, J+1))
        good &= Phi > (1 - ep**2 - 2*ep**3) / (6*ep)
        # integral identity chain: (1-e^3)/3 <= 2e Phi + (2/3) J e^3
        good &= Fr(1, 3)*(1 - ep**3) <= 2*ep*Phi + Fr(2, 3)*J*ep**3
chk('two-caps: Phi(1) > (1-e^2-2e^3)/(6e) on rational grid', good)
# tightness ratio (how close): min over grid of Phi/(bound) for small eps
r = min((sum((1-(2*j-1)*Fr(1,N))**2 for j in range(1,(N+1)//2+1 if N%2==0 else (N+1)//2+1) if (2*j-1)*Fr(1,N)<1)) /
        ((1-Fr(1,N)**2-2*Fr(1,N)**3)/(6*Fr(1,N))) for N in range(2,200))
print('   min Phi/bound at eps=1/N, N<200:', float(r))

# --- Lemma incidences: for X with sum 0 and arbitrary delta_F, sum delta^2 <= (1+theta) sum_F (1/d) sum_{p in F}(X_p+delta_F)^2
good = True
for (n, d) in [(3, 2), (4, 2), (5, 2), (4, 3), (5, 3), (6, 4), (7, 3)]:
    th = Fr(n-d, n*(d-1)); q = Fr(n-d, d*(n-1))
    good &= 1/(1-q) == 1 + th and 0 < q < 1
    good &= comb(n-1, d-1) - (comb(n-2, d-2) if d >= 2 else 0) == comb(n-2, d-1)
    good &= Fr(comb(n-2, d-1)) == Fr(n-d, n-1)*comb(n-1, d-1)
    for _ in range(40):
        X = [Fr(random.randint(-30, 30), 7) for _ in range(n)]
        mu = sum(X)/n; X = [x - mu for x in X]
        Fs = list(combinations(range(n), d))
        # sum_F Xbar_F^2 = q sum_F A_F
        sXb = sum((sum(X[p] for p in F)/d)**2 for F in Fs)
        sA = sum(sum(X[p]**2 for p in F)/d for F in Fs)
        good &= sXb == q*sA
        dl = {F: Fr(random.randint(-30, 30), 11) for F in Fs}
        lhs = sum(dl[F]**2 for F in Fs)
        rhs = (1+th)*sum(sum((X[p]+dl[F])**2 for p in F)/d for F in Fs)
        good &= lhs <= rhs
        # extremal choice: delta_F = -Xbar_F/q (equality case of AM-GM) -- check still <=
        dl2 = {F: -(sum(X[p] for p in F)/d)/q for F in Fs}
        lhs2 = sum(dl2[F]**2 for F in Fs)
        rhs2 = (1+th)*sum(sum((X[p]+dl2[F])**2 for p in F)/d for F in Fs)
        good &= lhs2 <= rhs2
chk('incidences inequality + identities (exact random)', good)

# --- Prop alld arithmetic
r = Fr(46, 135)
chk('46/45-45/46 = 91/2070', Fr(46, 45) - Fr(45, 46) == Fr(91, 2070))
chk('1-r^2-2r^3 = 1980043/2460375', 1 - r**2 - 2*r**3 == Fr(1980043, 2460375))
chk('/18 = 1980043/44286750', (1 - r**2 - 2*r**3)/18 == Fr(1980043, 44286750))
chk('91/2070 < 1980043/44286750', Fr(91, 2070) < Fr(1980043, 44286750))
chk('91*44286750 < 1980043*2070', 91*44286750 < 1980043*2070)
# 1/44 fails
r44 = Fr(45, 44)/3
chk('1/44 version: comparison fails (no contradiction)', Fr(45, 44) - Fr(44, 45) >= (1 - r44**2 - 2*r44**3)/18)
print('   1/44: LHS', float(Fr(45,44)-Fr(44,45)), 'RHS', float((1-r44**2-2*r44**3)/18))
# largest c with 1+c working (bisection, exact rationals)
lo, hi = Fr(1, 45), Fr(1, 44)
for _ in range(40):
    c = (lo+hi)/2; x = 1+c; rr = x/3
    if x - 1/x < (1 - rr**2 - 2*rr**3)/18: lo = c
    else: hi = c
print('   threshold c* in (1/c): ', float(1/hi), float(1/lo))
chk('Remark square: Main Thm (a) gives 23/135 for K=6', Fr(46, 45)/6 == Fr(23, 135) and Fr(23, 135) > Fr(170, 1000))

# --- Corollary constants
g2 = Fr(1, 18)
chk('kappa_2 formula: x=(1+sqrt1297)/36 solves x-1/x=1/18', sp.simplify(((1+sp.sqrt(1297))/36) - 1/((1+sp.sqrt(1297))/36) - sp.Rational(1, 18)) == 0)
chk('kappa_inf formula: (1+sqrt577)/24 solves x-1/x=1/12', sp.simplify(((1+sp.sqrt(577))/24) - 1/((1+sp.sqrt(577))/24) - sp.Rational(1, 12)) == 0)
chk('g_d=(d-1)/(6(2d-1)) increasing, <1/12, g_2=1/18', all(Fr(d-1, 6*(2*d-1)) < Fr(d, 6*(2*d+1)) < Fr(1, 12) for d in range(2, 500)) and Fr(1, 6*3) == g2)
chk('1/g = 6(2+1/(d-1))', all(Fr(6*(2*d-1), d-1) == 6*(2+Fr(1, d-1)) for d in range(2, 100)))
chk('1-4/K^2-16/K^3 > 0 for K>=4', all(1 - Fr(4, K*K) - Fr(16, K**3) > 0 for K in range(4, 1000)))
chk('x-1/x at 2 = 3/2 > 1/12', Fr(2) - Fr(1, 2) == Fr(3, 2) > Fr(1, 12))
chk('K>=4 unless (2,3)', all((comb(n, d) >= 4) == ((d, n) != (2, 3)) for d in range(2, 9) for n in range(d+1, 20)))
# check that with exact theta and K the second-moment bound is consistent with Cor for small cases: x_K vs kappa
# --- Remark square (sympy exact)
s2 = sp.sqrt(2)
h = 1/sp.sqrt(10+4*s2)
chk('(4+(2+sqrt2)^2) h^2 = 1', sp.simplify((4+(2+s2)**2)*h**2) == 1)
# h < 0.2528  <=> 10+4sqrt2 > 1/0.2528^2
chk('h < 0.2528', sp.Rational(2528, 10000)**2*(10+4*s2) > 1 and (sp.Rational(2528,10000)**2*(10+4*s2) - 1).is_positive)
sinpi12 = (sp.sqrt(6)-sp.sqrt(2))/4
chk('sin(pi/12) = (sqrt6-sqrt2)/4', sp.simplify(sp.sin(sp.pi/12) - sinpi12) == 0)
chk('0.2588 < sin(pi/12)', (sinpi12 - sp.Rational(2588, 10000)).is_positive)
chk('h < 1/sqrt2 (so min at (0,1) is h)', (1/s2 - h).is_positive and (1 - 2*h).is_positive)
print('   h =', sp.N(h, 12), ' 16h =', sp.N(16*h, 8), ' 16 sin(pi/12) =', sp.N(16*sinpi12, 8))
# distances from (0,1) to six lines x1=+-h, x2=+-h, x2=+-x1
pt = (0, 1)
dists = [abs(pt[0]-h), abs(pt[0]+h), abs(pt[1]-h), abs(pt[1]+h), abs(pt[1]-pt[0])/s2, abs(pt[1]+pt[0])/s2]
chk('distances at (0,1) = h,h,1-h,1+h,1/sqrt2,1/sqrt2', [sp.simplify(a-b) for a, b in zip(dists, [h, h, 1-h, 1+h, 1/s2, 1/s2])] == [0]*6)

# --- Prop nearcentral identities
x = sp.symbols('x', positive=True)
chk('cos(2 arcsin sqrt e) = 1-2e', sp.simplify(sp.cos(2*sp.asin(sp.sqrt(x))) - (1-2*x)) == 0)
# --- Corollary barrier: -(1-c/2) < 1-3c/2 for c<1
c = sp.symbols('c')
chk('1-3c/2 + (1-c/2) = 2(1-c) > 0 for c<1', sp.expand(1 - sp.Rational(3, 2)*c + 1 - c/2 - 2*(1-c)) == 0)
# --- binom(a,d) <= a^d/d!
chk('binom(a,d) <= a^d/d!', all(comb(a, d)*sp.factorial(d) <= a**d for a in range(0, 60) for d in range(2, 8)))
chk('n^d >= d! binom(n,d)', all(n**d >= sp.factorial(d)*comb(n, d) for n in range(2, 60) for d in range(2, 8) if n > d))
print('ALL PASS' if ok else 'SOME FAIL')
