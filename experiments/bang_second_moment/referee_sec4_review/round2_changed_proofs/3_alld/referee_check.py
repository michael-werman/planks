from fractions import Fraction as Fr
from math import comb
def f(x): return x-1/x
def g(x): return 1-x**2-2*x**3
# main claim c=46/45
c=Fr(46,45); r=c/3
print("r",r, r==Fr(46,135), "g(r)",g(r), g(r)==Fr(1980043,2460375))
print("LHS",f(c), f(c)==Fr(91,2070), "RHS",g(r)/18, g(r)/18==Fr(1980043,44286750))
print("91*44286750",91*44286750,"1980043*2070",1980043*2070, f(c)<g(r)/18)
print("K>=3 check: min C(n,d) n>d>=2:", min(comb(n,d) for d in range(2,30) for n in range(d+1,60)))
# 1/44
c=Fr(45,44); r=c/3
print("1/44: LHS",f(c),"RHS",g(r)/18, "contradiction?",f(c)<g(r)/18, float(f(c)),float(g(r)/18))
# crude-bound threshold by bisection (exact comparisons)
def contra(c,K,th): return f(c) < g(c/K)/(6*(2+th))
lo,hi=Fr(1),Fr(2)
for _ in range(60):
    m=(lo+hi)/2
    if contra(m,3,Fr(1)): lo=m
    else: hi=m
print("crude threshold c* ~",float(lo), "1/(c*-1)~",float(1/(lo-1)))
# exact theta,K threshold per (d,n)
def thr(d,n):
    K=comb(n,d); th=Fr(n-d,n*(d-1)); lo,hi=Fr(1),Fr(2)
    for _ in range(40):
        m=(lo+hi)/2
        if contra(m,K,th): lo=m
        else: hi=m
    return float(lo)
for d in [2,3,4,5]:
    print(d,[ (n,round(thr(d,n),6)) for n in [d+1,d+2,d+3,d+5,2*d+2,20,100,1000]])
print("n=100 by d:",[(d,round(thr(d,100),6)) for d in [2,3,5,10,30,50,70,90,99]])
print("--- monotonicity scan (floating point output of exact bisection)")
for d in [2,3,6]:
    vals=[thr(d,n) for n in range(d+1,d+40)]
    inc=[n for n,(a,b) in zip(range(d+1,d+40),zip(vals,vals[1:])) if b>a]
    print("d",d,"n where thr(n+1)>thr(n):",inc)
n=40; vals=[thr(d,n) for d in range(2,n)]
print("n=40, d where thr(d+1)<thr(d):",[d for d,(a,b) in zip(range(2,n),zip(vals,vals[1:])) if b<a])
print("min over grid", min(thr(d,n) for d in range(2,12) for n in range(d+1,200)))
