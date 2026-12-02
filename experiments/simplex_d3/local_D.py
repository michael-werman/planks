#!/usr/bin/env python3
"""FLOATING POINT. First-order behaviour of rho near the extremal limit for d = 3 (clusters around a central line).
Vertices p_k(r) = t_k w + r e_k (w = e_3, e_k in w-perp = C). The facet plane opposite vertex i tends to span(w, z_i),
z_i = sum_{k != i} c^i_k e_k, c^i_k = 1/prod_{l != i,k}(t_k - t_l) (Lemma lem:B-lemma2-flats). The map e -> z kills the
complex-affine lifts e_k = alpha + beta t_k, so z lies in a 2-dim complex subspace; evenly spaced directions
arg z_i = phi0 + i pi/4 (mod pi) are possible only for special phi0 (found as zeros of the smallest singular value of the
real 4x8 system Im(z_i e^{-i phi_i}) = 0, beyond the 4-dim affine kernel). For such phi0, e = e0 + alpha + beta t
(e0 the extra kernel vector, normalised), and D(t, alpha, beta) = lim (rho(r) - sin(pi/8))/r, estimated at r = 1e-5,
is minimised over alpha, beta in C (Nelder-Mead from several starts).
Usage: python3 local_D.py samples seed"""
import sys, math, numpy as np
from scipy.optimize import minimize, brentq
from rho_fast import rho
CONJ = math.sin(math.pi / 8)
def cmat(t):
    C = np.zeros((4, 4))
    for i in range(4):
        for k in range(4):
            if k != i: C[i, k] = 1 / np.prod([t[k] - t[l] for l in range(4) if l not in (i, k)])
    return C
def realsys(t, phi0):
    C = cmat(t); ph = phi0 + np.arange(4) * math.pi / 4
    # unknowns (x_0..x_3, y_0..y_3), e = x + i y; Im(z_i e^{-i ph_i}) = sum_k C_ik (y_k cos ph_i - x_k sin ph_i)
    return np.hstack([-C * np.sin(ph)[:, None], C * np.cos(ph)[:, None]])
def sing4(t, phi0):
    return np.linalg.svd(realsys(t, phi0), compute_uv=False)[3]
def det4(t, phi0):
    # signed proxy: determinant of the 4x4 system restricted to a complement of the affine kernel
    A = realsys(t, phi0)
    K = np.zeros((8, 4)); K[:4, 0] = 1; K[:4, 1] = t; K[4:, 2] = 1; K[4:, 3] = t      # affine kernel (alpha, beta real/imag)
    Q = np.linalg.svd(K)[0][:, 4:]                                                   # complement
    return np.linalg.det(A @ Q)
def phi0_roots(t):
    g = np.linspace(0, math.pi / 4, 721); v = [det4(t, p) for p in g]; out = []
    for a, b, fa, fb in zip(g, g[1:], v, v[1:]):
        if fa == 0: out.append(a)
        elif fa * fb < 0: out.append(brentq(lambda p: det4(t, p), a, b, xtol=1e-14))
    return out
def e0_for(t, phi0):
    A = realsys(t, phi0)
    K = np.zeros((8, 4)); K[:4, 0] = 1; K[:4, 1] = t; K[4:, 2] = 1; K[4:, 3] = t
    Q = np.linalg.svd(K)[0][:, 4:]
    v = np.linalg.svd(A @ Q)[2][-1]
    x = Q @ v
    return x[:4] + 1j * x[4:]
def D(t, e0, ab, r=1e-5):
    a = ab[0] + 1j * ab[1]; b = ab[2] + 1j * ab[3]
    e = e0 + a + b * t
    P = np.column_stack([r * e.real, r * e.imag, t])
    if np.any(np.linalg.norm(P, axis=1) > 1): return 1e3
    return (rho(P) - CONJ) / r
def t_roots(t3):
    """t4 in (-0.999, 0.999) with det4((t1,t2,t3,t4), 0) = 0 (evenly spaced limits possible; phi0 is a symmetry)."""
    f = lambda x: det4(np.array(list(t3) + [x]), 0.0)
    g = np.linspace(-0.999, 0.999, 4001); out = []
    v = [f(x) if np.min(np.abs(np.array(t3) - x)) > 1e-3 else np.nan for x in g]
    for a, b, fa, fb in zip(g, g[1:], v, v[1:]):
        if np.isfinite(fa) and np.isfinite(fb) and fa * fb < 0:
            x = brentq(f, a, b, xtol=1e-15)
            if np.min(np.abs(np.array(t3) - x)) > 0.02 and abs(f(x)) < 1e-8 * (1 + abs(f(a))): out.append(x)
    return out
if __name__ == '__main__':
    n, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(seed)
    print('# FLOATING POINT; D = (rho(r) - sin(pi/8))/r at r = 1e-5; e0 normalised to |e0| = 1; min over alpha, beta')
    rows = []
    for it in range(n):
        t3 = np.sort(rng.uniform(-0.999, 0.999, 3))
        for x in t_roots(t3):
            t = np.append(t3, x)
            e0 = e0_for(t, 0.0); e0 = e0 / np.linalg.norm(e0)
            z = cmat(t) @ e0
            ang = np.sort(np.mod(np.angle(z), math.pi)); gaps = np.diff(np.append(ang, ang[0] + math.pi))
            if np.max(np.abs(gaps - math.pi / 4)) > 1e-6: continue
            best = None
            for st in [np.zeros(4)] + [rng.normal(scale=0.5, size=4) for _ in range(3)]:
                res = minimize(lambda ab: D(t, e0, ab), st, method='Nelder-Mead',
                               options=dict(maxfev=3000, xatol=1e-8, fatol=1e-10))
                if best is None or res.fun < best.fun: best = res
            rows.append((best.fun, D(t, e0, np.zeros(4)), t, best.x))
    rows.sort(key=lambda x: x[0])
    for mn, d0, t, ab in rows[:10]:
        print('minD=%.5f D(alpha=beta=0)=%.5f t=%s ab=%s' % (mn, d0, np.round(t, 4).tolist(), np.round(ab, 3).tolist()))
    m = np.array([r[0] for r in rows])
    print('# %d cases on the hypersurface: min over alpha,beta of D: overall min %.5f, quartiles %s' % (len(m), m.min(), np.round(np.percentile(m, [25, 50, 75]), 4).tolist()))
