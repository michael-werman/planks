#!/usr/bin/env python3
"""FLOATING POINT helpers for the near-pencil lemma in R^d with K = d+1 hyperplanes (not a proof; see proof.md).

Notation as in proof.md: hyperplanes H_i = {<y,u_i> = m_i}, |u_i| = 1; s = sin(pi/(2K)); a labelling is a numbering
iota (a permutation of 0..K-1) and signs zeta_0..zeta_{K-1}; for k in Z_{2K}: zeta_{k+K} = -zeta_k,
c_k = zeta_k u_{iota(k)}, t_k = s + zeta_k m_{iota(k)}. Window k = caps k, ..., k+K-1 (extremes k and k+K-1).
Regular pencil: q_k = cos(k pi/K) e_1 + sin(k pi/K) e_2.

rho_planes (max over the ball of min_i |<x,u_i> - m_i|, KKT enumeration) is imported from ../simplex_d3/rho_fast.py.
"""
import os, sys, math, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'simplex_d3'))
from rho_fast import rho, rho_planes, facets  # noqa: E402,F401


def s_of(K):
    return math.sin(math.pi / (2 * K))


def r_of(K):
    """Radius of the proved neighbourhood: M + alpha <= s cos(pi/K) / (1 + cos(pi/K))."""
    c = math.cos(math.pi / K)
    return s_of(K) * c / (1 + c)


def pencil_dirs(K):
    """a_k = (cos k pi/K, sin k pi/K), k = 0..2K-1 (a_{k+K} = -a_k)."""
    k = np.arange(2 * K)
    return np.stack([np.cos(k * np.pi / K), np.sin(k * np.pi / K)], 1)


def pencil_normals(K, d=None):
    d = K - 1 if d is None else d
    Q = np.zeros((K, d)); Q[:, :2] = pencil_dirs(K)[:K]
    return Q


def coeffs(K, i):
    """q_{k+i} = gam q_k + gam2 q_{k+K-1}, 1 <= i <= K-2."""
    sK = math.sin(math.pi / K)
    return math.sin((i + 1) * math.pi / K) / sK, math.sin(i * math.pi / K) / sK


# ---------------------------------------------------------------- labellings, caps
def labellings(K, fix_first_sign=True):
    out = []
    for perm in itertools.permutations(range(K)):
        for sg in itertools.product([1.0, -1.0], repeat=K):
            if fix_first_sign and sg[0] < 0:
                continue
            out.append((perm, sg))
    return out


def caps(U, m, perm, sg):
    K = len(m); s = s_of(K)
    C = np.empty((2 * K, U.shape[1])); T = np.empty(2 * K)
    for k in range(2 * K):
        z = sg[k % K] * (1 if k < K else -1)
        C[k] = z * U[perm[k % K]]; T[k] = s + z * m[perm[k % K]]
    return C, T


def ang(a, b):
    return math.acos(max(-1.0, min(1.0, float(a @ b))))


def Phi(C, T):
    """Phi_j = l_j - beta_j - beta_{j+K+1}; Phi_j >= 0 iff caps j and j+K+1 meet (radii pi/2 - beta)."""
    K2 = len(T); K = K2 // 2
    beta = np.arcsin(T)
    return np.array([ang(C[j], C[(j + 1) % K2]) - beta[j] - beta[(j + K + 1) % K2] for j in range(K2)])


def step2_pencil_slack(C, T):
    """min over windows k and middles j of  gam t_k + gam2 t_{k+K-1} - |c_j - gam c_k - gam2 c_{k+K-1}| - t_j,
    with the pencil coefficients (as in the proof of the proposition)."""
    K2 = len(T); K = K2 // 2; worst = math.inf
    for k in range(K2):
        k2 = (k + K - 1) % K2
        for i in range(1, K - 1):
            j = (k + i) % K2; g, g2 = coeffs(K, i)
            v = g * T[k] + g2 * T[k2] - np.linalg.norm(C[j] - g * C[k] - g2 * C[k2]) - T[j]
            worst = min(worst, v)
    return worst


