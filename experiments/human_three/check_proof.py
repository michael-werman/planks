# FLOATING POINT sanity check of the hand proof in NOTES.md (the proof does not depend on it).
# Parametrisation as in experiments/lambda2_three/NOTES.md: alpha_1..3 >= 0 (sum pi), tau_1..3, tau_{j+3}=-tau_j,
# (V) |tau_{j+1}-tau_j| <= alpha_j.  R(t)=arccos(1/2-sin t) for t>=-pi/6 (cap empty below).
# The script (1) generates random triangles with vertices in the closed disc (several regimes), computes (alpha,tau),
# (2) runs the case analysis of the proof (normalisation, Cases I-V, the rule in Case V) and records the triple c it
# selects, (3) checks that triple c passes (A),(B),(C) with nonempty caps, (4) checks every intermediate claim used,
# and (5) for the selected triple computes the explicit circle point (Helly) and checks min_i dist >= 1/2 directly.
import numpy as np, sys
P=np.pi; EPS=1e-9
def R(t): return np.arccos(np.clip(0.5-np.sin(t),-1,1)) if t>=-P/6-1e-15 else None
def g(t): return R(t)+R(-t)
def params(V):
    # side lines through pairs of vertices; normals in [psi1, psi1+pi)
    L=[]
    for i in range(3):
        p,q=V[i],V[(i+1)%3]; d=q-p; u=np.array([-d[1],d[0]])/np.hypot(*d); L.append((u,u@p))
    ang=[np.arctan2(u[1],u[0])%P for u,_ in L]  # direction mod pi
    order=np.argsort(ang); lines=[]
    for k in order:
        u,pp=L[k]; th=np.arctan2(u[1],u[0])
        if abs(((th-ang[k])+P)%(2*P)-P)>1e-9: u,pp=-u,-pp
        lines.append((ang[k],u,pp))
    psi=[l[0] for l in lines]; al=[psi[1]-psi[0],psi[2]-psi[1],psi[0]+P-psi[2]]
    tau=[np.arcsin(np.clip(-l[2],-1,1)) for l in lines]
    return np.array(al),np.array(tau),lines
def ext(x): return [x[0],x[1],x[2],-x[0],-x[1],-x[2]]
def tri_slacks(al,tau,c):
    T=ext(tau); A=list(al)*2; j=lambda k:(k-1)%6
    Rs=[R(T[j(c-1)]),R(T[j(c)]),R(T[j(c+1)])]
    if any(r is None for r in Rs): return None
    aA,aB=A[j(c-1)],A[j(c)]
    return (Rs[0]+Rs[1]-aA, Rs[1]+Rs[2]-aB, Rs[0]+Rs[2]-aA-aB)
def select(al,tau,log):
    """returns (shift s, flip, triple c in normalised labels, case) following the proof"""
    T=ext(tau); A=list(al)*2
    k=int(np.argmax(np.abs(T)));  # index with max |tau|, choose sign positive
    if T[k]<0: k=(k+3)%6
    a,b,c=T[k],T[(k+1)%6],T[(k+2)%6]; a1,a2,a3=A[k%3],A[(k+1)%3],A[(k+2)%3]
    assert a>=abs(b)-EPS and a>=abs(c)-EPS
    nal=np.array([a1,a2,a3]); ntau=np.array([a,b,c])
    if b>P/6: case='I(BC j=1)'; return nal,ntau,k,('BC',1),case
    if c<-P/6: case='II(BC j=6)'; return nal,ntau,k,('BC',6),case
    if b<-P/6:
        assert c<=P/6+EPS, 'Case III with c>pi/6 must be infeasible'
        return nal,ntau,k,6,'III'
    if c>P/6: return nal,ntau,k,2,'IV'
    S6=R(-b)+R(a)+a1-P; S1=R(b)+R(-c)+a2-P; S2=R(c)+R(a)+a3-P
    Sig=2*R(a)+g(b)+g(c)-2*P
    log['sum'].append(S6+S1+S2-Sig); log['Sig'].append(Sig)
    if S1>=0: return nal,ntau,k,1,'V:S1>=0'
    if S2>=S6:
        # intermediate claims for triple 2
        log['A2'].append(R(a)+2*R(b)+R(-b)-P)
        cond1=2*R(b)+g(c)-P; cond2=g(b)+2*(a-b)-P
        log['B2'].append(max(cond1,cond2))
        return nal,ntau,k,2,'V:S2>=S6'
    cond1=2*R(-c)+g(b)-P; cond2=g(c)+2*(a+c)-P   # mirror image
    log['B2'].append(max(cond1,cond2)); log['A2'].append(R(a)+2*R(-c)+R(c)-P)
    return nal,ntau,k,6,'V:S6>S2'
