#!/usr/bin/env python3
"""FLOATING POINT. Spectra of M = sum_F u_F u_F^T and the zonotope radius R(Z) = max_v sum_F |<u_F,v>| for known good
configurations.  Columns:
  K        number of d-subsets (= number of spanned hyperplanes with multiplicity when no subset is dependent)
  rho      covering radius (common.rho_planes)
  K*rho    Bang's bound says >= 1
  R        zonotope circumradius; Bang's sign argument says rho*R >= 1
  rho*R    'Bang efficiency' (1 = Bang's sign argument is sharp for this configuration)
  R/K      mean of cos(psi) for the best Bang direction (1 - R/K = mean tilt)
  CS/R     sqrt(K lambda_1(M)) / R  (>= 1; slack of the Cauchy-Schwarz/matrix bound)
  spec/K   eigenvalues of M divided by K
Usage: python3 configs.py > log_configs.txt
"""
import itertools, json, math, os
import numpy as np
from scipy.optimize import minimize_scalar
from common import hyperplanes, rho_planes, zono_R, M_spectrum

HERE = os.path.dirname(os.path.abspath(__file__))


def report(name, P=None, U=None, m=None):
    if P is not None:
        U, m, dep = hyperplanes(P)
        n, d = np.asarray(P).shape
        K = math.comb(n, d)
    else:
        dep = 0
        K = len(U)
    rho = rho_planes(U, m)
    R = zono_R(U)
    lam = M_spectrum(U)
    cs = math.sqrt(K * lam[0]) / R
    print('%-34s K=%3d dep=%d rho=%.6f K*rho=%.4f R=%.5f rho*R=%.6f R/K=%.4f CS/R=%.4f spec/K=%s'
          % (name, K, dep, rho, K * rho, R, rho * R, R / K, cs, np.array2string(lam / K, precision=4)))
    return rho, R, lam


def moment_curve(thetas, d, s, eta=None):
    x = -1 / np.tan(np.asarray(thetas))
    if eta is None:
        mx = max(np.linalg.norm([xk ** e for e in range(1, d - 1)]) for xk in x) if d > 2 else 1.0
        eta = 0.5 / max(mx, 1e-9)
    pts = []
    for xk in x:
        z = s / (1j - xk)
        base = [eta * xk ** e for e in range(1, d - 1)]
        pts.append(base + [z.real, z.imag])
    return np.array(pts)


def additive_basis(n, d, Nmax):
    """largest N <= Nmax with an n-subset of Z_N whose d-sums of distinct elements cover Z_N (brute force, small)."""
    for N in range(Nmax, n - 1, -1):
        for B in itertools.combinations(range(1, N), n - 1):
            B = (0,) + B
            sums = {sum(c) % N for c in itertools.combinations(B, d)}
            if len(sums) == N:
                return N, B
    return None


def regular_polygon_best(n):
    def f(r):
        P = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]
        return rho_planes(*hyperplanes(P)[:2])
    best = min((minimize_scalar(f, bounds=(a, b), method='bounded', options={'xatol': 1e-12})
                for a, b in [(0.01, 0.3), (0.3, 0.6), (0.6, 1.0)]), key=lambda r: r.fun)
    r = best.x
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)], r


def main():
    print('# FLOATING POINT. d = 2')
    for K in (3, 6, 10, 28):
        th = np.pi * (np.arange(K) + 0.5) / K
        U = np.stack([np.cos(th), np.sin(th)], 1)
        report('regular central pencil K=%d' % K, U=U, m=np.zeros(K))
    tri = [(math.cos(2 * k * math.pi / 3 + math.pi / 2), math.sin(2 * k * math.pi / 3 + math.pi / 2)) for k in range(3)]
    report('inscribed equilateral triangle', tri)
    ell = 1e-4
    report('tiny boundary triangle l=1e-4', [(1 - ell, 0), (1, 0), (1 - ell / 2, ell / (2 * math.sqrt(3)))])
    report('moment-curve triangle s=1e-4', moment_curve(np.pi * (np.arange(3) + 0.5) / 3, 2, 1e-4))
    h = 1 / math.sqrt(10 + 4 * math.sqrt(2))
    report('square n=4', [(h, h), (-h, h), (h, -h), (-h, -h)])
    for n in range(4, 8):
        res = additive_basis(n, 2, math.comb(n, 2))
        N, B = res
        th = np.pi * np.array(B) / N + 0.5 * np.pi / N / 2
        report('additive cluster n=%d N=%d s=1e-4' % (n, N), moment_curve(th, 2, 1e-4))
    for n in range(5, 11):
        P, r = regular_polygon_best(n)
        report('regular %d-gon r=%.5f' % (n, r), P)
    for n in (5, 6, 7):
        fn = os.path.join(HERE, '..', 'd2_small_n', 'result_n%d.json' % n)
        if os.path.exists(fn):
            dat = json.load(open(fn))
            report('d2_small_n best n=%d (%s)' % (n, dat['how'][:12]), np.array(dat['points']))
    print('# FLOATING POINT. d = 3')
    a = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
    report('inscribed regular tetrahedron', a)
    for s in (1e-2, 1e-4):
        report('moment-curve tetrahedron s=%g' % s, moment_curve(np.pi * (np.arange(4) + 0.5) / 4, 3, s))
    th = np.pi * (np.arange(4) + 0.5) / 4
    U = np.stack([np.cos(th), np.sin(th), 0 * th], 1)
    report('regular central pencil K=4, d=3', U=U, m=np.zeros(4))
    res = additive_basis(5, 3, 10)
    N, B = res
    report('additive cluster d=3 n=5 N=%d s=1e-4' % N, moment_curve(np.pi * np.array(B) / N + 0.1 / N, 3, 1e-4))
    rng = np.random.default_rng(0)
    print('# random tetrahedra (uniform in ball), quantiles of rho*R and K*rho')
    vals = []
    for _ in range(300):
        P = rng.normal(size=(4, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
        P *= rng.uniform(0, 1, (4, 1)) ** (1 / 3)
        U, m, _ = hyperplanes(P)
        r = rho_planes(U, m); R = zono_R(U)
        vals.append((r * R, 4 * r))
    vals = np.array(vals)
    print('rho*R quantiles 0,.1,.5,.9,1:', np.quantile(vals[:, 0], [0, .1, .5, .9, 1]).round(4))
    print('K*rho quantiles 0,.1,.5,.9,1:', np.quantile(vals[:, 1], [0, .1, .5, .9, 1]).round(4))


if __name__ == '__main__':
    main()
