#!/usr/bin/env python3
"""FLOATING POINT. For a FIXED multiset U of unit normals in the plane, eps*(U) = min over offsets m of the covering
radius of the lines {<x,u_i> = m_i} in the unit disc.  Bang's sign argument gives eps*(U) >= 1/R(Z(U)).  Question:
is this sharp for every U (then no normals-only argument could beat Bang's sign argument)?  Multistart Nelder-Mead
over the offsets, so the values are upper bounds for eps*(U) (a local search).
Usage: python3 fixed_normals.py > log_fixed_normals.txt
"""
import math
import numpy as np
from scipy.optimize import minimize
from common import rho_planes, zono_R


def eps_star(U, rng, starts=40):
    k = len(U)
    best = math.inf
    f = lambda m: rho_planes(U, m)
    inits = [np.linspace(-1, 1, k + 2)[1:-1] * s for s in (0.0, 0.5, 1.0)]
    inits += [rng.uniform(-0.9, 0.9, k) * rng.choice([0.3, 1.0]) for _ in range(starts)]
    for m0 in inits:
        r = minimize(f, m0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 6000})
        r = minimize(f, r.x, method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 6000})
        best = min(best, r.fun)
    return best


def U_of(angles):
    a = np.asarray(angles, float)
    return np.stack([np.cos(a), np.sin(a)], 1)


def eps_star_two(beta):
    """k = 2 normals at angle beta: multistart from a 15 x 15 grid of offsets."""
    U = U_of([beta / 2, -beta / 2])
    f = lambda m: rho_planes(U, m)
    best = math.inf
    for m1 in np.linspace(-1, 1, 15):
        for m2 in np.linspace(-1, 1, 15):
            r = minimize(f, [m1, m2], method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-13})
            best = min(best, r.fun)
    return best, zono_R(U)


def main():
    rng = np.random.default_rng(5)
    print('# FLOATING POINT (local search: eps* values are upper bounds)')
    print('# k = 2 normals at angle beta; candidates: crossing at the centre cos(beta/2), two bands (1+sin(beta/2))/2')
    for bdeg in (5, 10, 20, 40, 60, 80, 90):
        b = math.radians(bdeg)
        e, R = eps_star_two(b)
        print('beta=%2d deg eps*~%.6f 1/R=%.6f eps*R=%.5f  cos(b/2)=%.6f (1+sin(b/2))/2=%.6f'
              % (bdeg, e, 1 / R, e * R, math.cos(b / 2), (1 + math.sin(b / 2)) / 2))
    print('# two families of 2 parallel normals at angles +-alpha')
    for adeg in (2, 5, 10, 20, 30, 45):
        a = math.radians(adeg)
        U = U_of([a, a, -a, -a])
        e = eps_star(U, rng); R = zono_R(U)
        print('alpha=%2d deg  eps*~%.6f  1/R=%.6f  eps*R=%.5f  (two contiguous bands: (1+sin a)/4=%.6f)'
              % (adeg, e, 1 / R, e * R, (1 + math.sin(a)) / 4))
    print('# examples with known structure')
    for name, ang in [('regular pencil K=4', [math.pi * (j + .5) / 4 for j in range(4)]),
                      ('square normals', [0, 0, math.pi / 2, math.pi / 2, math.pi / 4, -math.pi / 4]),
                      ('{e1,e1,e2}', [0, 0, math.pi / 2]),
                      ('three normals 0,10,20 deg', [0, math.radians(10), math.radians(20)])]:
        U = U_of(ang)
        e = eps_star(U, rng); R = zono_R(U)
        print('%-28s eps*~%.6f 1/R=%.6f eps*R=%.5f' % (name, e, 1 / R, e * R))
    print('# random normals')
    for k in (3, 4, 5):
        vals = []
        for _ in range(12):
            U = U_of(rng.uniform(0, math.pi, k))
            vals.append(eps_star(U, rng, starts=25) * zono_R(U))
        vals = np.array(vals)
        print('k=%d eps*R over 12 random U: min %.4f median %.4f max %.4f' % (k, vals.min(), np.median(vals), vals.max()))


if __name__ == '__main__':
    main()
