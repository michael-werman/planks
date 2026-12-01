# FLOATING POINT: three concurrent lines through Q=(0,-q): minimise rho over the three directions, for q in [0,1].
import numpy as np
from scipy.optimize import minimize
from rho import fmin, candidates
def lines(q,ang):
    Q=np.array([0,-q]); L=[]
    for a in ang:
        u=np.array([-np.sin(a),np.cos(a)]); L.append((u,u@Q))
    return L
def rho_c(q,ang):
    L=lines(q,ang); C=candidates(L); return fmin(L,C).max()
rng=np.random.default_rng(1)
for q in np.linspace(0,1,11):
    best=9
    for _ in range(60):
        z=rng.random(3)*np.pi
        o=minimize(lambda a:rho_c(q,a),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14))
        if o.fun<best: best=o.fun; arg=np.sort(np.degrees(o.x)%180)
    print('FLOATING POINT concurrent at depth q=%.1f: min rho %.9f, directions(deg) %s'%(q,best,np.round(arg,3)))
