# FLOATING POINT (evidence only): rho(P_{0.3}) for the fig:d3 configuration (Lemma B-moment, d=3, eta=1/4).
import numpy as np, itertools, math
rng = np.random.default_rng(0)
eta, s = 0.25, 0.3
ths = [(k-0.5)*math.pi/4 for k in range(1, 5)]
pts = []
for t in ths:
    x = -1/math.tan(t)
    z = s/(1j - x)
    pts.append(np.array([eta*x, z.real, z.imag]))
pts = np.array(pts)
print("norms", np.linalg.norm(pts, axis=1))
planes = []
for F in itertools.combinations(range(4), 3):
    a, b, c = pts[list(F)]
    u = np.cross(b-a, c-a); u /= np.linalg.norm(u)
    planes.append((u, u@a))
def f(X):
    return np.min(np.stack([np.abs(X@u - m) for u, m in planes]), axis=0)
best = 0
for _ in range(40):
    X = rng.normal(size=(200000, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
    X *= rng.random(200000)[:, None]**(1/3)
    best = max(best, f(X).max())
    Y = rng.normal(size=(200000, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]
    best = max(best, f(Y).max())
print("float: sampled lower estimate of rho(P_0.3) =", best)
print("offsets", [round(m, 4) for u, m in planes])
