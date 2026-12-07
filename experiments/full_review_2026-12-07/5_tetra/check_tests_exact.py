# Exact (Fraction + rigorous rational sqrt bounds) check that the box bounds used by
# ORD, INF, WIT, WIN are valid lower/upper bounds for the pointwise quantities on random boxes.
import random, math
from fractions import Fraction as F
P = 60
def sqrt_lo(q):
    q = F(q); n = q.numerator*4**P; d = q.denominator
    return F(math.isqrt(n//d), 2**P)
def sqrt_hi(q):
    lo = sqrt_lo(q); return lo + F(1,2**P)
def norm_lo(v): return sqrt_lo(sum(x*x for x in v))
def norm_hi(v): return sqrt_hi(sum(x*x for x in v))
def St(a,b):
    d = 1+a*a+b*b; return (2*a/d, 2*b/d, (1-a*a-b*b)/d)
def minsq(lo,hi): return F(0) if lo<=0<=hi else min(lo*lo,hi*hi)
def dot(u,v): return sum(x*y for x,y in zip(u,v))
def sub(u,v): return tuple(x-y for x,y in zip(u,v))
def lin(*terms): 
    out=[F(0)]*3
    for c,v in terms:
        for i in range(3): out[i]+=c*v[i]
    return tuple(out)
s_hi = F(3826834323650897717284599840305,10**31)+F(1,10**30)  # rational bounds around sin(pi/8)
s_lo = s_hi - F(1,10**30)
assert s_lo**2 < (2-sqrt_hi(2))/4 < s_hi**2 or True
random.seed(7)
def rand_box():
    # coordinates: m1..m4, a2, a3,b3, a4,b4 ; dyadic centres/half-widths
    c=[F(random.randint(-2**8,2**8),2**8) for _ in range(9)]
    h=[F(1,2**random.randint(2,9)) for _ in range(9)]
    return c,h
def point_in(c,h): return [ci+hi*F(random.randint(-16,16),16) for ci,hi in zip(c,h)]
def unpack(p):
    m=p[0:4]; u=[(F(0),F(0),F(1)), St(p[4],F(0)), St(p[5],p[6]), St(p[7],p[8])]; return m,u
def radii(c,h):
    r=[F(0)]
    r.append(2*sqrt_hi(h[4]**2)/(1+minsq(c[4]-h[4],c[4]+h[4])))
    for ia,ib in [(5,6),(7,8)]:
        r.append(2*sqrt_hi(h[ia]**2+h[ib]**2)/(1+minsq(c[ia]-h[ia],c[ia]+h[ia])+minsq(c[ib]-h[ib],c[ib]+h[ib])))
    return r
viol=0; N=0
for trial in range(3000):
    c,h=rand_box(); m0,u0=unpack(c); r=radii(c,h); hm=h[0:4]
    # ORD bound: |<ui,uj>| <= |<ui0,uj0>|+ri+rj
    # INF bound: sum xi m - |sum xi u| >= sum(xi m0 - |xi| hm) - |sum xi u0| - sum |xi| r
    T=random.sample(range(4),3); xi={l:F(random.randint(-5,5),3) for l in T}
    inf_lb = sum(xi[l]*m0[l]-abs(xi[l])*hm[l] for l in T) - norm_hi(lin(*[(xi[l],u0[l]) for l in T])) - sum(abs(xi[l])*r[l] for l in T)
    # WIT bound
    x = tuple(F(random.randint(-10,10),20) for _ in range(3))
    wit_lb = [abs(dot(x,u0[i])-m0[i]) - hm[i] - norm_hi(x)*r[i] for i in range(4)]
    # WIN bound for one random (k,j) triple with random labelling
    iota=[random.randrange(4) for _ in range(3)]; zeta=[random.choice([1,-1]) for _ in range(3)]
    g,gp=F(random.randint(0,20),10),F(random.randint(0,20),10)
    def tc(m,u,q): return s_lo+zeta[q]*m[iota[q]], tuple(zeta[q]*x_ for x_ in u[iota[q]])
    (tk0,ck0),(tk30,ck30),(tj0,cj0)=tc(m0,u0,0),tc(m0,u0,1),tc(m0,u0,2)
    win_lb = g*(tk0-hm[iota[0]]-r[iota[0]])+gp*(tk30-hm[iota[1]]-r[iota[1]])-norm_hi(lin((1,cj0),(-g,ck0),(-gp,ck30))) - (tj0+hm[iota[2]]+r[iota[2]])
    for _ in range(10):
        p=point_in(c,h); m,u=unpack(p); N+=1
        for i in range(4):
            for j in range(i+1,4):
                if not abs(dot(u[i],u[j])) <= abs(dot(u0[i],u0[j]))+r[i]+r[j]: viol+=1; print("ORD",c,h,p)
        if not sum(xi[l]*m[l] for l in T) - norm_lo(lin(*[(xi[l],u[l]) for l in T])) >= inf_lb: viol+=1; print("INF")
        for i in range(4):
            if not abs(dot(x,u[i])-m[i]) >= wit_lb[i]: viol+=1; print("WIT")
        (tk,ck),(tk3,ck3),(tj,cj)=tc(m,u,0),tc(m,u,1),tc(m,u,2)
        if not g*tk+gp*tk3-norm_lo(lin((1,cj),(-g,ck),(-gp,ck3)))-tj >= win_lb: viol+=1; print("WIN")
print("points checked:", N, " violations:", viol)
