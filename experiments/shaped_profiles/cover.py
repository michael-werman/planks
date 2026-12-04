#!/usr/bin/env python3
"""Profile functionals for two tiny clusters at c1, c2 (default +-0.5 e1). Everything here is FLOATING POINT.

Normalisation (NOTES.md, Section 1): a cluster of m points has normalised local-gap profile gamma(psi) = m^2 x (local
largest gap of its direction set near psi), and budget beta = int_0^pi dpsi / gamma (= limit of N/m^2 for profiles
whose gaps are locally equal). For two clusters of m = n/2 points each, Theorem C' + Lemma R of
../two_clusters/NOTES.md give
    n^2 rho -> 2 T,   T = T(gamma_1, gamma_2) = max_{x in B} min_j |x - c_j| gamma_j(dir(x - c_j)).
Cover form (F3): for a cover B = A_1 u A_2 with reach functions l_j, gamma_j = T / l_j has budget int l_j / T, so with
budget beta for both clusters the best value is  n^2 rho -> 2 min_cover max_j int_0^pi l_j / beta.

Commands:
  python3 -I cover.py voronoi     int l_1 for the Voronoi cover; uniform / Voronoi values at beta = 1/4 and 1/2
  python3 -I cover.py mobius      best profile in the affine (Moebius) family at beta = 1/4
  python3 -I cover.py iterate     fixed-point / local search for better covers than Voronoi (symmetric)
  python3 -I cover.py iterate_asym   the same without symmetry constraints
  python3 -I cover.py families    parabola / hyperbola (conic) profiles with holes, budget 1/4
"""
import math
import sys
import numpy as np

C1 = np.array([-0.5, 0.0])
C2 = np.array([0.5, 0.0])


def sample_B(ng=601, nb=20000):
    xs = np.linspace(-1, 1, ng)
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    G = np.stack([X.ravel(), Y.ravel()], 1)
    G = G[np.hypot(G[:, 0], G[:, 1]) <= 1]
    t = np.linspace(0, 2 * math.pi, nb, endpoint=False)
    return np.vstack([G, np.stack([np.cos(t), np.sin(t)], 1)])


def polar(G, c):
    v = G - c
    return np.hypot(v[:, 0], v[:, 1]), np.mod(np.arctan2(v[:, 1], v[:, 0]), math.pi)


def T_value(G, gam1, gam2, c1=C1, c2=C2):
    d1, p1 = polar(G, c1)
    d2, p2 = polar(G, c2)
    f = np.minimum(d1 * gam1(p1), d2 * gam2(p2))
    k = int(np.argmax(f))
    return float(f[k]), G[k]


def exit_len(c, e, sign):
    """distance from c along unit e to the boundary of B cap {sign * x_1 <= 0}."""
    ce = c @ e
    t_disc = -ce + math.sqrt(ce * ce - (c @ c - 1))
    if sign * e[0] > 1e-15:
        return min(t_disc, -sign * c[0] / (sign * e[0]))
    return t_disc


def voronoi_l1(M=20000):
    tt = (np.arange(M) + 0.5) * math.pi / M
    l1 = np.array([max(exit_len(C1, np.array([math.cos(p), math.sin(p)]), 1),
                       exit_len(C1, -np.array([math.cos(p), math.sin(p)]), 1)) for p in tt])
    return tt, l1


def periodic_interp(tt, vals):
    return lambda p: np.interp(np.mod(p, math.pi), tt, vals, period=math.pi)


def cmd_voronoi():
    tt, l1 = voronoi_l1()
    I1 = l1.mean() * math.pi
    R2 = math.sqrt(1.25)
    print(f'int_0^pi l_1 (Voronoi) = {I1:.6f};  pi R2 = {math.pi * R2:.6f};  ratio = {I1 / (math.pi * R2):.5f}')
    for beta, name in ((0.25, 'beta = 1/4 (additive budget)'), (0.5, 'beta = 1/2 (all pairs distinct)')):
        print(f'  {name}: uniform 2 pi R2 / beta = {2 * math.pi * R2 / beta:.4f};  Voronoi-shaped 2 int l / beta = {2 * I1 / beta:.4f}')
    # direct check of T for the Voronoi-shaped profile with beta = 1/4: gamma_j = T0 / l_j, T0 = int l / beta
    G = sample_B()
    T0 = I1 / 0.25
    g1 = periodic_interp(tt, T0 / l1)
    g2 = lambda p: g1(math.pi - np.asarray(p))  # mirror x1 -> -x1
    T, x = T_value(G, g1, g2)
    print(f'  check: grid max T = {T:.4f} (expected T0 = {T0:.4f}), n^2 rho -> 2T = {2 * T:.4f}, argmax {np.round(x, 3)}')


