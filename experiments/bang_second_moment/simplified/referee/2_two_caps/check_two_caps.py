from fractions import Fraction as Fr
import random, math
# exact: Phi(1) vs bound, integral identity, J bounds
def Phi(alpha, e):
    s=Fr(0); j=1
    while (2*j-1)*e < alpha:
        s += (alpha-(2*j-1)*e)**2; j+=1
    return s
bad=0
eps_list=[Fr(1,k) for k in range(2,60)]+[Fr(p,q) for q in range(2,40) for p in range(1,q)]+[Fr(999,1000),Fr(1,1000),Fr(1,3)+Fr(1,10**9),Fr(1,3)-Fr(1,10**9)]
for e in eps_list:
    J=max(j for j in range(1,10**5) if (2*j-1)*e<1) if e>Fr(1,2000) else None
    if J is None: continue
    assert 1-e <= 2*J*e < 1+e
    P=Phi(Fr(1),e)
    tiles=sum(2*e*(1-(2*j-1)*e)**2+Fr(2,3)*e**3 for j in range(1,J+1))
    # exact integral of (1-x)^2 over [0,2Je]
    X=2*J*e; integ=(1-(1-X)**3)/3
    assert tiles==integ
    assert Fr(1,3)*(1-e**3) <= integ
    bound=(1-e**2-2*e**3)/(6*e)
    if not P>bound: bad+=1; print("FAIL",e)
    # convexity midpoint for m0 grid
    for m in [Fr(k,7) for k in range(-7,8)]:
        assert Phi(1+m,e)+Phi(1-m,e) >= 2*P
print("exact checks done, failures:",bad,"cases",len(eps_list))
# tightness ratio (float, exploration)
for e in [0.5,0.3,0.1,0.01,0.001]:
    ef=Fr(e).limit_denominator(10**6); print(e, float(Phi(Fr(1),ef)), float((1-ef**2-2*ef**3)/(6*ef)))
# float exploration: localisation inequality
random.seed(1)
worst=-1
for _ in range(200000):
    d=random.choice([2,3,4])
    def unit():
        x=[random.gauss(0,1) for _ in range(d)]; n=math.sqrt(sum(t*t for t in x)); return [t/n for t in x]
    u=unit(); v=unit(); m=random.uniform(-1.2,1.2)
    a=sum(p*q for p,q in zip(u,v))
    if a<0: u=[-t for t in u]; m=-m; a=-a
    s=math.sqrt(max(0,1-a*a)); tau=m*a
    y=unit(); r=random.random()**(1/d); y=[r*t for t in y]
    dist=abs(sum(p*q for p,q in zip(y,u))-m)
    ty=sum(p*q for p,q in zip(y,v))
    worst=max(worst,abs(ty-tau)-(s+dist))
print("max of |t(y)-tau|-(s+dist(y,H)) over float samples:",worst)
