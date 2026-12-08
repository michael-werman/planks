import math, random
# (B) floating point: slab {|<x,u>-s|<=eps} in ball maps under y=Ax+b to plank around Phi(H) of relative width eps
random.seed(5); worst=0
for _ in range(2000):
    d=3; A=[[random.gauss(0,1) for _ in range(d)] for _ in range(d)]; b=[random.gauss(0,1) for _ in range(d)]
    u=[random.gauss(0,1) for _ in range(d)]; nu=math.sqrt(sum(x*x for x in u)); u=[x/nu for x in u]
    s=random.uniform(-.9,.9); eps=random.uniform(0,.5)
    # inverse transpose via numpy-free solve
    import fractions
    def inv(M):
        n=len(M); a=[row[:]+[1.0 if i==j else 0.0 for j in range(n)] for i,row in enumerate(M)]
        for i in range(n):
            pv=max(range(i,n),key=lambda r:abs(a[r][i])); a[i],a[pv]=a[pv],a[i]
            f=a[i][i]; a[i]=[x/f for x in a[i]]
            for r in range(n):
                if r!=i: g=a[r][i]; a[r]=[x-g*y for x,y in zip(a[r],a[i])]
        return [row[n:] for row in a]
    Ai=inv(A); g=[sum(Ai[j][i]*u[j] for j in range(d)) for i in range(d)]  # A^{-T}u
    ng=math.sqrt(sum(x*x for x in g)); up=[x/ng for x in g]
    # image of {<x,u>=c}: <y,g> = c + <b,g>
    eucl_halfwidth=eps/ng
    ATup=[sum(A[j][i]*up[j] for j in range(d)) for i in range(d)]
    widthC=2*math.sqrt(sum(x*x for x in ATup))
    worst=max(worst,abs(2*eucl_halfwidth/widthC-eps))
print("(B) floating point: max |relative width - eps| =",worst)
# (C) cubic: 1-e^2-2e^3>0 for e< root
lo,hi=0,1
for _ in range(60):
    m=(lo+hi)/2
    if 1-m*m-2*m**3>0: lo=m
    else: hi=m
print("(C) root of 1-e^2-2e^3:",lo)
# (C) B-random: floating point, log-scale, first d where (ii) n0^2<=N and (iii) mu d^2/delta <= n0-d+1 hold
def lbin(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
for d in [55,60,80,100,200,500,1000,10**4,10**5,10**6]:
    L=math.log(d); delta=1/L; n0=math.ceil(d**3*L**3); lb=lbin(n0,d)
    # largest N with exp(lb)/N >= (1+2delta)log(2N): solve logN + log((1+2delta)log(2N)) = lb
    lN=lb
    for _ in range(200): lN=lb-math.log((1+2*delta)*(math.log(2)+lN))
    mu=(1+2*delta)*(math.log(2)+lN)
    print(d, "n0^2<=N:", 2*math.log(n0)<=lN, " hyp2:", mu*d*d/delta<=n0-d+1, " mu/(d log d)=%.4f"%(mu/(d*L)),
          " sigma d! bound*2dlogd=%.4f"%((1-d*d/(2*n0))/mu*2*d*L))
