#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof): minimise the largest gap G(P) (mod pi) of the C(n,2) spanned
directions of an n-point planar set P.  Upper bounds for g(n) = inf_P G(P) only.

Local method: sequential linear programming (SLP) with a trust region on the epigraph form
    min t  s.t.  gap_k(P + delta) ~ gap_k(P) + grad gap_k . delta <= t   (all k),  |delta|_inf <= r,
with the cyclic order of the directions taken at the current point; a step is accepted only if the true largest
gap decreases (otherwise r is halved).  At a non-degenerate local minimum 2n-3 gaps are active (2n-4 = dim of
configurations mod similarities, plus t), and SLP converges quadratically there.
Global: multistart from (a) Gaussian random points, (b) random concyclic points, (c) random points on a random
conic (ellipse/parabola/hyperbola branch), (d) perturbations of the best so far (basin hopping), (e) circle +
centre, (f) conic + one point, (g) two concentric circles.

Usage: python3 -I gap_opt.py n starts seed [outfile.json] [nmodes=7]
(modes 0..6: Gaussian, concyclic, conic, basin hop from best, circle+centre, conic+1 point, two concentric circles;
 the first runs of 2026-12-04 used nmodes=4, i.e. modes 0..3 only)
"""
import sys, math, json, time, itertools
import numpy as np
from scipy.optimize import linprog


def directions(P, pairs):
    D = P[pairs[:, 1]] - P[pairs[:, 0]]
    return np.mod(np.arctan2(D[:, 1], D[:, 0]), math.pi), D


def maxgap(P, pairs):
    a, _ = directions(P, pairs)
    a = np.sort(a)
    g = np.diff(np.concatenate([a, [a[0] + math.pi]]))
    return g.max()


def gaps_and_grads(P, pairs):
    n = P.shape[0]
    a, D = directions(P, pairs)
    order = np.argsort(a)
    a_s = a[order]
    g = np.diff(np.concatenate([a_s, [a_s[0] + math.pi]]))
    # gradient of each direction wrt the 2n coordinates
    K = len(pairs)
    r2 = (D ** 2).sum(1)
    gd = np.zeros((K, 2 * n))
    # phi = atan2(dy, dx), d phi/d(dx) = -dy/r2, d phi/d(dy) = dx/r2 ; D = P[j]-P[i]
    i, j = pairs[:, 0], pairs[:, 1]
    rows = np.arange(K)
    gd[rows, 2 * j] += -D[:, 1] / r2
    gd[rows, 2 * j + 1] += D[:, 0] / r2
    gd[rows, 2 * i] -= -D[:, 1] / r2
    gd[rows, 2 * i + 1] -= D[:, 0] / r2
    gs = gd[order]
    G = np.roll(gs, -1, axis=0) - gs  # grad of gap k = grad(next) - grad(cur)
    return g, G


def normalise(P):
    P = P - P.mean(0)
    s = math.sqrt((P ** 2).sum() / len(P))
    return P / s


def slp(P, pairs, iters=400, r0=0.05, tol=1e-14):
    P = normalise(P)
    n = len(P)
    best = maxgap(P, pairs)
    r = r0
    for it in range(iters):
        g, G = gaps_and_grads(P, pairs)
        K = len(g)
        # variables: delta (2n), t
        c = np.zeros(2 * n + 1)
        c[-1] = 1.0
        A = np.hstack([G, -np.ones((K, 1))])
        b = -g
        bounds = [(-r, r)] * (2 * n) + [(None, None)]
        res = linprog(c, A_ub=A, b_ub=b, bounds=bounds, method='highs')
        if res.status != 0:
            r *= 0.5
            if r < 1e-13:
                break
            continue
        delta = res.x[:-1].reshape(n, 2)
        Pn = normalise(P + delta)
        val = maxgap(Pn, pairs)
        if val < best - 1e-16:
            gain = best - val
            P, best = Pn, val
            r = min(0.2, r * 2)
            if gain < tol:
                break
        else:
            r *= 0.5
            if r < 1e-13:
                break
    return P, best


def conic_points(n, rng):
    kind = rng.integers(3)
    if kind == 0:  # ellipse = affine image of circle
        t = rng.uniform(0, 2 * math.pi, n)
        X = np.c_[np.cos(t), np.sin(t)]
    elif kind == 1:  # parabola
        t = rng.normal(0, 1.5, n)
        X = np.c_[t, t ** 2]
    else:  # hyperbola xy=1 (both branches)
        t = np.exp(rng.normal(0, 1, n)) * rng.choice([-1, 1], n)
        X = np.c_[t, 1 / t]
    A = rng.normal(size=(2, 2))
    return X @ A.T


def report(P, pairs, n):
    K = len(pairs)
    a, _ = directions(P, pairs)
    a = np.sort(a)
    g = np.diff(np.concatenate([a, [a[0] + math.pi]]))
    Q = P - P[0]
    v = Q[1]
    R = np.array([[v[0], v[1]], [-v[1], v[0]]]) / (v @ v)
    Q = Q @ R.T
    return dict(n=n, KG_over_pi=float(K * g.max() / math.pi), sorted_gaps_units=sorted((g * K / math.pi).round(7).tolist()),
                n_active=int((g > g.max() - 1e-9).sum()), points=Q.tolist())


def main():
    n, starts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else None
    rng = np.random.default_rng(seed)
    NMODES = int(sys.argv[5]) if len(sys.argv) > 5 else 7
    pairs = np.array(list(itertools.combinations(range(n), 2)))
    K = len(pairs)
    bestP, bestv = None, 9.0
    vals = []
    t0 = time.time()
    for s in range(starts):
        mode = s % NMODES
        if mode == 0 or (mode == 3 and bestP is None):
            P0 = rng.normal(size=(n, 2))
        elif mode == 4:  # circle plus centre, random angles
            t = rng.uniform(0, 2 * math.pi, n - 1)
            P0 = np.vstack([np.c_[np.cos(t), np.sin(t)], [[0.0, 0.0]]])
        elif mode == 5:  # n-1 points on a random conic plus one random point
            P0 = np.vstack([conic_points(n - 1, rng), rng.normal(size=(1, 2))])
        elif mode == 6:  # two concentric circles (random radii ratio, random angles)
            m = rng.integers(1, n // 2 + 1)
            t = rng.uniform(0, 2 * math.pi, n)
            r = np.where(np.arange(n) < m, rng.uniform(0.05, 0.9), 1.0)
            P0 = np.c_[r * np.cos(t), r * np.sin(t)]
        elif mode == 1:
            t = rng.uniform(0, 2 * math.pi, n)
            P0 = np.c_[np.cos(t), np.sin(t)]
        elif mode == 2:
            P0 = conic_points(n, rng)
        else:
            P0 = bestP + rng.normal(scale=10 ** rng.uniform(-3, -0.5), size=(n, 2))
        P, v = slp(P0, pairs)
        P, v = slp(P, pairs, iters=200, r0=1e-3)
        vals.append(K * v / math.pi)
        if v < bestv - 1e-12:
            bestv, bestP = v, P
            print(f"  start {s} (mode {mode}): K*G/pi = {K*v/math.pi:.9f}  [{time.time()-t0:.0f}s]", flush=True)
    vals = np.array(vals)
    rep = report(bestP, pairs, n)
    rep.update(starts=starts, seed=seed, hits_within_1em6=int((vals < vals.min() + 1e-6).sum()),
               quantiles=np.quantile(vals, [0, 0.1, 0.5]).round(6).tolist())
    print(json.dumps(rep))
    if out:
        with open(out, 'w') as f:
            json.dump(rep, f, indent=1)


if __name__ == '__main__':
    main()
