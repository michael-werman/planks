# FLOATING POINT: region Omega0 (all |tau_j|<=pi/6), alpha,tau parametrisation as in lambda2_three/NOTES.md.
# WLOG tau_1 = max|tau| >= 0. Test: among triples centred at 6,1,2 the one with max (C)-slack passes (A),(B).
import numpy as np
P=np.pi
def R(t): return np.arccos(np.clip(0.5-np.sin(t),-1,1))
def ext(tau): return {1:tau[0],2:tau[1],3:tau[2],4:-tau[0],5:-tau[1],6:-tau[2]}
def idx(j): return (j-1)%6+1
def slacks(al,tau,c):
    T=ext(tau); A={1:al[0],2:al[1],3:al[2],4:al[0],5:al[1],6:al[2]}
    Rj=lambda j:R(T[idx(j)]); aj=lambda j:A[idx(j)]
    return (Rj(c-1)+Rj(c)-aj(c-1), Rj(c)+Rj(c+1)-aj(c), Rj(c-1)+Rj(c+1)-aj(c-1)-aj(c))
rng=np.random.default_rng(0); worst=(9,None); cnt=0; fails={}
while cnt<200000:
    al=rng.dirichlet(np.ones(3)*rng.choice([0.3,1,3]))*P
    tau=rng.uniform(-P/6,P/6,3)
    if rng.random()<0.3: tau=np.clip(np.round(tau/(P/6))*(P/6)+rng.normal(0,0.05,3),-P/6,P/6)
    T=ext(tau)
    if not all(abs(T[idx(j+1)]-T[j])<=[al[0],al[1],al[2]][(j-1)%3] for j in range(1,4)): continue
    # normalise: tau_1 = max |tau| >=0 via rotation/negation
    k=int(np.argmax(np.abs(tau)))
    # rotate so that index k becomes 1: shift indices by -k (6-cycle), alpha shifts too
    s=k  # shift
    tt=[T[idx(1+s)],T[idx(2+s)],T[idx(3+s)]]; aa=[al[(0+s)%3],al[(1+s)%3],al[(2+s)%3]]
    if tt[0]<0: tt=[-x for x in tt]
    cnt+=1
    cs={c:min(slacks(aa,tt,c)) for c in (6,1,2)}
    cC={c:slacks(aa,tt,c)[2] for c in (6,1,2)}
    cbest=max(cC,key=cC.get)
    v=cs[cbest]
    if v<worst[0]: worst=(v,aa,tt,cC,cs)
print('FLOATING POINT samples',cnt,'worst full slack of max-(C) triple among centres 6,1,2:',worst[0])
print('alpha(deg)',np.degrees(worst[1]),'tau(deg)',np.degrees(worst[2]),'C-slacks',worst[3],'full',worst[4])
