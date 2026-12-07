# Floating point: do the six midpoints of the arcs cut off by single chords (directions +-u_i) always contain a good point?
# (Earlier test 'u_any' used only +u_i; here both +-u_i.)  Random t in the 6-simplex.
import numpy as np
rng=np.random.default_rng(11)
def good_at(X,P):   # P positions in R/Z of P_0..P_5; chords (k,k+3)
    return min(4*abs(np.sin(np.pi*(X-P[k]))*np.sin(np.pi*(X-P[k+3]))) for k in range(3))
N=200000; fails=0; ex=[]
for it in range(N):
    e=rng.exponential(size=6)*(rng.random(6)<0.8)
    if e.sum()==0: continue
    t=e/e.sum(); P=np.concatenate([[0],np.cumsum(t)[:-1]])
    C=[(P[k]+P[k+3])/2 for k in range(3)]; C+= [c+0.5 for c in C]
    if max(good_at(X,P) for X in C)<1-1e-12: fails+=1; ex.append(np.round(t,3))
print(N,fails); print(ex[:5])
