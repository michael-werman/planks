#!/usr/bin/env python3
"""FLOATING POINT search (not a proof): does the Helly reduction (local_lemma.md) survive caps with t_i <= 0?
Looks for unit c_1..c_4, t_i in (-1,1) with: centres in an open hemisphere (h = max_z min <z,c_i> > 0),
every three caps meeting (tau_T >= 0), but the four caps not meeting (wm < 0). Maximises
phi = min(h, min_T tau_T, -wm); phi > 0 is a counterexample (necessarily with some t_i <= 0).
Optional constraint 'nneg=k': exactly the first k caps have t <= 0 (t_i = -|.|), the others t > 0.
Usage: python3 helly_neg.py nneg seed maxiter"""
import sys, math, numpy as np
from scipy.optimize import differential_evolution
from helly_rules import capmargin

def unpack(z, nneg):
    C = z[:12].reshape(4, 3); n = np.linalg.norm(C, axis=1)
    if n.min() < 1e-6: return None, None
    C = C / n[:, None]; t = np.tanh(z[12:])
    t = np.array([-abs(t[i]) if i < nneg else abs(t[i]) for i in range(4)])
    return C, t

def phi(z, nneg, full=False):
    C, t = unpack(z, nneg)
    if C is None: return 10.0
    h = capmargin(C, np.zeros(4))
    tau = [capmargin(C[[j for j in range(4) if j != i]], t[[j for j in range(4) if j != i]]) for i in range(4)]
    wm = capmargin(C, t); v = min(h, min(tau), -wm)
    if full: return dict(phi=v, h=h, tau=np.round(tau, 5).tolist(), wm=wm, t=np.round(t, 4).tolist(), C=np.round(C, 4).tolist())
    return -v

if __name__ == '__main__':
    nneg, seed, maxiter = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = differential_evolution(phi, [(-1, 1)] * 12 + [(-3, 3)] * 4, args=(nneg,), seed=seed, maxiter=maxiter,
                                 popsize=15, polish=False, tol=1e-12)
    print(f'nneg={nneg} seed={seed}: best phi = {-res.fun:.5f}', phi(res.x, nneg, True), flush=True)
