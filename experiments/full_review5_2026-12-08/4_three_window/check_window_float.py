# FLOATING POINT: Lemma opposite-caps (random labellings, m_i, l_j with sum = pi, mu admissible);
# Prop window (random perturbed pencils at the bound M+alpha = B, d=2,3,4): find x on sphere with all
# distances >= s by the constructive route of Lemma caps and verify directly; also check (caps-G) slack.
import math, random
random.seed(5)
def opp(K,mu,trials=20000):
    s=math.sin(math.pi/(2*K)); worst=9
    for _ in range(trials):
        perm=list(range(1,K+1)); random.shuffle(perm)
        z=[random.choice((1,-1)) for _ in range(K)]; z=z+[-v for v in z]
        m={i:random.choice([random.uniform(-mu,mu),mu,-mu,0]) for i in range(1,K+1)}
        beta=[math.asin(s+z[k]*m[perm[k%K]]) for k in range(2*K)]
        l=[random.random() for _ in range(K)]; S=sum(l); l=[math.pi*x/S for x in l]; l=l+l
        worst=min(worst,max(l[j]-beta[j]-beta[(j+K+1)%(2*K)] for j in range(2*K)))
    return worst
print("opp-caps K=3 mu=0.36 (a-bound 2sqrt3/4-1/2):",opp(3,2*math.sqrt(3)/4-0.5))
print("opp-caps K=4 mu=0.6:",opp(4,0.6))
print("opp-caps K=5 mu=a-bound:",opp(5,2*math.sqrt(5)/6-math.sin(math.pi/10)))
def unit(v): n=math.sqrt(sum(x*x for x in v)); return [x/n for x in v]
def test_window(d,trials):
    K=d+1; s=math.sin(math.pi/(2*K)); c=math.cos(math.pi/K); B=s*c/(1+c); worst=9; worstslack=9
    for _ in range(trials):
        # random orthonormal e1,e2
        e1=unit([random.gauss(0,1) for _ in range(d)]); v=[random.gauss(0,1) for _ in range(d)]
        pr=sum(a*b for a,b in zip(v,e1)); e2=unit([a-pr*b for a,b in zip(v,e1)])
        alpha=random.uniform(0,B); M=B-alpha
        zeta=[random.choice((1,-1)) for _ in range(K)]
        u=[];m=[]
        for k in range(K):
            q=[math.cos(k*math.pi/K)*a+math.sin(k*math.pi/K)*b for a,b in zip(e1,e2)]
            # perturbation of size <= alpha keeping unit norm: pick w with |w-q|=alpha exactly (if possible)
            dvec=unit([random.gauss(0,1) for _ in range(d)]); pr=sum(a*b for a,b in zip(dvec,q))
            dvec=unit([a-pr*b for a,b in zip(dvec,q)]); ang=2*math.asin(min(1,alpha/2))*random.choice([1,random.random()])
            w=[math.cos(ang)*a+math.sin(ang)*b for a,b in zip(q,dvec)]
            u.append([zeta[k]*x for x in w]); m.append(random.choice([M,-M,random.uniform(-M,M)]))
        # search x on sphere maximizing min distance (random + local)
        def val(x): return min(abs(sum(a*b for a,b in zip(x,u[k]))-m[k]) for k in range(K))
        best=-1;bx=None
        for _ in range(3000):
            x=unit([random.gauss(0,1) for _ in range(d)]); vv=val(x)
            if vv>best: best,bx=vv,x
        st=0.1
        while st>1e-7:
            imp=False
            for _ in range(40):
                x=unit([a+random.gauss(0,st) for a in bx]); vv=val(x)
                if vv>best: best,bx,imp=vv,x,True
            if not imp: st/=2
        worst=min(worst,best-s)
        # caps-G slack with gamma_i
        cc=[[zeta[k%K]*(1 if k<K else -1)*x for x in u[k%K]] for k in range(2*K)]
        tt=[s+(1 if k<K else -1)*zeta[k%K]*m[k%K] for k in range(2*K)]
        for k in range(2*K):
            for i in range(1,K-1):
                g=math.sin((i+1)*math.pi/K)/math.sin(math.pi/K); gp=math.sin(i*math.pi/K)/math.sin(math.pi/K)
                j=(k+i)%(2*K); kk=(k+K-1)%(2*K)
                nu=[cc[j][r]-g*cc[k][r]-gp*cc[kk][r] for r in range(d)]
                worstslack=min(worstslack,g*tt[k]+gp*tt[kk]-math.sqrt(sum(x*x for x in nu))-tt[j])
    return worst,worstslack
for d,tr in ((2,150),(3,100),(4,60)):
    print("window d=%d: min(best min-dist - s), min caps-G slack:"%d,test_window(d,tr))