def mobius(lam, psi0, beta=0.25):
    """profile of an affine image of a uniform (additive) cluster: gamma = (pi/beta)(lam cos^2 + sin^2/lam)(psi - psi0)."""
    return lambda p: (math.pi / beta) * (lam * np.cos(np.asarray(p) - psi0) ** 2 + np.sin(np.asarray(p) - psi0) ** 2 / lam)


def cmd_mobius():
    G = sample_B(ng=401, nb=8000)
    best = None
    for psi0 in np.linspace(0, math.pi, 37)[:-1]:
        for lam in np.exp(np.linspace(-1.2, 1.2, 49)):
            g1 = mobius(lam, psi0)
            g2 = mobius(lam, math.pi - psi0)  # mirror image
            T, _ = T_value(G, g1, g2)
            if best is None or T < best[0]:
                best = (T, lam, psi0)
    T, lam, psi0 = best
    # refine
    for _ in range(3):
        for psi0_ in psi0 + np.linspace(-0.05, 0.05, 11):
            for lam_ in lam * np.exp(np.linspace(-0.05, 0.05, 11)):
                T_, _ = T_value(G, mobius(lam_, psi0_), mobius(lam_, math.pi - psi0_))
                if T_ < T:
                    T, lam, psi0 = T_, lam_, psi0_
    Gf = sample_B()
    T, x = T_value(Gf, mobius(lam, psi0), mobius(lam, math.pi - psi0))
    print(f'Moebius family (mirror-symmetric pair), beta = 1/4: best lam = {lam:.4f}, psi0 = {psi0:.4f} rad;'
          f'  n^2 rho -> 2T = {2 * T:.4f}  (uniform 8 pi R2 = {8 * math.pi * math.sqrt(1.25):.4f})  argmax {np.round(x, 3)}')


# ---------------------------------------------------------------- conic families with holes
BIG = 1e9


def parabola_profile(S, psi0, beta=0.25):
    """points (u, u^2) with u in an additive (two-AP) set: chord slopes form an AP in [-S, S] (in the frame rotated by
    psi0). Local gap (2S/N) cos^2(psi - psi0) for |tan(psi - psi0)| <= S, macroscopic hole elsewhere. With
    N = m^2/4: gamma = 8 S cos^2 on the arc (budget 1/4), +infinity (hole) off it."""
    def g(p):
        a = np.asarray(p) - psi0
        c2 = np.cos(a) ** 2
        on = np.abs(np.tan(a)) <= S
        return np.where(on, (2 * S / beta) * c2, BIG)
    return g


def hyperbola_profile(Lam, psi0, beta=0.25):
    """points (t, 1/t), t = q^k (one branch), k in an additive set: chord slopes -q^{-(k+k')}, uniform in log|slope|
    on |log|tan(psi - psi0)|| <= Lam (one quadrant). gamma = c |sin 2(psi - psi0)| with int dpsi/gamma = Lam/c = beta;
    hole (+infinity) elsewhere."""
    def g(p):
        a = np.mod(np.asarray(p) - psi0, math.pi)
        on = (a > 0) & (a < math.pi / 2)
        lt = np.log(np.abs(np.tan(np.where(on, a, 0.5))))
        on &= np.abs(lt) <= Lam
        return np.where(on, (Lam / beta) * np.abs(np.sin(2 * a)), BIG)
    return g


def cmd_families():
    G = sample_B(ng=301, nb=6000)
    print('# conic families at budget 1/4, mirror-symmetric pair (cluster 2 = mirror image), n^2 rho -> 2T. FLOATING POINT')
    for name, fam, pars in (('parabola (slope-uniform, hole)', parabola_profile, np.exp(np.linspace(-1.5, 2.5, 41))),
                            ('hyperbola one branch (log-slope-uniform, hole)', hyperbola_profile, np.linspace(0.2, 4, 39))):
        best = None
        for psi0 in np.linspace(0, math.pi, 73)[:-1]:
            for a in pars:
                T, _ = T_value(G, fam(a, psi0), fam(a, math.pi - psi0))
                if best is None or T < best[0]:
                    best = (T, a, psi0)
        T, a, psi0 = best
        T, x = T_value(sample_B(), fam(a, psi0), fam(a, math.pi - psi0))
        print(f'  {name}: best parameter {a:.3f}, psi0 = {psi0:.3f};  2T = {2 * T:.3f}  argmax {np.round(x, 3)}')


