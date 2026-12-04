#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof).
Polish a planar n-point cluster Q minimising the largest gap G(Q) (mod pi) of its binom(n,2) line directions,
by an epigraph formulation (minimise t subject to every gap <= t, with the cyclic order of the directions frozen
at the starting point) solved with SLSQP; prints K*G/pi, the sorted gaps (in units of pi/K) and Q.
Usage: python3 polish_d2.py n x1 y1 x2 y2 ...   (starting point, e.g. from log_directions_d2_60.txt)
"""
import sys, math, itertools
import numpy as np
from scipy.optimize import minimize
n = int(sys.argv[1]); z0 = np.array([float(a) for a in sys.argv[2:]]); K = n*(n-1)//2
pairs = list(itertools.combinations(range(n), 2))
def angles(z):
    Q = z.reshape(n, 2)
    return np.array([math.atan2(*(Q[j]-Q[i])[::-1]) % math.pi for i, j in pairs])
a0 = angles(z0); order = np.argsort(a0)
def gaps(z):
    a = angles(z)[order]
    # unwrap relative to the frozen order
    a = a[0] + np.mod(a - a[0], math.pi)
    return np.diff(np.concatenate([a, [a[0] + math.pi]]))
x0 = np.concatenate([z0, [np.max(gaps(z0))]])
cons = [{'type': 'ineq', 'fun': lambda x: x[-1] - gaps(x[:-1])},
        {'type': 'ineq', 'fun': lambda x: gaps(x[:-1]) - 1e-9},
        {'type': 'eq', 'fun': lambda x: np.array([x[0], x[1], x[2]-1.0, x[3]])}]  # normalise: q1=0, q2=(1,0)
# move the start into the normalisation
Q = z0.reshape(n, 2); Q = Q - Q[0]; v = Q[1]; R = np.array([[v[0], v[1]], [-v[1], v[0]]])/(v@v); Q = Q@R.T
z0 = Q.ravel(); a0 = angles(z0); order = np.argsort(a0); x0 = np.concatenate([z0, [np.max(gaps(z0))]])
r = minimize(lambda x: x[-1], x0, constraints=cons, method='SLSQP', options={'maxiter': 2000, 'ftol': 1e-15})
z = r.x[:-1]; g = gaps(z)
print("success", r.success, "K*G/pi =", K*np.max(g)/math.pi)
print("sorted gaps / (pi/K):", np.round(np.sort(g)*K/math.pi, 6).tolist())
print("Q =", np.round(z.reshape(n, 2), 8).tolist())
