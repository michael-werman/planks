#!/usr/bin/env python3
"""Experiments for NOTES.md (all FLOATING POINT). Usage: python3 -I run_two.py EXP   with EXP in
  additive   two equal additive clusters at +-0.5 e1: n^2 Phi, n^2 Psi, and rho_bb of the actual points (r = 1e-9)
  rotations  equally spaced direction sets with random rotations, several centre pairs, unequal sizes: Phi/Psi
  random     uniformly random direction sets: G, h_0.9, Phi/Psi
  parallel   parabola clusters whose largest gaps are parallel (vertical): rho_bb(points), Phi, Psi
  profile    shaped (non-uniform) direction profiles: Theorem C' prediction vs Phi; Voronoi-shaped profile vs uniform
  circle     constants of the circle bound (Proposition E) vs Tarski/P2 vs the fine-pencil asymptotics
"""
import math
import sys
import time
import os
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phi as PH  # noqa: E402

RB = PH.RB
C1, C2 = np.array([-0.5, 0.0]), np.array([0.5, 0.0])


def exp_additive():
    print('# two equal additive clusters (two-AP basis) at +-0.5 e1; directions pi j/N exactly (O2).')
    print('# n^2 Phi from B&B on the idealised lines (tol 1e-3); n^2 Psi = n^2 sin(pi/(2N)) R2; '
          'rho_bb on the actual points with r = 1e-9 (tol 1e-3) for m <= 32. Limit 8 pi R2 =', 8 * math.pi * PH.R2(C1, C2))
    R2 = PH.R2(C1, C2)
    for m in (8, 16, 32, 64, 128):
        n = 2 * m
        D, N = PH.additive_directions(m)
        t0 = time.time()
        L, x = PH.phi(C1, C2, D, D, tol=1e-3)
        tp = time.time() - t0
        psi = math.sin(math.pi / (2 * N)) * R2
        row = f'm={m:4d} N={N:5d}  n^2Phi={n*n*L:9.4f}  n^2Psi={n*n*psi:9.4f}  Phi/Psi={L/psi:.4f}  ' \
              f'(1-Phi/Psi)*N/pi... G={math.pi/N:.2e}  (1-ratio)/G={(1-L/psi)/(math.pi/N):6.2f}  x*={np.round(x,4)}  [{tp:.1f}s]'
        if m <= 32:
            import importlib.util, os
            spec = importlib.util.spec_from_file_location('families', os.path.join(os.path.dirname(RB.__file__), 'families.py'))
            F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
            P = F.tiny_clusters(n, 2, 1e-9, [tuple(C1), tuple(C2)])
            Lp, _ = RB.rho_bb(P, tol=1e-3)
            row += f'  rho_bb(points) n^2L={n*n*Lp:9.4f}'
        print(row, flush=True)


GEOMS = {
    'A: (-.5,0),(.5,0)': ((-0.5, 0.0), (0.5, 0.0)),
    'B: (-.1,0),(.1,0) close': ((-0.1, 0.0), (0.1, 0.0)),
    'C: (-.85,0),(.85,0) near bdry': ((-0.85, 0.0), (0.85, 0.0)),
    'D: (0,0),(.6,.3)': ((0.0, 0.0), (0.6, 0.3)),
    'E: (1,0) on bdry,(-.3,.2)': ((1.0, 0.0), (-0.3, 0.2)),
}


def exp_rotations():
    print('# equally spaced D1 (N directions), D2 (2N+1 directions), random rotations (rng seed 7); Phi by B&B tol 2e-3.')
    rng = np.random.default_rng(7)
    for name, (c1, c2) in GEOMS.items():
        c1, c2 = np.array(c1), np.array(c2)
        for N in (25, 50, 100, 200, 400):
            w1, w2 = rng.random(2) * math.pi
            D1, D2 = PH.equally_spaced(N, w1), PH.equally_spaced(2 * N + 1, w2)
            a1, a2 = math.sin(math.pi / (2 * N)), math.sin(math.pi / (2 * (2 * N + 1)))
            psi, xs = PH.psi(c1, c2, a1, a2)
            L, x = PH.phi(c1, c2, D1, D2, tol=2e-3)
            print(f'{name:32s} N={N:4d}  Phi/Psi={L/psi:.4f}  N*Psi={N*psi:.4f}  x_Phi={np.round(x,3)}  x_Psi={np.round(xs,3)}',
                  flush=True)


