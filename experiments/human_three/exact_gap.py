# FLOATING POINT. Exact gap criterion in half-arc variables b_0..b_5 (>=0, sum pi).
# Q_i=b_i+b_{i+1}+b_{i+2}, rho(q)=arccos(1/2+cos q) (q>=pi/3), sig=q-rho.
# gap k passes iff Q_{k-2},Q_{k-1},Q_k>=pi/3 and
#  E1: sig_k+sig_{k-2} <= 2b_k ; E2: sig_k+sig_{k-1} <= 2(b_k+b_{k+1}) ; E3: sig_{k-2}+sig_{k-1} <= 2(b_{k-1}+b_k)
import numpy as np
P=np.pi
def rho(q): return np.arccos(np.clip(0.5+np.cos(q),-1,1)) if q>=P/3-1e-15 else -np.inf
def Q(b,i): return b[i%6]+b[(i+1)%6]+b[(i+2)%6]
def slack(b,k):
    s=lambda i: Q(b,i)-rho(Q(b,i))
    g=lambda i:b[(k+i)%6]
    return min(2*g(0)-s(k)-s(k-2), 2*(g(0)+g(1))-s(k)-s(k-1), 2*(g(-1)+g(0))-s(k-2)-s(k-1))
def best(b): return max(slack(b,k) for k in range(6))
def normb(z): a=np.abs(z)+1e-300; return P*a/a.sum()
# brute-force check of the criterion against sampling the gap
def brute(b,k,n=2001):
    th=np.r_[0,np.cumsum(2*np.asarray(b))[:-1]]
    xs=th[k]+np.linspace(0,2*b[k],n)
    return max(min(2*abs(np.sin((x-th[j])/2)*np.sin((x-th[j+3])/2)) for j in range(3)) for x in xs)
if __name__=="__main__":
    rng=np.random.default_rng(0); bad=0
    for t in range(2000):
        b=normb(rng.random(6)**rng.choice([1,2,4])); k=rng.integers(6)
        sl=slack(b,k); v=brute(b,k)
        if (sl>1e-9 and v<0.5-1e-9) or (sl<-1e-3 and v>0.5+1e-6): bad+=1; print(b,k,sl,v)
    print("FLOATING POINT: criterion vs brute force disagreements:",bad)
