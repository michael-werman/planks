# FLOATING POINT: the case analysis of the hand proof, tested directly on Proposition P's domain
# (alpha_i>=0, sum pi, tau in [-pi/2,pi/2]^3, (V)), with samples concentrated on boundaries and on the
# three equality configurations.
import numpy as np, sys
from check_proof import ext, select, bc_triple, tri_slacks, P
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
N=int(sys.argv[2]) if len(sys.argv)>2 else 300000
log={'sum':[],'Sig':[],'A2':[],'B2':[]}; bad=0; n=0; worst=9; cases={}
specials=[np.array([P/6,-P/6,P/6]),np.zeros(3),np.array([P/2,P/3,P/6])]  # inscribed eq., centre, (some) boundary pts
while n<N:
    m=rng.integers(4)
    al=rng.dirichlet(np.ones(3)*rng.choice([0.2,1,5]))*P
    if m==0: tau=rng.uniform(-P/2,P/2,3)
    elif m==1: tau=np.clip(np.round(rng.uniform(-3,3,3))*P/6+rng.normal(0,10**rng.uniform(-6,-1),3),-P/2,P/2)
    elif m==2: tau=specials[rng.integers(3)]+rng.normal(0,10**rng.uniform(-6,-1),3); al=np.abs(P/3+rng.normal(0,10**rng.uniform(-6,-1),3)); al=al/al.sum()*P
    else:
        tau=rng.uniform(-P/2,P/2,3); al=np.array([abs(tau[1]-tau[0]),abs(tau[2]-tau[1]),abs(tau[0]+tau[2])]); 
        if al.sum()>P: continue
        al=al+rng.dirichlet(np.ones(3))*(P-al.sum())
    T=ext(tau)
    if not all(abs(T[(j+1)%6]-T[j])<=al[j%3]+1e-12 for j in range(6)) or np.any(np.abs(tau)>P/2): continue
    n+=1
    nal,ntau,k,c,case=select(al,tau,log)
    if isinstance(c,tuple): c=bc_triple(nal,ntau,c[1])
    cases[case]=cases.get(case,0)+1
    sl=tri_slacks(nal,ntau,c)
    if sl is None or min(sl)<-1e-9: bad+=1; print('FAIL',case,al,tau,sl)
    else: worst=min(worst,min(sl))
print('FLOATING POINT check on %d (alpha,tau) samples: failures %d, min slack %.3e'%(N,bad,worst)); print(cases)
print('min A2 claim %.4f, min B2 claim %.4f, min Sigma %.3e'%(min(log['A2']),min(log['B2']),min(log['Sig'])))
