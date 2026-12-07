# Floating point exploration: which simple choice of a circle point is at distance >= 1/2 from all side lines?
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def rnd_disc(k):
    r=np.sqrt(rng.random(k)); a=rng.random(k)*2*np.pi
    # mix: some on boundary
    r=np.where(rng.random(k)<0.3,1.0,r); return np.stack([r*np.cos(a),r*np.sin(a)],1)
def lines(V):
    out=[]
    for i in range(3):
        A,B=V[(i+1)%3],V[(i+2)%3]; d=B-A; u=np.array([d[1],-d[0]]); u/=np.linalg.norm(u)
        if np.dot(V[i]-A,u)>0: u=-u   # outward normal of side opposite V[i]
        out.append((u,np.dot(A,u)))
    return out
def mind(X,L): return min(abs(np.dot(X,u)-h) for u,h in L)
fails={'u_minh':0,'u_any':0,'best':0}
worst=9
for it in range(20000):
    V=rnd_disc(3)
    if abs((V[1]-V[0])[0]*(V[2]-V[0])[1]-(V[1]-V[0])[1]*(V[2]-V[0])[0])<1e-6: continue
    L=lines(V)
    i=min(range(3),key=lambda i:L[i][1])
    if mind(L[i][0],L)<0.5-1e-12: fails['u_minh']+=1
    if max(mind(u,L) for u,h in L)<0.5-1e-12: fails['u_any']+=1
    th=np.linspace(0,2*np.pi,4000,endpoint=False); X=np.stack([np.cos(th),np.sin(th)],1)
    b=max(mind(x,L) for x in X[::1]) if it<2000 else 1
    worst=min(worst,b)
print(fails,worst)
