import math,random
exec(open('t.py').read().split('random.seed(1)')[0])
pi=math.pi
def rp():
    r=1.0 if random.random()<0.4 else math.sqrt(random.random()); th=random.uniform(0,2*pi); return (r*math.cos(th),r*math.sin(th))
random.seed(7); bad1=bad2=badT=0; n=0
for _ in range(100000):
    P=[rp() for _ in range(3)]
    ar=(P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[1][1]-P[0][1])*(P[2][0]-P[0][0])
    if abs(ar)<1e-6: continue
    lines=[]
    for i in range(3):
        A,B=P[i],P[(i+1)%3]; dx,dy=B[0]-A[0],B[1]-A[1]; L=math.hypot(dx,dy)
        u=(dy/L,-dx/L); psi=math.atan2(u[1],u[0])%pi  # normal angle in [0,pi)
        u=(math.cos(psi),math.sin(psi)); p=u[0]*A[0]+u[1]*A[1]
        lines.append((psi,p,(A,B)))
    lines.sort(); n+=1
    psi=[l[0] for l in lines]; p=[l[1] for l in lines]
    tau=[-math.asin(max(-1,min(1,-x))) for x in p]  # p=-sin tau
    tau=[math.asin(max(-1,min(1,-x))) for x in p]
    al=[psi[1]-psi[0],psi[2]-psi[1],psi[0]+pi-psi[2]]
    tau6=tau+[-t for t in tau]; al6=al+al; psi6=psi+[x+pi for x in psi]
    for j in range(6):
        if abs(tau6[(j+1)%6]-tau6[j])>al6[j]+1e-9: bad1+=1
    s=max(range(6),key=lambda i:(abs(tau6[i]), tau6[i]>=0))
    tn=[tau6[(s+j)%6] for j in range(6)]; an=[al6[(s+j)%6] for j in range(6)]
    k=rule(tn[0],tn[1],tn[2],an[:3])
    if not passes(tn,an,k): bad2+=1; continue
    # find X: caps k-1,k,k+1 in normalized indexing -> original index s+...
    idx=[(s+k-2)%6,(s+k-1)%6,(s+k)%6]
    # lift: centres
    c0=psi6[idx[0]]; cs=[c0, c0+al6[idx[0]], c0+al6[idx[0]]+al6[idx[1]]]
    rs=[R(tau6[i]) for i in idx]
    lo=max(cs[i]-rs[i] for i in range(3)); hi=min(cs[i]+rs[i] for i in range(3))
    th=(lo+hi)/2; X=(math.cos(th),math.sin(th))
    d=[]
    for (A,B) in [(P[0],P[1]),(P[1],P[2]),(P[2],P[0])]:
        dx,dy=B[0]-A[0],B[1]-A[1]; d.append(abs(dx*(X[1]-A[1])-dy*(X[0]-A[0]))/math.hypot(dx,dy))
    if min(d)<0.5-1e-9 or lo>hi+1e-9: badT+=1
print(n,bad1,bad2,badT)
