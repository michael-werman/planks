# FLOATING POINT checks
import math,random
P=math.pi;E=1e-12
def r(t):
    assert -P/2-1e-12<=t<=P/6+1e-12, t
    return math.acos(max(-1,min(1,0.5+math.sin(t))))
def systems(A,B,C,ta,tb,tc):
    out={}
    def sysE(A,B,C,ta,tb,tc):
        if not(ta<=P/6 and tb>=-P/6 and tc>=-P/6): return False
        return C<=r(ta)+r(-tb)+E and B<=r(ta)+r(-tc)+E and B+C<=r(-tb)+r(-tc)+E
    def sysW(A,B,C,ta,tb,tc): return sysE(A,B,C,-ta,-tb,-tc)
    out['EA']=sysE(A,B,C,ta,tb,tc); out['WA']=sysW(A,B,C,ta,tb,tc)
    out['EB']=sysE(B,C,A,tb,tc,ta); out['WB']=sysW(B,C,A,tb,tc,ta)
    out['EC']=sysE(C,A,B,tc,ta,tb); out['WC']=sysW(C,A,B,tc,ta,tb)
    return out
def e(t): return (math.cos(t),math.sin(t))
# direct geometric table: centres/radii from (1.1), independent of relabelling
def direct(A,B,C,ta,tb,tc):
    na,nb,nc=0.0,P-C,P+B
    th={'a':ta,'b':tb,'c':tc}; n={'a':na,'b':nb,'c':nc}
    res={}
    for name,beyond in [('EA','a'),('EB','b'),('EC','c'),('WA','bc'),('WB','ca'),('WC','ab')]:
        caps=[]
        ok=True
        for j in 'abc':
            if j in beyond: ang,arg=n[j],th[j]
            else: ang,arg=n[j]+P,-th[j]
            if arg>P/6: ok=False;break
            caps.append((ang,r(arg)))
        if not ok: res[name]=(False,None);continue
        # brute force: is there t with all caps satisfied
        lo=[];
        cand=[a-rad for a,rad in caps]+[a+rad for a,rad in caps]
        found=None
        for tt in cand:
            if all(math.cos(tt-a)>=math.cos(rad)-1e-9 for a,rad in caps): found=tt;break
        res[name]=(found is not None,found)
    return res
def tri_data(pts):
    # orient ccw
    (x1,y1),(x2,y2),(x3,y3)=pts
    if (x2-x1)*(y3-y1)-(y2-y1)*(x3-x1)<0: pts=[pts[0],pts[2],pts[1]]
    Av,Bv,Cv=pts
    def ang(p,q,s):
        u=(q[0]-p[0],q[1]-p[1]);v=(s[0]-p[0],s[1]-p[1])
        return math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])/math.hypot(*u)/math.hypot(*v))))
    A=ang(Av,Bv,Cv);B=ang(Bv,Cv,Av);C=P-A-B
    def line(p,q,opp):
        d=(q[0]-p[0],q[1]-p[1]);L=math.hypot(*d);nrm=(d[1]/L,-d[0]/L)
        c=nrm[0]*p[0]+nrm[1]*p[1]
        if nrm[0]*opp[0]+nrm[1]*opp[1]>c: nrm=(-nrm[0],-nrm[1]);c=-c
        return nrm,c
    lines={'a':line(Bv,Cv,Av),'b':line(Cv,Av,Bv),'c':line(Av,Bv,Cv)}
    # rotate so n_a=e(0)
    phi=math.atan2(lines['a'][0][1],lines['a'][0][0])
    rot=lambda v:(math.cos(-phi)*v[0]-math.sin(-phi)*v[1],math.sin(-phi)*v[0]+math.cos(-phi)*v[1])
    L={k:(rot(v[0]),v[1]) for k,v in lines.items()}
    # check (1.1)
    for k,ang_ in [('b',P-C),('c',P+B)]:
        nv=L[k][0]; assert abs(nv[0]-math.cos(ang_))<1e-7 and abs(nv[1]-math.sin(ang_))<1e-7,(k,nv,ang_)
    th=[math.asin(L[k][1]) for k in 'abc']
    return A,B,C,th,L
def randpt(mode):
    if mode==0:
        a=random.uniform(0,2*P);rr=math.sqrt(random.random());return (rr*math.cos(a),rr*math.sin(a))
    a=random.uniform(0,2*P);return (math.cos(a),math.sin(a))
random.seed(1)
bad=0;mism=0;N=60000
for it in range(N):
    mode=random.random()
    if mode<0.3: pts=[randpt(1) for _ in range(3)]
    elif mode<0.5:
        c0=randpt(0);sc=10**random.uniform(-5,0);pts=[]
        for _ in range(3):
            q=(c0[0]+sc*random.uniform(-1,1),c0[1]+sc*random.uniform(-1,1))
            nq=math.hypot(*q)
            if nq>1:q=(q[0]/nq,q[1]/nq)
            pts.append(q)
    else: pts=[randpt(0) if random.random()<.7 else randpt(1) for _ in range(3)]
    try: A,B,C,th,L=tri_data(pts)
    except (ZeroDivisionError,AssertionError,ValueError): continue
    if min(A,B,C)<1e-9: continue
    ta,tb,tc=th
    assert abs(ta+tb)<=C+1e-9 and abs(tb+tc)<=A+1e-9 and abs(tc+ta)<=B+1e-9
    S=systems(A,B,C,ta,tb,tc);D=direct(A,B,C,ta,tb,tc)
    for k in S:
        if S[k] and not D[k][0]: mism+=1
        if D[k][0]:
            x=e(D[k][1]); dm=min(abs(x[0]*L[j][0][0]+x[1]*L[j][0][1]-L[j][1]) for j in 'abc')
            if dm<0.5-1e-7: bad+=1
    if not any(S.values()): bad+=1; print("no system",A,B,C,th)
print("triangles: table-true but direct-false:",mism," bad:",bad)
