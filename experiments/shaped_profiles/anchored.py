#!/usr/bin/env python3
"""Anchored multi-step clusters (Construction S of NOTES.md): m points on a small circle whose spanned directions have a
prescribed local gap profile, at the additive budget N ~ m^2/4.

Circle model (../near_pencil/NOTES.md, O2): the points c + r sin(th) e^{-i th} lie on a circle of radius r/2 and the
chord through the points with parameters th, th' has direction -(th + th') (mod pi), exactly. So the direction set is
-(A +' A), A = set of parameters, +' = sums of two distinct elements.

Here angles are integers in units of pi/Q (exact integer arithmetic for the sums and gaps). The sum circle Z_Q is cut
into K regions [kL, (k+1)L), L = Q/K; region k gets step delta_k. A = C u F_0 u ... u F_{K-1} with
    C   = { eta + j Delta : 0 <= j < c },            c = ceil(L/Delta) + 1      (anchors, shared by all regions)
    F_k = { kL - eta + i delta_k : 0 <= i < ceil(Delta/delta_k) }              (fine block for region k)
so C + F_k = { kL + j Delta + i delta_k } covers [kL, kL + (c-1)Delta + Delta - delta_k] ⊇ [kL, (k+1)L] with all gaps
<= delta_k. Size: m = c + sum_k ceil(Delta/delta_k) <= L/Delta + Delta sum_k 1/delta_k + K + 2, minimised at
Delta = sqrt(L / sum 1/delta_k): m <= 2 sqrt(L sum_k 1/delta_k) + K + 2.

Gaps are checked exactly (integers). Phi (two-pencil covering radius) and rho of the actual points are FLOATING POINT.

  python3 -I anchored.py check          exact gap checks + efficiency for m up to 4096 (Voronoi target profile)
  python3 -I anchored.py phi            n^2 Phi for two clusters at +-0.5 e1: anchored (Voronoi-shaped), Moebius, additive
  python3 -I anchored.py points         rho_bb of the actual points (r = 1e-9) vs Phi, small m
  python3 -I anchored.py phi2 [m ...]   the same goal with an affine map applied after the anchored set
  python3 -I anchored.py sigma          loss factors sigma(m) of both variants
"""
import math
import os
import sys
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'two_clusters'))
sys.path.insert(0, os.path.join(HERE, '..', 'near_pencil'))
import numpy as np  # noqa: E402
import cover  # noqa: E402

C1, C2 = cover.C1, cover.C2


