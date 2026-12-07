# Floating point: candidate points X on the unit circle defined from the triangle (largest angle A at vertex V[0]).
import numpy as np
rng=np.random.default_rng(7)
def rnd(k):
    r=np.sqrt(rng.random(k)); a=rng.random(k)*2*np.pi
    r=np.where(rng.random(k)<0.3,1.0,r); return np.stack([r*np.cos(a),r*np.sin(a)],1)
def ray_hit(p,d):  # p in disc, d unit: point p+s d with |.|=1, s>=0
    b=np.dot(p,d); c=np.dot(p,p)-1; s=-b+np.sqrt(b*b-c); return p+s*d
def lines(V):
    L=[]
    for i in range(3):
        A,B=V[(i+1)%3],V[(i+2)%3]; d=B-A; u=np.array([d[1],-d[0]]); u/=np.linalg.norm(u)
        if np.dot(V[i]-A,u)>0: u=-u
        L.append((u,np.dot(A,u)))
    return L
def mind(X,L): return min(abs(np.dot(X,u)-h) for u,h in L)
def angle(V,i):
    a,b=V[(i+1)%3]-V[i],V[(i+2)%3]-V[i]; return np.arccos(np.dot(a,b)/np.linalg.norm(a)/np.linalg.norm(b))
def circumcentre(V):
    (ax,ay),(bx,by),(cx,cy)=V; d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d; return np.array([ux,uy])
def incentre(V):
    a=[np.linalg.norm(V[(i+1)%3]-V[(i+2)%3]) for i in range(3)]; return sum(a[i]*V[i] for i in range(3))/sum(a)
fails={}; N=20000
for it in range(N):
    V=rnd(3)
    if abs((V[1]-V[0])[0]*(V[2]-V[0])[1]-(V[1]-V[0])[1]*(V[2]-V[0])[0])<1e-4: continue
    i=max(range(3),key=lambda i:angle(V,i)); V=np.roll(V,-i,axis=0); L=lines(V); u=L[0][0]
    I=incentre(V); M=(V[1]+V[2])/2
    cands={'inc+uA':ray_hit(I,u),'mid+uA':ray_hit(M,u),'A+uA':ray_hit(V[0],u),
           'bisector from A through I':ray_hit(I,(I-V[0])/np.linalg.norm(I-V[0])),}
    for k,X in cands.items():
        if mind(X,L)<0.5-1e-9: fails[k]=fails.get(k,0)+1
print(N,fails)
print('--- regions containing good points (A = largest angle at V[0]; side 0 = BC)')
import collections
th=np.linspace(0,2*np.pi,7200,endpoint=False); Xs=np.stack([np.cos(th),np.sin(th)],1)
cnt=collections.Counter(); N=5000
for it in range(N):
    V=rnd(3)
    if abs((V[1]-V[0])[0]*(V[2]-V[0])[1]-(V[1]-V[0])[1]*(V[2]-V[0])[0])<1e-4: continue
    i=max(range(3),key=lambda i:angle(V,i)); V=np.roll(V,-i,axis=0); L=lines(V)
    s=np.stack([Xs@u-h for u,h in L],1)        # signed, >0 outside side
    ok=(np.abs(s)>=0.5).all(1)
    regs=set()
    for sg in (s[ok]>0):
        key=('E' if sg.sum()==1 else 'W')+str(int(np.argmax(sg)) if sg.sum()==1 else int(np.argmin(sg)))
        regs.add(key)
    cnt[('E0' in regs, 'W0' in regs)]+=1
print(cnt)
