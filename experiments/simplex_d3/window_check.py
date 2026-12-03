#!/usr/bin/env python3
"""FLOATING POINT sanity check of the window lemma (local_lemma.md) on random data.
(1) The averaging inequality max_j Phi_j >= (1/4)[(sum_{j<4} l_j - pi) + max_i delta(|m_i|) - sum_i e(m_i)] for ARBITRARY
    unit vectors, signs and offsets |m_i| <= 0.6 (the identity part), and its consequence max_j Phi_j >= 0 for M <= s tan(pi/8).
(2) Near the pencil (|c_k - q_k| <= alpha, M + alpha <= s tan(pi/8)): a point of the lens K_k cap K_{k+3} of the window with
    Phi >= 0 lies in all four caps, so it is at distance >= s from all four planes.
"""
import math, numpy as np
s = math.sin(math.pi / 8); BND = s * math.tan(math.pi / 8)
rng = np.random.default_rng(0)
def d(a, b): return math.acos(max(-1.0, min(1.0, float(a @ b))))
def lens_point(c1, r1, c2, r2):
    D = d(c1, c2); t = min(r1, D)                      # point on the geodesic c1 -> c2 at distance t from c1
    if D < 1e-14: return c1
    w = c2 - (c1 @ c2) * c1; w /= np.linalg.norm(w)
    return math.cos(t) * c1 + math.sin(t) * w
worst1 = math.inf; worst_phi = math.inf; worst_dist = math.inf; n_ok = 0
for trial in range(200000):
    near = trial % 2 == 1
    if not near:
        U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
        m = rng.uniform(-0.6, 0.6, 4) * rng.uniform(0, 1); eps = rng.choice([-1, 1], 4)
    else:
        R = np.linalg.qr(rng.normal(size=(3, 3)))[0]; e1, e2 = R[0], R[1]
        a = rng.uniform(0, BND); M = BND - a
        q = np.array([math.cos(k * math.pi / 4) * e1 + math.sin(k * math.pi / 4) * e2 for k in range(4)])
        U = np.empty((4, 3))
        for k in range(4):
            v = rng.normal(size=3); v *= rng.uniform(0, a) / np.linalg.norm(v)
            c = q[k] + v; c /= np.linalg.norm(c)
            while np.linalg.norm(c - q[k]) > a: c = (c + q[k]); c /= np.linalg.norm(c)
            U[k] = c
        m = rng.uniform(-M, M, 4); eps = np.ones(4)
        m[rng.integers(4)] = rng.choice([-1, 1]) * M
    c = np.array([eps[k % 4] * U[k % 4] * (1 if k < 4 else -1) for k in range(8)])
    ek = np.array([eps[k % 4] * (1 if k < 4 else -1) for k in range(8)])
    rho = np.array([math.asin(s + ek[k] * m[k % 4]) for k in range(8)])
    l = np.array([d(c[j], c[(j + 1) % 8]) for j in range(8)])
    Phi = np.array([l[j] - rho[j] - rho[(j + 5) % 8] for j in range(8)])
    delta = lambda t: math.asin(s + t) - math.asin(s - t)
    e = lambda t: math.asin(s + t) + math.asin(s - t) - 2 * math.asin(s)
    rhs = 0.25 * ((l[:4].sum() - math.pi) + max(delta(abs(x)) for x in m) - sum(e(x) for x in m))
    worst1 = min(worst1, Phi.max() - rhs)
    if near or np.max(np.abs(m)) <= BND:
        worst_phi = min(worst_phi, Phi.max())
    if near:
        j = int(np.argmax(Phi)); k = (j + 5) % 8           # window k, k+1, k+2, k+3 with extremes k and k+3 = j
        r = math.pi / 2 - rho
        x = lens_point(c[k], r[k], c[(k + 3) % 8], r[(k + 3) % 8])
        dist = np.min(np.abs(U @ x - m))
        worst_dist = min(worst_dist, dist - s); n_ok += 1
print('(1) min over 200000 configs of  max Phi - RHS  (should be >= 0):', worst1)
print('    min of max Phi when M <= s tan(pi/8)          (should be >= 0):', worst_phi)
print('(2) near-pencil configs:', n_ok, ' min (distance of lens point to nearest plane) - s (should be >= 0):', worst_dist)