# ---------------------------------------------------------------- construction (integers mod Q)
def plan(deltas, L):
    """best integer Delta for given steps; returns (size, Delta, c, block sizes)."""
    S = sum(1.0 / d for d in deltas)
    D0 = math.sqrt(L / S)
    best = None
    for Delta in sorted({max(1, int(D0 * f)) for f in np.exp(np.linspace(-0.3, 0.3, 61))}):
        if Delta >= L:
            continue
        c = -(-L // Delta) + 1
        blocks = [-(-Delta // d) for d in deltas]
        size = c + sum(blocks)
        if best is None or size < best[0]:
            best = (size, Delta, c, blocks)
    return best


def anchored_set(m, h_of_u, K, Q):
    """A subset of Z_Q (|A| = m) whose restricted sumset has gaps <= delta_k on region k, delta_k ~ s min_{region} h.
    h_of_u: target profile in the SUM variable u (radians, array -> array). Returns A, deltas, L."""
    assert Q % K == 0
    L = Q // K
    uu = (np.arange(4096) + 0.5) / 4096
    hmin = np.array([h_of_u(math.pi * (k + uu) / K).min() for k in range(K)])
    hmin = hmin / hmin.max()

    def deltas_for(s):
        return [max(1, int(s * hk)) for hk in hmin]
    lo, hi = 1.0, float(L)
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if plan(deltas_for(mid), L)[0] <= m:
            hi = mid
        else:
            lo = mid
    deltas = deltas_for(hi)
    size, Delta, c, blocks = plan(deltas, L)
    c += m - size  # pad: extra anchors only add sums
    # eta: any value making the m parameters distinct; choose it to maximise their minimal cyclic separation
    # (only for numerical robustness of point computations; the gap property holds for every eta)
    best = None
    for eta in np.unique(np.linspace(1, max(2, Delta - 1), 97).astype(np.int64)):
        A = [(int(eta) + j * Delta) % Q for j in range(c)]
        for k in range(K):
            A += [(k * L - int(eta) + i * deltas[k]) % Q for i in range(blocks[k])]
        A = np.array(sorted(A), dtype=np.int64)
        sep = int(np.min(np.diff(np.concatenate([A, [A[0] + Q]]))))
        if sep > 0 and (best is None or sep > best[0]):
            best = (sep, A)
    if best is None:
        raise RuntimeError('could not make the parameters distinct')
    return best[1], deltas, L, Delta


def restricted_sums(A, Q):
    I, J = np.triu_indices(len(A), 1)
    return np.unique((A[I] + A[J]) % Q)


def check_regions(S, deltas, L, Q):
    """exact: every gap (open interval between consecutive sums) meeting the open region (kL, (k+1)L) has length
    <= delta_k. Returns the max ratio gap/delta."""
    nxt = np.concatenate([S[1:], [S[0] + Q]])
    worst = 0.0
    for k, d in enumerate(deltas):
        a, b = k * L, (k + 1) * L
        # gap (S_i, nxt_i) meets [a, b] (cyclically) iff it meets [a, b] or [a+Q, b+Q]
        meet = ((nxt > a) & (S < b)) | ((nxt > a + Q) & (S < b + Q))
        g = (nxt - S)[meet]
        worst = max(worst, float(g.max()) / d)
    return worst


def voronoi_target():
    """target profile for cluster 1 in the DIRECTION variable: gamma*(psi) proportional to 1 / l_1(psi)."""
    tt, l1 = cover.voronoi_l1(M=4000)
    return lambda p: 1.0 / np.interp(np.mod(p, math.pi), tt, l1, period=math.pi), tt, l1


def best_K(m, h_u, Q0=None, Ks=None):
    """try several K; score = max over regions of (achieved step / target), i.e. the loss factor."""
    if Q0 is None:
        Q0 = max(10 ** 8, 1000 * m * m)   # integer resolution: steps are ~ 4 Q / m^2 units
    if Ks is None:
        Ks = sorted({k for k in (1, 2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128) if k <= max(1, m // 4)})
    out = None
    for K in Ks:
        Q = K * (Q0 // K)
        try:
            A, deltas, L, Delta = anchored_set(m, h_u, K, Q)
        except RuntimeError:
            continue
        # loss factor: achieved max over regions of delta_k / (pi/Q) / target(u) relative to the ideal
        out_k = (K, Q, A, deltas, L, Delta)
        score = efficiency_score(m, out_k, h_u)
        if out is None or score < out[0]:
            out = (score, out_k)
    return out


def efficiency_score(m, data, h_u, ngrid=20000):
    """sigma = m^2 max_u (step(u) in radians) / (h(u) * 4 B), B = int_0^pi du / h  (sigma = 1 is the ideal
    'budget 1/4' profile; the two-cluster value is at most sigma x the ideal limit)."""
    K, Q, A, deltas, L, Delta = data
    u = (np.arange(ngrid) + 0.5) * math.pi / ngrid
    h = h_u(u)
    B = h.size and np.mean(1.0 / h) * math.pi
    step = np.array(deltas, float)[np.minimum((u / math.pi * K).astype(int), K - 1)] * math.pi / Q
    return float(m * m * np.max(step / h) / (4 * B))


def cmd_check():
    gdir, tt, l1 = voronoi_target()
    h_u = lambda u: gdir(-np.asarray(u))          # direction psi = -u
    print('# Voronoi-shaped target, budget 1/4. sigma = m^2 max(step/target)/(4B): the achieved profile is <= sigma x')
    print('# the ideal profile gamma* (so n^2 Phi <= sigma x 18.891 + o(1)). Exact integer gap check: worst gap/delta.')
    for m in (8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096):
        t0 = time.time()
        score, (K, Q, A, deltas, L, Delta) = best_K(m, h_u)
        if m <= 1024:
            S = restricted_sums(A, Q)
            worst = check_regions(S, deltas, L, Q)
            Nd = len(S)
            ws = f'{worst:.3f}'
        else:
            Nd, ws = -1, 'skipped'
        print(f'm={m:5d}  K={K:3d}  Delta={Delta}  c={sum(1 for a in A) - sum(-(-Delta // d) for d in deltas)}  '
              f'N={Nd}  N/m^2={Nd / m / m:.4f}  worst gap/delta={ws}  sigma={score:.4f}  ({time.time() - t0:.1f}s)',
              flush=True)


# ---------------------------------------------------------------- point sets and Phi
def circle_points(theta, r, c):
    z = r * np.sin(theta) * np.exp(-1j * theta)
    return np.stack([c[0] + z.real, c[1] + z.imag], 1)


def anchored_cluster_dirs(m):
    gdir, tt, l1 = voronoi_target()
    h_u = lambda u: gdir(-np.asarray(u))
    score, (K, Q, A, deltas, L, Delta) = best_K(m, h_u)
    S = restricted_sums(A, Q)
    D1 = np.mod(-S * math.pi / Q, math.pi)       # directions of cluster 1 (at c1)
    return A, Q, D1, score, K


def additive_dirs(m):
    a = (m + 1) // 2
    N = a * (m - a + 1)
    return math.pi * np.arange(N) / N


def mobius_dirs(m, lam=0.5599):
    """affine image (x, y) -> (lam x, y) of the additive cluster: tan psi' = tan psi / lam (dense near vertical)."""
    D = additive_dirs(m) + 0.5 * math.pi / ((m + 1) // 2 * (m - (m + 1) // 2 + 1))  # avoid exactly vertical/horizontal
    return np.mod(np.arctan2(np.sin(D), lam * np.cos(D)), math.pi)


def premobius_target(lam):
    """target for the anchored set BEFORE the affine map (x, y) -> (lam x, y). That map sends direction psi to
    M(psi) = atan2(sin psi, lam cos psi) and multiplies local gaps by M'(psi) = lam / (lam^2 cos^2 + sin^2); so the
    pre-image needs local gaps proportional to gamma*(M(psi)) / M'(psi) (same budget). Returns the target in the SUM
    variable u (direction psi = -u) and the direction map M."""
    gdir, tt, l1 = voronoi_target()
    M = lambda p: np.mod(np.arctan2(np.sin(p), lam * np.cos(p)), math.pi)
    Mp = lambda p: lam / (lam ** 2 * np.cos(p) ** 2 + np.sin(p) ** 2)
    htil = lambda p: gdir(M(p)) / Mp(p)
    return (lambda u: htil(-np.asarray(u))), M


def anchored_mobius_dirs(m, lams=(1.0, 0.9, 0.8, 0.7, 0.6, 0.56, 0.5)):
    """anchored set for the pre-image target, followed by the affine map; lam chosen to minimise sigma."""
    best = None
    for lam in lams:
        h_u, M = premobius_target(lam)
        score, data = best_K(m, h_u)
        if best is None or score < best[0]:
            best = (score, data, lam, M)
    score, (K, Q, A, deltas, L, Delta), lam, M = best
    S = restricted_sums(A, Q)
    D = np.mod(-S * math.pi / Q, math.pi)
    return M(D), score, K, lam


def cmd_phi2():
    import phi as PH
    ms = [int(a) for a in sys.argv[2:]] or [16, 32, 64]
    print('# anchored + affine (pre-image target), Voronoi-shaped goal. n^2 Phi, FLOATING POINT, tol 2e-3. Limit 18.891.')
    for m in ms:
        n = 2 * m
        t0 = time.time()
        D1, score, K, lam = anchored_mobius_dirs(m)
        L, x = PH.phi(C1, C2, D1, np.mod(math.pi - D1, math.pi), tol=2e-3)
        print(f'm={m:4d}  lam={lam}  K={K}  N={len(np.unique(np.round(D1, 13)))}  sigma={score:.3f}  '
              f'n^2 Phi = {n * n * L:.3f} at {np.round(x, 3)}  ({time.time() - t0:.0f}s)', flush=True)


def sigma_table():
    print('# sigma (loss factor; limit value <= sigma x 18.891) for anchored and anchored+affine constructions')
    for m in (16, 32, 64, 128, 256, 512, 1024, 4096, 16384):
        gdir, tt, l1 = voronoi_target()
        s0, d0 = best_K(m, lambda u: gdir(-np.asarray(u)))
        best = None
        for lam in (1.0, 0.9, 0.8, 0.7, 0.6, 0.56, 0.5):
            h_u, M = premobius_target(lam)
            sc, data = best_K(m, h_u)
            if best is None or sc < best[0]:
                best = (sc, lam, data[0])
        print(f'm={m:6d}  anchored: sigma={s0:.4f} (K={d0[0]})   anchored+affine: sigma={best[0]:.4f} (lam={best[1]}, K={best[2]})',
              flush=True)


def cmd_phi():
    import phi as PH
    ms = [int(a) for a in sys.argv[2:]] or [16, 32, 64, 128]
    print('# n^2 Phi(c1, c2; D1, D2), c = -+0.5 e1, n = 2m, D2 = mirror of D1 (pi - D1). FLOATING POINT, tol 2e-3.')
    print('# limits: additive 8 pi R2 = 28.099; Moebius (lam = 0.56) 22.62; Voronoi-shaped at budget 1/4: 18.891')
    for m in ms:
        n = 2 * m
        row = [f'm={m:4d}']
        t0 = time.time()
        A, Q, D1, score, K = anchored_cluster_dirs(m)
        L, x = PH.phi(C1, C2, D1, np.mod(math.pi - D1, math.pi), tol=2e-3)
        row.append(f'anchored(K={K}, N={len(D1)}, sigma={score:.3f}): {n * n * L:.3f} at {np.round(x, 3)}')
        Dm = mobius_dirs(m)
        Lm, xm = PH.phi(C1, C2, Dm, np.mod(math.pi - Dm, math.pi), tol=2e-3)
        row.append(f'moebius: {n * n * Lm:.3f}')
        Da = additive_dirs(m)
        La, _ = PH.phi(C1, C2, Da, Da, tol=2e-3)
        row.append(f'additive: {n * n * La:.3f}')
        print('  '.join(row) + f'  ({time.time() - t0:.0f}s)', flush=True)


def cmd_points():
    import phi as PH
    import rho_bb as RB
    r = 1e-9
    print('# rho_bb of the actual 2m points (r = 1e-9) vs Phi of the idealised pencils. FLOATING POINT, tol 2e-3.')
    for m in (8, 16, 24):
        A, Q, D1, score, K = anchored_cluster_dirs(m)
        th = A * math.pi / Q
        P1 = circle_points(th, r, C1)
        P2 = P1.copy(); P2[:, 0] *= -1                 # mirror image: cluster at c2 = +0.5 e1
        # direction check (unit circle at the origin, to avoid cancellation): chord directions equal -(th + th')
        I, J = np.triu_indices(m, 1)
        P0 = circle_points(th, 1.0, (0.0, 0.0))
        v = P0[J] - P0[I]
        dpts = np.mod(np.arctan2(v[:, 1], v[:, 0]), math.pi)
        dsum = np.mod(-(th[I] + th[J]), math.pi)
        err = np.max(np.abs(np.mod(dpts - dsum + math.pi / 2, math.pi) - math.pi / 2))
        L, x = PH.phi(C1, C2, D1, np.mod(math.pi - D1, math.pi), tol=2e-3)
        Lp, xp = RB.rho_bb(np.vstack([P1, P2]), tol=2e-3)
        n = 2 * m
        print(f'm={m:3d}  K={K}  max |chord dir - (-(th+th2))| = {err:.2e}  n^2 Phi = {n * n * L:.3f}   '
              f'n^2 rho_bb(points) = {n * n * Lp:.3f}', flush=True)


if __name__ == '__main__':
    {'check': cmd_check, 'phi': cmd_phi, 'phi2': cmd_phi2, 'points': cmd_points, 'sigma': sigma_table}[sys.argv[1]]()