# ---------------------------------------------------------------- cover optimisation
def cover_data(ng=501, nb=12000, M=720):
    G = sample_B(ng, nb)
    d1, p1 = polar(G, C1)
    d2, p2 = polar(G, C2)
    b1 = np.minimum((p1 / math.pi * M).astype(int), M - 1)
    b2 = np.minimum((p2 / math.pi * M).astype(int), M - 1)
    return G, d1, b1, d2, b2, M


def reach(d, b, mask, M):
    out = np.zeros(M)
    np.maximum.at(out, b[mask], d[mask])
    return out


def cmd_iterate_asym(seed=9, sweeps=6000):
    """as cmd_iterate, but w_1, w_2 independent and no x-axis symmetry (asymmetric covers allowed)."""
    G, d1, b1, d2, b2, M = cover_data()
    def evaluate(w1, w2):
        in1 = d1 * w1[b1] <= d2 * w2[b2]
        l1 = reach(d1, b1, in1, M)
        l2 = reach(d2, b2, ~in1, M)
        return max(l1.mean(), l2.mean()) * math.pi
    w = [np.ones(M), np.ones(M)]
    J = evaluate(*w)
    print(f'Voronoi (grid): {J:.5f}', flush=True)
    rng = np.random.default_rng(seed)
    for sweep in range(sweeps):
        j = rng.integers(2)
        k = rng.integers(M)
        width = rng.integers(1, 60)
        idx = (k + np.arange(-width, width + 1)) % M
        wt = [w[0].copy(), w[1].copy()]
        wt[j][idx] *= math.exp(rng.normal(0, 0.2))
        Jt = evaluate(*wt)
        if Jt < J:
            J, w = Jt, wt
        if sweep % 1000 == 0:
            print(f'  sweep {sweep}: {J:.5f}', flush=True)
    print(f'best asymmetric weighted-Voronoi cover found: max_j int l_j = {J:.5f};  8 J = {8 * J:.4f}')


def cmd_iterate():
    """Heuristic search over covers. Parametrise A_1 = {x : |x - c_1| w_1(dir_1) <= |x - c_2| w_2(dir_2)} (weighted
    'Voronoi' partitions, w_j > 0 on M bins), A_2 = complement; objective max_j int l_j. Start w = 1 (Voronoi); then
    (i) the fixed-point map w_j <- 1/l_j(A) and (ii) random multiplicative local search on w (mirror-symmetric:
    w_2(psi) = w_1(pi - psi), and also symmetric under psi -> -psi)."""
    G, d1, b1, d2, b2, M = cover_data()
    mirror = (M - 1) - np.arange(M)          # bin of pi - psi
    def evaluate(w1):
        w2 = w1[mirror]
        in1 = d1 * w1[b1] <= d2 * w2[b2]
        l1 = reach(d1, b1, in1, M)
        l2 = reach(d2, b2, ~in1, M)
        return max(l1.mean(), l2.mean()) * math.pi, l1, l2
    w = np.ones(M)
    J, l1, l2 = evaluate(w)
    print(f'Voronoi (grid, M={M} bins): max_j int l_j = {J:.5f}', flush=True)
    # fixed-point iterations
    for it in range(6):
        wn = 1 / np.maximum(l1, 1e-3)
        wn = 0.5 * (wn + wn[::-1][np.arange(M)])  # keep x-axis symmetry psi -> -psi  (bin k <-> M-1-k is pi - psi;
        # for cluster 1 the x-axis reflection maps psi -> pi - psi as well, so this symmetrises)
        Jn, l1n, l2n = evaluate(wn)
        print(f'  fixed-point iteration {it}: {Jn:.5f}', flush=True)
        if Jn < J:
            J, w, l1, l2 = Jn, wn, l1n, l2n
    # local search
    rng = np.random.default_rng(5)
    for sweep in range(4000):
        k = rng.integers(M)
        width = rng.integers(1, 40)
        idx = (k + np.arange(-width, width + 1)) % M
        f = math.exp(rng.normal(0, 0.15))
        wt = w.copy()
        wt[idx] *= f
        wt[(M - 1 - idx)] = wt[idx]   # x-axis symmetry
        Jt, l1t, l2t = evaluate(wt)
        if Jt < J:
            J, w = Jt, wt
        if sweep % 500 == 0:
            print(f'  local search sweep {sweep}: {J:.5f}', flush=True)
    print(f'best weighted-Voronoi cover found: max_j int l_j = {J:.5f};  2 J / beta at beta = 1/4: {8 * J:.4f}')
    np.save('best_cover_w.npy', w)


if __name__ == '__main__':
    {'voronoi': cmd_voronoi, 'mobius': cmd_mobius, 'iterate': cmd_iterate, 'iterate_asym': cmd_iterate_asym, 'families': cmd_families}[sys.argv[1]]()
