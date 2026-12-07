# FLOATING POINT exploration: smallest d where Prop B-random's parameters satisfy Lemma B-random's hypotheses.
import math
def lbinom(n,k): return k*math.log(n)+(-k*(k-1)/(2*n) if k>10**5 else sum(math.log1p(-i/n) for i in range(k)))-math.lgamma(k+1)
for d in [55,100,1000,10**4,10**5,10**6,10**8,10**12,10**20]:
    L=math.log(d); delta=1/L; n0=math.ceil(d**3*L**3); lC=lbinom(n0,d)
    # largest N with C/N >= (1+2δ)log(2N): solve logN = lC - log((1+2δ)log(2N)) by iteration
    lN=lC
    for _ in range(100): lN=lC-math.log((1+2*delta)*(math.log(2)+lN))
    mu=math.exp(lC-lN)
    h2=mu*d*d<=delta*(n0-d+1); h3=2*math.log(n0)<=lN
    print(d, "mu/(2 d log d)=%.3f"%(mu/(2*d*L)), "hyp2:",h2, "ratio mu d^2/(delta(n0-d+1))=%.3f"%(mu*d*d/(delta*(n0-d+1))), "hyp3:",h3)
