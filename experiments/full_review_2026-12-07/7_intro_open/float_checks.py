"""FLOATING-POINT checks (evidence only, not certificates) for packet 7_intro_open.
Run: python3 -I -B float_checks.py
"""
import numpy as np
from itertools import combinations
from math import comb, pi, sin, sqrt, atan2

rng = np.random.default_rng(0)

def hyperplanes(P, d):
    H = []
    for F in combinations(range(len(P)), d):
        Q = P[list(F)]
        M = Q[1:] - Q[0]
        # normal = null vector of M
        _, sv, vt = np.linalg.svd(M)
        u = vt[-1]
        H.append((u, u @ Q[0]))
    return H

def rho_float(P, d, nsamp=400000, refine=True):
    H = hyperplanes(P, d)
    U = np.array([h[0] for h in H]); m = np.array([h[1] for h in H])
    X = rng.normal(size=(nsamp, d))
    X /= np.linalg.norm(X, axis=1)[:, None]
    X *= rng.random(nsamp)[:, None] ** (1.0 / d) if d > 0 else 1
    # also add sphere points (max often on the sphere)
    S = rng.normal(size=(nsamp, d)); S /= np.linalg.norm(S, axis=1)[:, None]
    X = np.vstack([X, S])
    f = lambda Y: np.min(np.abs(Y @ U.T - m), axis=1)
    v = f(X)
    best = X[np.argsort(v)[-50:]]
    bv = v.max()
    if refine:  # random local search from the 50 best samples
        for x0 in best:
            x = x0.copy(); fx = f(x[None])[0]; step = 0.02
            for _ in range(3000):
                y = x + step * rng.normal(size=d)
                if np.linalg.norm(y) > 1: y /= np.linalg.norm(y)
                fy = f(y[None])[0]
                if fy > fx: x, fx = y, fy
                else: step *= 0.999
            bv = max(bv, fx)
    return bv

# 1) lambda_2(5) cluster
P5 = 1e-12 * np.array([(0, 0), (1e6, 0), (686808, 111689), (134167, -477248), (619207, -873598)], float)
r5 = rho_float(P5, 2)
print(f"[float] rho(P5) ~ {r5:.7f}   (paper: <= 0.1705; comment: 0.1704421)")
dirs = sorted((atan2(*(P5[j] - P5[i])[::-1]) % pi) for i, j in combinations(range(5), 2))
gaps = [b - a for a, b in zip(dirs, dirs[1:])] + [dirs[0] + pi - dirs[-1]]
G = max(gaps)
print(f"[float] cluster limit: largest direction gap G = {G/(pi/10):.4f} * pi/10, sin(G/2) = {sin(G/2):.7f}")
print(f"[float] compare sin(pi/18) = {sin(pi/18):.7f}, sin(pi/20) = {sin(pi/20):.7f}")
# concyclic test for the 5 points (not on a circle)
A = np.array([[x, y, x*x + y*y, 1] for x, y in P5 / 1e-6])
print("[float] concyclicity determinants of 4-subsets (nonzero => not concyclic):",
      [f"{np.linalg.det(A[list(c)]):.3e}" for c in combinations(range(5), 4)][:3])

# 2) Fig d3: rho(P_0.3), Lemma B-moment with d=3, theta_k=(k-1/2)pi/4, eta=1/4
def moment_points(thetas, d, eta, s):
    pts = []
    for t in thetas:
        x = -1 / np.tan(t)
        z = s / (1j - x)
        pts.append([eta * x**e for e in range(1, d - 1)] + [z.real, z.imag])
    return np.array(pts)
th = [(k - 0.5) * pi / 4 for k in range(1, 5)]
for s in [0.3, 0.03, 0.003]:
    P = moment_points(th, 3, 0.25, s)
    print(f"[float] Fig d3: s={s}: max|y|={np.linalg.norm(P,axis=1).max():.3f}, rho(P_s) ~ {rho_float(P,3,200000):.4f}  (sin(pi/8)={sin(pi/8):.4f}; paper: ~0.49 at s=0.3)")

# 3) Simplices numerics ratios
for val, ref, lab in [(0.38307, sin(pi/8), "d=3"), (0.31170, sin(pi/10), "d=4")]:
    print(f"[float] {lab}: {val}/{ref:.6f} = {val/ref:.5f}")

# 4) Second-moment lemma (as stated) at n=d+1 with eps <= sin(pi/(2(d+1))):
#    K eps - 1/(K eps) > (1-eps^2-2eps^3)/(6(2+theta)), theta=(n-d)/(n(d-1)).
print("[float] simplex lower bound implied by Lemma second-moment IF it applies to any P with eps=rho(P):")
for d in range(2, 12):
    n = d + 1; K = comb(n, d); th_ = (n - d) / (n * (d - 1)); e = sin(pi / (2 * (d + 1)))
    c = (1 - e**2 - 2 * e**3) / (6 * (2 + th_)); kap = (c + sqrt(c * c + 4)) / 2
    print(f"   d={d}: (d+1)*lambda >= {kap:.4f}  vs 46/45={46/45:.4f}")

# 5) regular simplex rho (sanity: rho >= 2/d)
for d in [3, 4]:
    V = np.eye(d + 1) - 1.0 / (d + 1)
    # orthonormal coordinates of the hyperplane sum=0
    q, _ = np.linalg.qr(V.T)
    B = V @ q[:, :d]
    B /= np.linalg.norm(B, axis=1)[:, None]
    print(f"[float] regular simplex d={d}: rho ~ {rho_float(B, d, 200000):.4f}, 2/d = {2/d:.4f}, sin(pi/(2(d+1))) = {sin(pi/(2*(d+1))):.4f}")