def exp_random():
    print('# D_j = N i.i.d. uniform directions (rng seed 11), centres +-0.5 e1. h_0.9 = covering radius of the 0.9-deep set.')
    rng = np.random.default_rng(11)
    for N in (50, 100, 200, 400, 800, 1600):
        for rep in range(2):
            D1, D2 = rng.random(N) * math.pi, rng.random(N) * math.pi
            G1, G2 = PH.largest_gap(D1), PH.largest_gap(D2)
            h1, h2 = PH.h_lambda(D1, 0.9), PH.h_lambda(D2, 0.9)
            psi, _ = PH.psi(C1, C2, math.sin(G1 / 2), math.sin(G2 / 2))
            psi_avg, _ = PH.psi(C1, C2, math.sin(math.pi / (2 * N)), math.sin(math.pi / (2 * N)))
            L, x = PH.phi(C1, C2, D1, D2, tol=2e-3)
            print(f'N={N:5d} rep={rep}  G*N/pi=({G1*N/math.pi:.2f},{G2*N/math.pi:.2f})  h_.9*N/pi=({h1*N/math.pi:.1f},{h2*N/math.pi:.1f})'
                  f'  Phi/Psi={L/psi:.4f}  Phi/Psi_uniform={L/psi_avg:.3f}', flush=True)


def parabola_cluster(M, b, r, c):
    """2M+1 points c + r (u, b u^2)/(1+b), u = t/M, t = -M..M: chord slopes b (t_i+t_j)/M cover all multiples of b/M
    with |slope| <= b(2M-1)/M; no chord is steeper than 2b."""
    u = np.arange(-M, M + 1) / M
    return np.stack([c[0] + r * u / (1 + b), c[1] + r * b * u * u / (1 + b)], 1)


def exp_parallel():
    print('# two parabola clusters (2M+1 points each, b = 2, r = 1e-9) at +-0.5 e1: every chord has |slope| < 4,')
    print('# so both largest gaps contain the vertical direction. rho_bb on the points (tol 1e-3); Psi with the largest gaps.')
    b = 2.0
    for M in (4, 8, 16, 32):
        P = np.vstack([parabola_cluster(M, b, 1e-9, C1), parabola_cluster(M, b, 1e-9, C2)])
        n = len(P)
        L, x = RB.rho_bb(P, tol=1e-3)
        sl = b * np.arange(-(2 * M - 1), 2 * M) / M
        D = np.arctan(sl)
        G = PH.largest_gap(D)
        psi, xs = PH.psi(C1, C2, math.sin(G / 2), math.sin(G / 2))
        Lphi, _ = PH.phi(C1, C2, D, D, tol=1e-3)
        print(f'M={M:3d} n={n:3d}  rho_bb={L:.5f}  Phi={Lphi:.5f}  Psi={psi:.4f}  rho/Psi={L/psi:.4f}  '
              f'n*rho={n*L:.3f}  n^2 rho={n*n*L:.2f}  G={G:.4f}  x*={np.round(x,3)}', flush=True)


def quantile_directions(density, N, ngrid=200000):
    """N directions in [0,pi) with local spacing ~ 1/(N density): psi_k = Q((k+1/2)/N), Q the inverse CDF."""
    t = (np.arange(ngrid) + 0.5) * math.pi / ngrid
    w = density(t)
    cdf = np.concatenate([[0.0], np.cumsum(w)]); cdf /= cdf[-1]
    tt = np.concatenate([[0.0], t + math.pi / (2 * ngrid)])
    q = (np.arange(N) + 0.5) / N
    return np.interp(q, cdf, tt)


def Fstar(c1, c2, g1, g2, ng=801, nb=20000):
    """max over B of min_j |x-c_j| g_j(dir(x-c_j))/2 (grid + boundary sampling, FLOATING POINT)."""
    xs = np.linspace(-1, 1, ng)
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    G = np.stack([X.ravel(), Y.ravel()], 1)
    G = G[np.hypot(G[:, 0], G[:, 1]) <= 1]
    t = np.linspace(0, 2 * math.pi, nb, endpoint=False)
    G = np.vstack([G, np.stack([np.cos(t), np.sin(t)], 1)])
    vals = []
    for c, g in ((c1, g1), (c2, g2)):
        v = G - c
        vals.append(np.hypot(v[:, 0], v[:, 1]) * g(np.mod(np.arctan2(v[:, 1], v[:, 0]), math.pi)) / 2)
    f = np.minimum(vals[0], vals[1])
    k = int(np.argmax(f))
    return f[k], G[k]


def exit_len(c, e, halfplane_sign):
    """distance from c along unit vector e to the boundary of A = B cap {sign*x_1 <= 0} (c in the interior of A)."""
    ce = c @ e
    t_disc = -ce + math.sqrt(ce * ce - (c @ c - 1))
    if halfplane_sign * e[0] > 1e-15:
        t_plane = -halfplane_sign * c[0] / (halfplane_sign * e[0])
        return min(t_disc, t_plane)
    return t_disc


