import math, random
pi=math.pi; E=1e-12
def R(t):
    w=0.5-math.sin(t); w=max(-1,min(1,w)); return math.acos(w)
def g(t): return R(t)+R(-t)
def passes(tau,al,k):
    idx=[(k-2)%6,(k-1)%6,k%6]  # 0-based for caps k-1,k,k+1
    if any(tau[i]< -pi/6-E for i in idx): return False
    r=[R(max(tau[i],-pi/6)) for i in idx]
    A=r[0]+r[1]>=al[idx[0]]-E; B=r[1]+r[2]>=al[idx[1]]-E; C=r[0]+r[2]>=al[idx[0]]+al[idx[1]]-E
    return A and B and C
def rule(a,b,c,al):
    # returns triple index k (1-based mod 6) predicted by proof, for normalized data
    a1,a2,a3=al
    if b>pi/6: return 2 if c>=0 else 1
    if c< -pi/6: return 6 if -b>=0 else 1
    if b< -pi/6: return 6
    if c> pi/6: return 2
    S6=R(a)+R(-b)+a1-pi; S1=R(b)+R(-c)+a2-pi; S2=R(a)+R(c)+a3-pi
    if S1>=0: return 1
    return 2 if S2>=S6 else 6
random.seed(1); bad=0; n=0
for it in range(400000):
    # random alpha, random tau satisfying V via adversarial sampling
    x=sorted([random.random()*pi,random.random()*pi]); al=[x[0],x[1]-x[0],pi-x[1]]
    if random.random()<0.2: al[random.randrange(3)]=0; s=sum(al); al=[v*pi/s for v in al]
    t1=random.uniform(-pi/2,pi/2)
    t2=max(-pi/2,min(pi/2,t1+random.choice([-1,1,random.uniform(-1,1)])*al[0]))
    lo=max(-pi/2,t2-al[1],-t1-al[2]); hi=min(pi/2,t2+al[1],-t1+al[2])
    if lo>hi: continue
    t3=random.choice([lo,hi,random.uniform(lo,hi)])
    tau=[t1,t2,t3,-t1,-t2,-t3]; alx=al+al
    n+=1
    # normalise
    s=max(range(6),key=lambda i:(abs(tau[i]), tau[i]>=0))
    if tau[s]<0: s=(s+3)%6
    tn=[tau[(s+j)%6] for j in range(6)]; an=[alx[(s+j)%6] for j in range(6)]
    a,b,c=tn[0],tn[1],tn[2]
    k=rule(a,b,c,an[:3])
    if not passes(tn,an,k):
        bad+=1
        if bad<10: print("FAIL",a,b,c,an[:3],k)
print("tested",n,"fail",bad)