# ---------------------------------------------------------------- optimal (G2') value, after ../simplex_d3/g2fast.py
def _edge(t, c, cm):
    p = np.einsum('...i,...i->...', cm, c); p = np.clip(p, -1, 1); qp = np.sqrt(np.maximum(1 - p * p, 0))
    a = p + t * qp / np.sqrt(1 - t * t)
    return np.where(a >= 0, t * p - qp * np.sqrt(1 - t * t), -1.0)


def Vopt(t1, t2, c1, c2, cm):
    """sup_{a,b >= 0} a t1 + b t2 - |cm - a c1 - b c2| (= min of <x,cm> over the lens {|x|<=1, <x,c_i> >= t_i});
    dimension-free (the problem lives in span(c1, c2, cm)). Copied from ../simplex_d3/g2fast.py."""
    G12 = np.einsum('...i,...i->...', c1, c2)
    det = 1 - G12 * G12
    best = np.maximum(_edge(t1, c1, cm), _edge(t2, c2, cm))
    ok = det > 1e-12
    dd = np.where(ok, det, 1)
    Gi11 = np.where(ok, 1 / dd, 0); Gi22 = Gi11; Gi12 = np.where(ok, -G12 / dd, 0)
    q = t1 * (Gi11 * t1 + Gi12 * t2) + t2 * (Gi12 * t1 + Gi22 * t2)
    d1 = Gi11 * t1 + Gi12 * t2; d2 = Gi12 * t1 + Gi22 * t2
    inf_case = ok & (q >= 1) & (d1 >= 0) & (d2 >= 0)
    w1 = np.einsum('...i,...i->...', c1, cm); w2 = np.einsum('...i,...i->...', c2, cm)
    co1 = Gi11 * w1 + Gi12 * w2; co2 = Gi12 * w1 + Gi22 * w2
    perp = cm - co1[..., None] * c1 - co2[..., None] * c2; pn = np.linalg.norm(perp, axis=-1)
    beta = np.sqrt(np.maximum(1 - q, 1e-300)); rn = pn / beta
    y1 = Gi11 * (w1 + rn * t1) + Gi12 * (w2 + rn * t2); y2 = Gi12 * (w1 + rn * t1) + Gi22 * (w2 + rn * t2)
    interior = ok & (q < 1) & (y1 >= 0) & (y2 >= 0)
    val = np.where(interior, t1 * y1 + t2 * y2 - rn, -np.inf)
    return np.where(inf_case, np.inf, np.maximum(best, val))


def step2_opt_slack(C, T):
    """min over windows and middles of the optimal (G2') value minus t_j (>= 0: Step 2 holds in every window)."""
    K2 = len(T); K = K2 // 2
    idx = np.array([[k, (k + K - 1) % K2, (k + i) % K2] for k in range(K2) for i in range(1, K - 1)])
    v = Vopt(T[idx[:, 0]], T[idx[:, 1]], C[idx[:, 0]], C[idx[:, 1]], C[idx[:, 2]]) - T[idx[:, 2]]
    return float(np.min(v))


def lens_point(c1, r1, c2, r2):
    """A point of C(c1, cos r1) cap C(c2, cos r2) when d(c1,c2) <= r1 + r2: on the geodesic c1 -> c2."""
    D = ang(c1, c2); t = min(r1, D)
    if D < 1e-14:
        return c1.copy()
    w = c2 - (c1 @ c2) * c1; w /= np.linalg.norm(w)
    return math.cos(t) * c1 + math.sin(t) * w


# ---------------------------------------------------------------- window distance
_LABS = {}
def _lab_arrays(K):
    if K not in _LABS:
        labs = labellings(K)
        _LABS[K] = (labs, np.array([l[0] for l in labs]), np.array([l[1] for l in labs]))
    return _LABS[K]


