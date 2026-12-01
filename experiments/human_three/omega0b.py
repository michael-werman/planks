# FLOATING POINT: Omega0 (|tau|<=pi/6), normalised tau_1=a=max|tau|>=0, b=tau_2, c=tau_3.
# Test simple rules choosing among triples centred 1, 2, 6.
import numpy as np
P=np.pi
def R(t): return np.arccos(np.clip(0.5-np.sin(t),-1,1))
def tri(al,a,b,c):
    a1,a2,a3=al
    full={1:min(R(-c)+R(a)-a3, R(a)+R(b)-a1, R(-c)+R(b)-a3-a1),
          2:min(R(a)+R(b)-a1, R(b)+R(c)-a2, R(a)+R(c)-a1-a2),
          6:min(R(-b)+R(-c)-a2, R(-c)+R(a)-a3, R(-b)+R(a)-a2-a3)}
    S={1:R(b)+R(-c)+a2-P, 2:R(c)+R(a)+a3-P, 6:R(-b)+R(a)+a1-P}
    return full,S
def sample(rng):
    while True:
        al=rng.dirichlet(np.ones(3)*rng.choice([0.3,1,3]))*P
        t=rng.uniform(-P/6,P/6,3)
        if rng.random()<0.4: t=np.clip(np.round(t/(P/12))*(P/12)+rng.normal(0,0.03,3),-P/6,P/6)
        k=int(np.argmax(np.abs(t)))
        T=[t[0],t[1],t[2],-t[0],-t[1],-t[2]]; A=[al[0],al[1],al[2]]*2
        tt=[T[k],T[k+1],T[k+2]]; aa=[A[k],A[k+1],A[k+2]]
        if tt[0]<0: tt=[-x for x in tt]; 
        a,b,c=tt
        if abs(b-a)<=aa[0] and abs(c-b)<=aa[1] and abs(c+a)<=aa[2]: return aa,a,b,c
rules={'maxS':lambda S,a,b,c: 1 if S[1]>=0 else (2 if S[2]>=S[6] else 6),
       'sign b+c':lambda S,a,b,c: 1 if S[1]>=0 else (2 if b+c>=0 else 6),
       'sign b-c... |b|<|c|':lambda S,a,b,c: 1 if S[1]>=0 else (2 if abs(b)<=abs(c) else 6),
       'oracle':None}
rng=np.random.default_rng(1); data=[sample(rng) for _ in range(150000)]
for name,r in rules.items():
    worst=(9,None)
    for aa,a,b,c in data:
        full,S=tri(aa,a,b,c)
        v=max(full.values()) if r is None else full[r(S,a,b,c)]
        if v<worst[0]: worst=(v,(np.degrees(aa).round(2),np.degrees([a,b,c]).round(2),{k:round(x,4) for k,x in full.items()}))
    print('FLOATING POINT rule %-22s worst %.5f'%(name,worst[0]),worst[1])
