# Floating point: test simple rules for choosing the arc k on random t in the 6-simplex.
import numpy as np
rng=np.random.default_rng(2)
S=lambda u: np.sin(np.pi*u)
def Fs(t,k,x=None):
    T=lambda i:t[(k+i)%6]
    tk=T(0); x=tk/2 if x is None else x
    return (S(x)*S(tk-x+T(1)+T(2)), S(tk-x)*S(x+T(-1)+T(-2)), S(tk-x+T(1))*S(x+T(-1)))
def good(t,k): return min(Fs(t,k))>=0.25-1e-12
rules={
 'max t_k':lambda t:[int(np.argmax(t))],
 'max t_k + nbrs':lambda t:[int(np.argmax([t[k]+0.5*(t[k-1]+t[(k+1)%6]) for k in range(6)]))],
 'max min F':lambda t:[int(np.argmax([min(Fs(t,k)) for k in range(6)]))],
 'max t_k among parity of max block':None,
}
fails={r:0 for r in rules}; nogood=0; N=100000
for it in range(N):
    e=rng.exponential(size=6)*(rng.random(6)<0.8); 
    if e.sum()==0: continue
    t=e/e.sum()
    if not any(good(t,k) for k in range(6)): nogood+=1
    for r,f in rules.items():
        if f is None: continue
        if not any(good(t,k) for k in f(t)): fails[r]+=1
print(N,nogood,fails)
def maxblock(t): return int(np.argmax([t[i]+t[(i+1)%6]+t[(i+2)%6] for i in range(6)]))
def r_maxin_block(t):
    i=maxblock(t); ks=[i,(i+1)%6,(i+2)%6]; return [max(ks,key=lambda k:t[k])]
def r_mid_block(t):
    i=maxblock(t); return [(i+1)%6]
def r_bestpair(t):
    # largest t_k + t_{k+3}? choose larger of pair
    p=int(np.argmax([t[k]+t[k+3] for k in range(3)])); return [p if t[p]>=t[p+3] else p+3]
def r_max_pairsum_adj(t):
    return [int(np.argmax([t[k]+min(t[k-1],t[(k+1)%6]) for k in range(6)]))]
R2={'max in max block':r_maxin_block,'middle of max block':r_mid_block,'pair':r_bestpair,'t+min nbr':r_max_pairsum_adj}
f2={r:0 for r in R2}
for it in range(N):
    e=rng.exponential(size=6)*(rng.random(6)<0.8)
    if e.sum()==0: continue
    t=e/e.sum()
    for r,f in R2.items():
        if not any(good(t,k) for k in f(t)): f2[r]+=1
print(f2)