def exp_profile():
    print('# (a) Theorem C\' check: shaped profiles, centres +-0.5 e1, N directions each with density proportional to 1/g.')
    c1, c2 = C1, C2
    profiles = {
        'g1 = 1 + 0.6 cos(2psi), g2 = 1 - 0.6 cos(2psi)': (lambda p: 1 + 0.6 * np.cos(2 * p), lambda p: 1 - 0.6 * np.cos(2 * p)),
        'g1 = g2 = 1 + 0.6 sin(2psi)': (lambda p: 1 + 0.6 * np.sin(2 * p), lambda p: 1 + 0.6 * np.sin(2 * p)),
    }
    for name, (g1, g2) in profiles.items():
        tt = np.linspace(0, math.pi, 200001)
        B1 = np.trapezoid(1 / g1(tt), tt); B2 = np.trapezoid(1 / g2(tt), tt)
        for N in (100, 400, 1600):
            D1 = quantile_directions(lambda p: 1 / g1(p), N)
            D2 = quantile_directions(lambda p: 1 / g2(p), N)
            F1, xF = Fstar(c1, c2, lambda p: g1(p) * B1 / N, lambda p: g2(p) * B2 / N)
            L, x = PH.phi(c1, c2, D1, D2, tol=2e-3)
            print(f'  {name}: N={N:5d}  N*Phi={N*L:.4f}  N*F*={N*F1:.4f}  Phi/F*={L/F1:.4f}  x_Phi={np.round(x,3)} x_F={np.round(xF,3)}',
                  flush=True)
    print('# (b) Voronoi-shaped profile: cluster j gets density proportional to l_j(psi) = max exit length from c_j of the')
    print('#     half-disc A_j (A_1 = {x1<=0}, A_2 = {x1>=0}) along +-e(psi). Prediction V* = int l_j / (2N); uniform V0 = pi R2/(2N).')
    tt = (np.arange(4000) + 0.5) * math.pi / 4000
    l1 = np.array([max(exit_len(c1, np.array([math.cos(p), math.sin(p)]), 1), exit_len(c1, -np.array([math.cos(p), math.sin(p)]), 1)) for p in tt])
    I1 = l1.sum() * math.pi / 4000
    R2 = PH.R2(c1, c2)
    print(f'  int_0^pi l_1 = {I1:.4f};  pi R2 = {math.pi*R2:.4f};  predicted ratio V*/V0 = {I1/(math.pi*R2):.4f}')

    def dens1(p):
        p = np.atleast_1d(p)
        return np.interp(np.mod(p, math.pi), tt, l1, period=math.pi)

    def dens2(p):  # mirror image x1 -> -x1: direction psi -> pi - psi
        return dens1(math.pi - np.atleast_1d(p))
    for N in (100, 400, 1600):
        D1 = quantile_directions(dens1, N)
        D2 = quantile_directions(dens2, N)
        L, x = PH.phi(c1, c2, D1, D2, tol=2e-3)
        Du = PH.equally_spaced(N, 0.0123)
        Lu, _ = PH.phi(c1, c2, Du, Du + 0.0456, tol=2e-3)
        print(f'  N={N:5d}: N*Phi(shaped)={N*L:.4f}  (pred N V* = {I1/2:.4f})   N*Phi(uniform)={N*Lu:.4f}  (pred N V0 = {math.pi*R2/2:.4f})'
              f'   shaped/uniform={L/Lu:.4f}', flush=True)


def exp_circle():
    print('# Proposition E constants (n^2 rho >= (pi - o(1)) / sum_j f_j^2/kappa_j, kappa_j = sqrt(1-|c_j|^2)) for two equal')
    print('# clusters, vs P2 (2/sum f_j^2 = 4) and vs the fine additive-pencil limit 8 pi R2 (Corollary C4).')
    for name, (c1, c2) in GEOMS.items():
        c1, c2 = np.array(c1), np.array(c2)
        k = [math.sqrt(max(0.0, 1 - c @ c)) for c in (c1, c2)]
        E = math.pi / (0.25 / k[0] + 0.25 / k[1]) if min(k) > 0 else 0.0
        R2 = PH.R2(c1, c2)
        print(f'  {name:32s} kappa=({k[0]:.3f},{k[1]:.3f})  circle bound {E:6.3f}   P2 4.000   fine (pi per pair, any fine D) '
              f'{4*math.pi*R2:6.3f}   additive limit 8piR2 {8*math.pi*R2:6.3f}')


if __name__ == '__main__':
    print('# python', sys.version.split()[0], 'numpy', np.__version__, '  FLOATING POINT')
    {'additive': exp_additive, 'rotations': exp_rotations, 'random': exp_random, 'parallel': exp_parallel,
     'profile': exp_profile, 'circle': exp_circle}[sys.argv[1]]()