def bc_triple(al,tau,j):
    T=ext(tau); t2=T[(j+1)%6]   # tau_{j+2} (0-based j-1 -> index j+1)
    return j+1 if t2>=0 else j
def circle_point(lines,al,tau,c):
    # the three caps of triple c (original labels) meet (Helly); their common arc contains an endpoint of one of
    # them, so the best cap endpoint attains min_i dist >= 1/2.  Returns max over these endpoints of min_i dist.
    psi=[l[0] for l in lines]; Ps=psi+[x+P for x in psi]; T=ext(tau)
    best=-9
    for j in [(c-2)%6,(c-1)%6,c%6]:
        for th in (Ps[j]-R(T[j]),Ps[j]+R(T[j])):
            X=np.array([np.cos(th),np.sin(th)])
            best=max(best,min(abs(u@X-pp) for _,u,pp in lines))
    return best
def rand_tri(rng):
    m=rng.integers(5)
    if m==0: V=[rng.normal(size=2) for _ in range(3)]; V=[v/max(1,np.hypot(*v)) for v in V]
    elif m==1: th=rng.uniform(0,2*P,3); V=[np.array([np.cos(t),np.sin(t)]) for t in th]
    elif m==2:
        c0=rng.normal(size=2); c0=c0/np.hypot(*c0)*rng.uniform(0,1); s=10**rng.uniform(-4,0)
        V=[c0+s*rng.normal(size=2) for _ in range(3)]; V=[v/max(1,np.hypot(*v)) for v in V]
    elif m==3:
        th=rng.uniform(0,2*P); V=[np.array([np.cos(t),np.sin(t)])*rng.uniform(0.9,1)**rng.integers(0,2) for t in th+rng.normal(0,0.3,3)]
    else:
        th=rng.uniform(0,2*P); V=[np.array([np.cos(th+2*P*i/3),np.sin(th+2*P*i/3)])*rng.uniform(0.95,1)+rng.normal(0,0.02,2) for i in range(3)]
        V=[v/max(1,np.hypot(*v)) for v in V]
    return np.array(V)
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 100000
    rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
    log={'sum':[],'Sig':[],'A2':[],'B2':[]}; cases={}; worst=9; worstf=9; bad=0
    for it in range(N):
        V=rand_tri(rng)
        if abs((V[1]-V[0])[0]*(V[2]-V[0])[1]-(V[1]-V[0])[1]*(V[2]-V[0])[0])<1e-12: continue
        al,tau,lines=params(V)
        T=ext(tau); assert all(abs(T[(j+1)%6]-T[j])<=al[j%3]+1e-9 for j in range(6)),'(V) fails'
        nal,ntau,k,c,case=select(al,tau,log)
        if isinstance(c,tuple): c=bc_triple(nal,ntau,c[1])
        cases[case]=cases.get(case,0)+1
        sl=tri_slacks(nal,ntau,c)
        if sl is None or min(sl)<-1e-9: bad+=1; print('FAIL',case,V.tolist(),sl); continue
        worst=min(worst,min(sl))
        # map triple back to original labels: normalised index j <-> original index j+k
        f=circle_point(lines,al,tau,(c+k-1)%6+1)
        worstf=min(worstf,f)
        if f<0.5-1e-7: bad+=1; print('POINT FAIL',case,f,V.tolist())
    print('FLOATING POINT check of the hand proof on %d random triangles'%N)
    print('cases:',cases)
    print('failures:',bad,' min slack of selected triple: %.3e'%worst,' min over triangles of min_i dist at constructed circle point: %.9f'%worstf)
    print('pigeonhole identity max error %.2e, min Sigma %.3e'%(max(map(abs,log['sum'])),min(log['Sig'])))
    print('min of R(a)+2R(b)+R(-b)-pi (A2 claim): %.4f ; min of max(cond1,cond2) (B2 claim): %.4f'%(min(log['A2']),min(log['B2'])))
