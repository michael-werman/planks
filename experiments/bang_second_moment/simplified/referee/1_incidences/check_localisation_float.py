# FLOATING POINT exploration of the localisation paragraph.
import numpy as np
rng = np.random.default_rng(0)
def ball(d):
    x = rng.normal(size=d); x /= np.linalg.norm(x); return x * rng.random()**(1/d)
bad = 0; worst = -1
for _ in range(20000):
    d = rng.integers(2,6)
    v = rng.normal(size=d); v /= np.linalg.norm(v)
    F = np.array([ball(d) for _ in range(d)])
    # hyperplane through F: u orthogonal to differences
    M = F[1:]-F[0]
    u = np.linalg.svd(M)[2][-1]; m = u@F[0]
    if u@v < 0: u, m = -u, -m
    a = u@v; s = np.sqrt(max(0,1-a*a)); tau = m*a
    worst = max(worst, max(abs(p@v - tau) - s for p in F))
    eps = rng.random()
    y = ball(d); y = y - (y@u - m)*u + rng.uniform(-eps,eps)*u
    if np.linalg.norm(y) <= 1:
        worst = max(worst, abs(y@v - tau) - s - eps)
print("max violation (should be <= ~1e-15):", worst)
