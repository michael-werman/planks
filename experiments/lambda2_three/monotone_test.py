# FLOATING POINT: does pushing vertices radially to the circle never increase the circle-rho / rho?
import numpy as np
from rho import rho, lines_of, fmin, candidates
def rho_circ(P):
    L=lines_of(P); C=candidates(L); C=C[np.abs(np.hypot(C[:,0],C[:,1])-1)<1e-9]; return fmin(L,C).max()
rng=np.random.default_rng(0); worst=(9,None); worst2=(9,None)
for _ in range(20000):
    r=np.sqrt(rng.random(3)); t=rng.random(3)*2*np.pi
    P=np.c_[r*np.cos(t),r*np.sin(t)]; Q=np.c_[np.cos(t),np.sin(t)]
    d=rho_circ(P)-rho_circ(Q); d2=rho(P)-rho(Q)
    if d<worst[0]: worst=(d,P)
    if d2<worst2[0]: worst2=(d2,P)
print('FLOATING POINT radial push: min of rho_circ(P)-rho_circ(push P) = %.4f ; min of rho(P)-rho(push P) = %.4f'%(worst[0],worst2[0]))