def window_dist(U, m, refine=True, return_all=False):
    """min over labellings and orthonormal frames (e1,e2) of max_k |zeta_k u_{iota(k)} - q_k| (alpha), plus max|m|.
    Frame by Procrustes (polar factor of sum_k c_k a_k^T) per labelling, so alpha is an UPPER bound for the true
    optimum (conservative); with refine, the best 5 labellings are polished by Nelder-Mead on the max norm."""
    K, d = U.shape
    A = pencil_dirs(K)[:K]                                            # (K,2)
    labs, P, S = _lab_arrays(K)
    Cs = S[:, :, None] * U[P]                                         # (L,K,d)
    B = np.einsum('lkd,ke->lde', Cs, A)                               # (L,d,2)
    Ub, _, Vt = np.linalg.svd(B, full_matrices=False)
    E = Ub @ Vt                                                       # (L,d,2), orthonormal columns
    err = np.linalg.norm(Cs - np.einsum('lde,ke->lkd', E, A), axis=2).max(axis=1)
    order = np.argsort(err)
    best = float(err[order[0]]); best_l = int(order[0]); bestE = E[order[0]]
    if refine:
        from scipy.optimize import minimize
        for li in order[:5]:
            C0 = Cs[li]
            def f(z, C0=C0):
                M = z.reshape(d, 2); Qm, _ = np.linalg.qr(M)
                Qm = Qm * np.sign(np.diag(Qm.T @ M))[None, :]
                return float(np.linalg.norm(C0 - (Qm @ A.T).T, axis=1).max())
            res = minimize(f, E[li].ravel(), method='Nelder-Mead',
                           options=dict(xatol=1e-10, fatol=1e-12, maxfev=4000))
            if res.fun < best:
                best = float(res.fun); best_l = int(li)
    alpha = best; M = float(np.abs(m).max())
    if return_all:
        return alpha + M, alpha, M, labs[best_l]
    return alpha + M


def lemma_check(U, m, mu=0.6, opt=False, lab=None):
    """For one labelling (default: the identity labelling, appropriate in the pencil frame): returns
    (max_j Phi_j, Step-2 slack). The lemma applies when max|m| <= mu, max Phi >= 0 (automatic by Step 1) and slack >= 0."""
    K = len(m)
    perm, sg = lab if lab is not None else (tuple(range(K)), (1.0,) * K)
    C, T = caps(U, m, perm, sg)
    sl = step2_opt_slack(C, T) if opt else step2_pencil_slack(C, T)
    return float(Phi(C, T).max()), sl


def random_near_pencil(rng, K, d, alpha, M, frame=True):
    """Normals c_k with |c_k - q_k| <= alpha (q in a random 2-plane if frame), offsets |m_k| <= M."""
    Q = pencil_normals(K, d)
    if frame:
        R = np.linalg.qr(rng.normal(size=(d, d)))[0]; Q = Q @ R.T
    U = np.empty((K, d))
    for k in range(K):
        v = rng.normal(size=d); v *= rng.uniform(0, 1) ** (1 / d) * alpha / np.linalg.norm(v)
        c = Q[k] + v; c /= np.linalg.norm(c)
        while np.linalg.norm(c - Q[k]) > alpha:      # normalising can move it out; pull back toward q_k
            c = c + Q[k]; c /= np.linalg.norm(c)
        U[k] = c
    m = rng.uniform(-M, M, K)
    return U, m, Q


def window_fast(U, m, return_lab=False):
    """Cheap UPPER bound for the window distance: labelling from the angular order of the normals projected to their
    best-fit 2-plane (top two right singular vectors of U), then a Procrustes frame for that labelling."""
    K, d = U.shape
    V2 = np.linalg.svd(U, full_matrices=False)[2][:2].T                # d x 2
    pr = U @ V2
    phi = np.arctan2(pr[:, 1], pr[:, 0])
    sg = np.where((phi >= 0) & (phi < np.pi), 1.0, -1.0)
    phi = np.mod(phi, np.pi)
    perm = np.argsort(phi)
    C = sg[perm][:, None] * U[perm]
    A = pencil_dirs(K)[:K]
    Ub, _, Vt = np.linalg.svd(C.T @ A, full_matrices=False)
    E = Ub @ Vt
    alpha = float(np.linalg.norm(C - A @ E.T, axis=1).max())
    w = alpha + float(np.abs(m).max())
    if return_lab:
        return w, (tuple(int(p) for p in perm), tuple(float(x) for x in sg[perm]))
    return w
