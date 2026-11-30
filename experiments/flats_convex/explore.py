"""Floating-point exploration (not a certificate): does the flats construction of Paper I (Prop. flats-constr,
d=3, j=1: lines spanned by pairs of points) give covering radius ~ R(Omega) * sin(delta) in a general convex body
Omega, when the cluster is placed at an interior point o?

For each body: build the construction (blocks of two groups, cyclic shifts), shrink it (scale s) around o, compute
the covering radius of Omega by ALL spanned lines on a grid of test points (a lower estimate of the max), and compare
with the predicted limit  max_{x in Omega} min_w dist(x-o, R w)  (lines through o, directions w) and with R*sin(delta).
Usage: python3 explore.py [M ...]   (default M = 2 3 4)
"""
import sys, itertools, time
import numpy as np

rng = np.random.default_rng(1)

def construction(M, s):
    """Points of Prop. flats-constr for d=3, j=1 (m'=3), cluster at the origin, scale s. Returns points, directions w."""
    nu = (M**2 - 1) / 2
    G = list(itertools.product(range(M), repeat=2))
    Z = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)          # cyclic shift of R^3
    pts, W = [], []
    for i in range(3):
        Zi = np.linalg.matrix_power(Z, i)
        v = rng.normal(size=3)
        b0 = [np.array([g[0] - nu, g[1] - nu, nu]) for g in G]       # group 0, c_0 = -1
        b1 = [np.array([M * g[0], M * g[1], 0.0]) for g in G]        # group 1, c_1 = +1
        pts += [s * (Zi @ (-b)) + s * v for b in b0] + [s * (Zi @ b) + s * v for b in b1]
        W += [Zi @ (a + b) for a in b0 for b in b1]                 # transversal directions w_F = b_0 + b_1
    return np.array(pts), np.array(W)

def dist_to_lines(X, P, D):
    """min over lines (P_k + R D_k) of the distance from each row of X; D unit."""
    best = np.full(len(X), np.inf)
    for p, dvec in zip(P, D):
        Y = X - p
        r = Y - np.outer(Y @ dvec, dvec)
        best = np.minimum(best, np.einsum('ij,ij->i', r, r))
    return np.sqrt(best)

def spanned_lines(pts):
    P, D = [], []
    for a, b in itertools.combinations(range(len(pts)), 2):
        v = pts[b] - pts[a]
        P.append(pts[a]); D.append(v / np.linalg.norm(v))
    return np.array(P), np.array(D)

bodies = {
    'ball':      (lambda X: np.einsum('ij,ij->i', X, X) <= 1.0, np.array([-1, -1, -1.]), np.array([1, 1, 1.])),
    'cube':      (lambda X: np.all(np.abs(X) <= 0.5, axis=1), np.array([-.5, -.5, -.5]), np.array([.5, .5, .5])),
    'long box':  (lambda X: np.all(np.abs(X) <= np.array([2, .5, .5]), axis=1), np.array([-2, -.5, -.5]), np.array([2, .5, .5])),
}

def test_points(inside, lo, hi, k=31):
    g = [np.linspace(lo[i], hi[i], k) for i in range(3)]
    X = np.stack(np.meshgrid(*g, indexing='ij'), -1).reshape(-1, 3)
    return X[inside(X)]

Ms = [int(a) for a in sys.argv[1:]] or [2, 3, 4]
t0 = time.time()
for M in Ms:
    _, W = construction(M, 1.0)
    Wu = W / np.linalg.norm(W, axis=1, keepdims=True)
    S = rng.normal(size=(200000, 3)); S /= np.linalg.norm(S, axis=1, keepdims=True)
    delta = np.max(np.min(np.arccos(np.clip(np.abs(S @ Wu.T), 0, 1)), axis=1))   # sampled, lower estimate
    n = 3 * 2 * M**2
    print(f"M={M}: n={n} points, {len(W)} transversal directions, delta~{np.degrees(delta):.3f} deg, sin(delta)~{np.sin(delta):.5f}")
    for name, (inside, lo, hi) in bodies.items():
        X = test_points(inside, lo, hi)
        R = np.max(np.linalg.norm(X, axis=1))                                    # R(Omega) about o = 0 (E = {0} for j=1)
        limit = np.max(dist_to_lines(X, np.zeros((len(Wu), 3)), Wu))            # lines through o in directions w
        for s in (1e-2, 1e-4):
            pts, _ = construction(M, s)
            assert np.all(inside(pts)), "points not inside Omega"
            P, D = spanned_lines(pts)
            rho = np.max(dist_to_lines(X, P, D))
            print(f"   {name:8s} s={s:.0e}: rho~{rho:.5f}   limit(lines through o)~{limit:.5f}   R*sin(delta)~{R*np.sin(delta):.5f}"
                  f"   n*rho~{n*rho:.2f}   (order n^-(j+1)/(d-j) = n^-1)")
print(f"(floating point; grid of 31^3 test points; runtime {time.time()-t0:.1f} s)")
