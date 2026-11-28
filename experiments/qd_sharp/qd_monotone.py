# FLOATING POINT exploration (not a proof): q_d * sqrt(d-2) for 4 <= d <= 2000, with
# q_d = min_{0<=m<=1} (1/3+m^2)/Lambda_d(m), Lambda_d(m) = A_d + (1+m)^2 (C_d-1) + 4(1+m)(d-3)/(d-1),
# C_d = sqrt(pi) Gamma((d-1)/2)/Gamma((d-2)/2). Minimisation by golden-section search on [0,1] (unimodal in practice).
from mpmath import mp, mpf, sqrt, pi, loggamma, exp
mp.dps = 30
def C(d): return sqrt(pi)*exp(loggamma(mpf(d-1)/2)-loggamma(mpf(d-2)/2))
def q(d):
    A = mpf(3*d-1)/(d-1); c = C(d); e = mpf(d-3)/(d-1)
    f = lambda m: (mpf(1)/3+m*m)/(A+(1+m)**2*(c-1)+4*(1+m)*e)
    a, b = mpf(0), mpf(1); g = (sqrt(5)-1)/2
    for _ in range(80):
        x1, x2 = b-g*(b-a), a+g*(b-a)
        if f(x1) < f(x2): b = x2
        else: a = x1
    return f((a+b)/2)
prev = None; mono = True
vals = {}
for d in range(4, 2001):
    v = q(d)*sqrt(d-2); vals[d] = v
    if prev is not None and v <= prev: mono = False; print('not increasing at', d)
    prev = v
print('q_4 sqrt2 =', mp.nstr(vals[4], 6), ' q_2000 sqrt1998 =', mp.nstr(vals[2000], 6), ' increasing on 4..2000:', mono)
print('limit 1/(2 sqrt(2 pi)) =', mp.nstr(1/(2*sqrt(2*pi)), 6))
