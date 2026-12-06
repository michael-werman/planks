"""FLOATING POINT exploration (not a certificate).

Joint (line-measure) bound of F11 on the F10 family nu = (1-f) delta_0 + f sigma_eps. The lines inside the centre
cluster pass through 0 with an unknown direction law mu; the adversary's best mu has density >= p/pi and puts the rest
on one direction. For each (f, eps, p) we compute
  Bang  = 1/max_v G (global Bang for the line measure lambda),
  test  = (pi/2)/min_r [((1-f)^2 p + 2f(1-f))/r + f^2 kappa_eps(r)]   (rotation-invariant test regions, F10),
  local = sup_r 1/max_v [M(r, v)/R]  (local Bang on a small disc D(y, R), |y| = r, R -> 0, away from the
          concentrated direction), M/R = (2/r)((1-f)^2 p + 2f(1-f))/pi |<y_perp, v>|
          + (f^2/pi) int_{-pi/2}^{pi/2} w_c(r cos phi) |<e(phi), v>| dphi,  w_c(s) = (2/pi)/sqrt(eps^2 - s^2),
and report min over (f, p) of max(Bang, test, local) for several eps. Grids: see below.
Usage: python3 -I -B joint_bound.py
"""
import warnings
warnings.filterwarnings('ignore')
import numpy as np
from scipy.integrate import quad
from scipy.special import ellipk
def kap(r,eps):
    a,b=max(r,eps),min(r,eps)
    return 2/(np.pi*a)*ellipk((b/a)**2) if b<a else np.inf
def chord_int(r,eps,g):
    # int_{-pi/2}^{pi/2} w_c(r cos phi) g(phi) dphi, w_c(s) = (2/pi)/sqrt(eps^2-s^2) on [0,eps)
    lo=np.arccos(min(1,eps/r)) if r>eps else 0.0
    h=lambda ph: (2/np.pi)/np.sqrt(max(eps**2-(r*np.cos(ph))**2,1e-300))*g(ph)
    return 2*quad(h,lo,np.pi/2,limit=400)[0]   # symmetric in phi
def local_bang(r,f,eps,p,nv=61):
    rad=2/r*((1-f)**2*p+2*f*(1-f))/np.pi
    best=0
    for t in np.linspace(0,np.pi/2,nv):   # v at angle t from y-perp; by symmetry phi -> -phi use |.| average
        g=lambda ph: 0.5*(abs(np.sin(ph+t))+abs(np.sin(-ph+t)))  # |<e(phi),v>| with v = (cos(t+pi/2)...) symmetrised
        val=rad*np.cos(t)+f*f/np.pi*chord_int(r,eps,g)
        best=max(best,val)
    return 1/best
def check_consistency(r,f,eps):
    # with weights 1, local "Bang" should equal the test bound at radius r with uniform mu
    rad=2/r*((1-f)**2*1+2*f*(1-f))/np.pi
    val=rad+f*f/np.pi*chord_int(r,eps,lambda ph:1.0)
    test=1/(2*((1-f*f)/(np.pi*r)+f*f*kap(r,eps)/np.pi))
    return 1/val,test
ts=np.linspace(0,np.pi/2,46); rs=np.concatenate([np.linspace(0.5,0.95,10),np.linspace(0.96,1,9)])
fs=np.linspace(0.02,0.98,25); ps=np.linspace(0,1,41)
rr=np.linspace(1e-3,1,1500)
worst=None
for eps in [0.1,0.3,0.5,0.7,0.9,0.99,1.0]:
    C=np.array([[chord_int(r,eps,lambda ph,t=t:0.5*(abs(np.sin(ph+t))+abs(np.sin(-ph+t)))) for t in ts] for r in rs])
    kv=np.array([kap(r,eps) for r in rr])
    wloc=None
    for f in fs:
        for p in ps:
            G=(1-f)**2*(p*2/np.pi+1-p)+(1-(1-f)**2)*2/np.pi
            a=(1-f)**2*p+2*f*(1-f)
            test=(np.pi/2)/np.min(a/rr+f*f*kv)
            rad=(2/rs*a/np.pi)[:,None]*np.cos(ts)[None,:]
            lb=np.max(1/np.max(rad+f*f/np.pi*C,axis=1))
            v=max(1/G,test,lb)
            if wloc is None or v<wloc[0]: wloc=(v,f,p,1/G,test,lb)
    print(f'eps {eps}: min over f,p of max(Bang,test,localBang) = {wloc[0]:.4f} at f={wloc[1]:.2f}, p={wloc[2]:.3f} (Bang {wloc[3]:.4f}, test {wloc[4]:.4f}, local {wloc[5]:.4f})',flush=True)
    if worst is None or wloc[0]<worst[0]: worst=wloc+(eps,)
print('worst',worst,'pi/2',np.pi/2)
