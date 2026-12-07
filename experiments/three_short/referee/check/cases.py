# EXACT (Fractions) check of the case analysis + FLOATING check of F^j_k >= 1/4 for the chosen k
import random, math
from fractions import Fraction as Fr
random.seed(7)
def w(t,i): return t[i%6]+t[(i+1)%6]+t[(i+2)%6]
def G_lin(t,k):  # condition (eq:sixarc-G), exact
    tau=t[k]
    if not 6*tau>=1: return False
    for j in (k-2,k-1,k):
        ww=w(t,j)
        if not (3*ww<=6*tau+1 and tau+2*ww>=1 and 3*tau+ww>=1): return False
    return True
def Fs(t,k):
    S=lambda u: math.sin(math.pi*u)
    t=[float(x) for x in t]; g=lambda i:t[i%6]
    return (S(g(k)/2)*S(g(k)/2+g(k+1)+g(k+2)), S(g(k)/2)*S(g(k)/2+g(k-1)+g(k-2)),
            S(g(k)/2+g(k-1))*S(g(k)/2+g(k+1)))
def normalise(t):
    best=None
    for sh in range(6):
        for rev in (False,True):
            s=[t[(i+sh)%6] for i in range(6)]
            if rev: s=[s[(2-i)%6] for i in range(6)]
            if all(w(s,0)>=w(s,i) for i in range(6)) and s[0]>=s[2]:
                return s
    raise Exception("no normalisation")
def rand_t(mode):
    if mode==0: a=[random.randint(0,60) for _ in range(6)]
    elif mode==1: a=[random.choice([0,0,1,2,3,5,8]) for _ in range(6)]
    else: a=[random.randint(0,6) for _ in range(6)]
    if sum(a)==0: a[0]=1
    S=sum(a); return [Fr(x,S) for x in a]
cnt={'large':0,'I':0,'II':0,'III':0,'IV':0}; bad=[]; fmin=9
for it in range(300000):
    t=rand_t(it%3)
    if max(t)>=Fr(1,3):
        k=t.index(max(t)); ok=G_lin(t,k); cnt['large']+=1; piece='large'
    else:
        s=normalise(t); p,q,r,x,y,z=s; h=3*p+2*(y+z)-1
        if q>=p: piece,k='I',1
        elif h>=0: piece,k='II',0
        elif q>=r: piece,k='III',1
        elif r>=q: piece,k='IV',2
        else: piece,k=None,None
        cnt[piece]+=1; ok=G_lin(s,k); t=s
    fm=min(Fs(t,k)); fmin=min(fmin,fm)
    if not ok or fm<0.25-1e-12: bad.append((piece,t))
print(cnt, "bad", len(bad), bad[:3], "min F (float)", fmin)
