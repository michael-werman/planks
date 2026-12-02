#!/usr/bin/env python3
"""FLOATING POINT. Check of the first-order formula near the extremal limit (d = 3):
 D = (1/2) max(|mu2-mu1|, |mu3-mu2|, |mu4-mu3|, |mu4+mu1|),
mu_i = lim m_i(r)/r the first-order offsets, with the facet normals oriented so that their horizontal angles lie in
[0, pi) and numbered by increasing angle. Translating by r*alpha adds <n_i, alpha> to mu_i; min over alpha of D is a
small LP (here by Nelder-Mead on the max of abs)."""
import math, numpy as np
from scipy.optimize import minimize
from rho_fast import rho, facets
from local_D import cmat, e0_for, t_roots, D as D_num
CONJ = math.sin(math.pi / 8)
def first_order(t, e, r=1e-7):
    P = np.column_stack([r * e.real, r * e.imag, t])
    U, m = facets(P)
    ang = np.arctan2(U[:, 1], U[:, 0])
    flip = (ang < 0) | (ang >= math.pi)
    U[flip] *= -1; m[flip] *= -1
    ang = np.mod(np.arctan2(U[:, 1], U[:, 0]), math.pi)
    order = np.argsort(ang)
    return U[order, :2] / np.linalg.norm(U[order, :2], axis=1)[:, None], m[order] / r, ang[order]
def D_formula(mu):
    return 0.5 * max(abs(mu[1] - mu[0]), abs(mu[2] - mu[1]), abs(mu[3] - mu[2]), abs(mu[3] + mu[0]))
if __name__ == '__main__':
    rng = np.random.default_rng(1); rows = []
    while len(rows) < 12:
        t3 = np.sort(rng.uniform(-0.999, 0.999, 3))
        for x in t_roots(t3):
            t = np.append(t3, x); e0 = e0_for(t, 0.0); e0 /= np.linalg.norm(e0)
            e0 = e0 * np.exp(0.3137j)   # generic rotation: no normal at angle 0 mod pi (orientation ambiguity)
            n, mu, ang = first_order(t, e0)
            gaps = np.diff(np.append(ang, ang[0] + math.pi))
            if np.max(np.abs(gaps - math.pi / 4)) > 1e-5: continue
            for ab in (np.zeros(4), rng.normal(scale=0.4, size=4)):
                e = e0 + (ab[0] + 1j * ab[1]) + (ab[2] + 1j * ab[3]) * t
                n2, mu2, _ = first_order(t, e)
                P = np.column_stack([1e-6 * e.real, 1e-6 * e.imag, t])
                rows.append(((rho(P) - CONJ) / 1e-6, D_formula(mu2)))
    for a, b in rows: print('numerical D %.5f   formula %.5f   diff %.1e' % (a, b, a - b))
