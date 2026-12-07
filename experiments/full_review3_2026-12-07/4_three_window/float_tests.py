# FLOATING-POINT sanity tests (not certificates).
import numpy as np, math, random
rng=np.random.default_rng(1)
def chord(P,Q):
    d=Q-P; d/=np.linalg.norm(d); b=P@d; c=P@P-1; r=math.sqrt(b*b-c); return P+(-b-r)*d, P+(-b+r)*d
def ang(X): return math.atan2(X[1],X[0])%(2*math.pi)
def dist_line(X,A,B):
    d=B-A; return abs(d[0]*(X[1]-A[1])-d[1]*(X[0]-A[0]))/np.linalg.norm(d)
# Prop three: max over six arc midpoints of min distance to side lines >= 1/2; also check formula dist=2 F
worst=9; bad=0
for trial in range(20000):
    mode=trial%3
    V=[]
    for i in range(3):
        if mode==1 and i==0 or mode==2: th=rng.uniform(0,2*math.pi); V.append(np.array([math.cos(th),math.sin(th)]))
        else:
            r=math.sqrt(rng.uniform()); th=rng.uniform(0,2*math.pi); V.append(r*np.array([math.cos(th),math.sin(th)]))
    lines=[(V[0],V[1]),(V[1],V[2]),(V[2],V[0])]
    pts=sorted(set(round(ang(X),12) for L in lines for X in chord(*L)))
    best=0
    for i in range(len(pts)):
        a0=pts[i]; a1=pts[(i+1)%len(pts)]+(2*math.pi if i==len(pts)-1 else 0)
        m=(a0+a1)/2; M=np.array([math.cos(m),math.sin(m)])
        best=max(best,min(dist_line(M,*L) for L in lines))
    worst=min(worst,best)
print("Prop three (float): min over 20000 triangles of best arc-midpoint value:",worst)
# Lemma opposite-caps (float): random labelling, m in [-mu,mu], ell sum=pi
for K in (3,4,5,6):
    s=math.sin(math.pi/(2*K)); mu=2*math.sqrt(K)/(K+1)-s if K!=4 else 0.6
    mn=9
    for trial in range(20000):
        m=rng.uniform(-mu,mu,K); 
        if trial%4==0: m=mu*rng.choice([-1,1],K)
        iota=rng.permutation(K); zeta=rng.choice([-1,1],K)
        ell=rng.dirichlet(np.ones(K)*0.5)*math.pi
        z=lambda k: zeta[k%K]*(1 if k%(2*K)<K else -1)
        beta=[math.asin(s+z(k)*m[iota[k%K]]) for k in range(2*K)]
        Phi=[ell[j%K]-beta[j]-beta[(j+K+1)%(2*K)] for j in range(2*K)]
        mn=min(mn,max(Phi))
    print(f"opposite-caps K={K} mu={mu:.4f}: min over trials of max Phi = {mn:.3e}")
# admissibility grid (float)
for K in range(3,13):
    s=math.sin(math.pi/(2*K)); mu=2*math.sqrt(K)/(K+1)-s
    W=lambda t: math.pi-(K-1)*math.asin(s+t)-(K+1)*math.asin(s-t)
    print(K, "mu(a)=%.4f"%mu, "min W on grid %.3e"%min(W(mu*i/2000) for i in range(2001)), end="; ")
s=math.sin(math.pi/8); W=lambda t: math.pi-3*math.asin(s+t)-5*math.asin(s-t)
print("\nK=4 mu=3/5 min W %.4e, W(3/5)=%.5f"%(min(W(0.6*i/6000) for i in range(6001)),W(0.6)))
# Prop window (float): random near-pencil hyperplanes at the boundary of the hypothesis; follow the proof and also grid-check
def rand_unit(d): v=rng.normal(size=d); return v/np.linalg.norm(v)
for d in (2,3,4):
    K=d+1; s=math.sin(math.pi/(2*K)); B=s*math.cos(math.pi/K)/(1+math.cos(math.pi/K))
    worst=9; capsG_min=9
    for trial in range(3000):
        Q,_=np.linalg.qr(rng.normal(size=(d,d))); e1,e2=Q[:,0],Q[:,1]
        alpha=rng.uniform(0,B); M=B-alpha
        q=lambda k: math.cos(k*math.pi/K)*e1+math.sin(k*math.pi/K)*e2
        zeta=rng.choice([-1,1],K); u=[];mm=[]
        for k in range(K):
            v=q(k)+alpha*rng.uniform()*rand_unit(d)
            # ensure |zeta u - q|<=alpha after normalising: shrink perturbation until ok
            w=v/np.linalg.norm(v)
            while np.linalg.norm(w-q(k))>alpha+1e-15: v=(v+q(k))/2; w=v/np.linalg.norm(v)
            u.append(zeta[k]*w); mm.append(rng.choice([-M,M,rng.uniform(-M,M)]))
        c=lambda k: (zeta[k%K]*(1 if k%(2*K)<K else -1))*u[k%K]
        t=lambda k: s+(zeta[k%K]*(1 if k%(2*K)<K else -1))*mm[k%K]
        for k in range(2*K):
            for i in range(1,K-1):
                g1=math.sin((i+1)*math.pi/K)/math.sin(math.pi/K); g2=math.sin(i*math.pi/K)/math.sin(math.pi/K)
                val=g1*t(k)+g2*t(k+K-1)-np.linalg.norm(c(k+i)-g1*c(k)-g2*c(k+K-1))-t(k+i)
                capsG_min=min(capsG_min,val)
        # construct x via proof
        found=None
        for j in range(2*K):
            kk=(j+K+1)%(2*K); a,b=c(kk),c(j); ra=math.acos(t(kk))
            om=math.acos(max(-1,min(1,a@b)))
            if om<=ra+math.acos(t(j))+1e-13:
                if om<1e-12: x=a
                else:
                    perp=b-(a@b)*a; perp/=np.linalg.norm(perp); th=min(ra,om); x=math.cos(th)*a+math.sin(th)*perp
                found=x;break
        val=min(abs(found@u[k]-mm[k]) for k in range(K))
        worst=min(worst,val-s)
    print(f"Prop window d={d}: min (caps-G slack)={capsG_min:.2e}, min over trials of min_k dist(x,H_k)-s = {worst:.2e}")
