# FLOAT: threshold c for criterion at individual (d,n)
from math import comb
def f(r):
    s=0;k=1
    while k*r<1: s+=(1-k*r)**2;k+=2
    return r*s
def m(r): return (1-r*r-2*r**3)/6 if r<=0.2 else min(59/375,f(r))
def thr(d,n):
    K=comb(n,d); th=(n-d)/(n*(d-1)); lo,hi=0,0.2
    for _ in range(80):
        c=(lo+hi)/2; k=1+c
        if (2+th)*(k-1/k)<=m((1+c)/K): lo=c
        else: hi=c
    return 1/lo
for d,n in [(2,3),(2,4),(2,5),(2,6),(2,10),(2,77),(11,12),(11,13),(3,4),(3,27)]:
    print(d,n,comb(n,d),round(thr(d,n),3))
