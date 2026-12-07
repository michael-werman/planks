# FLOATING POINT experiments (evidence only, not checks).
# (A) Can arbitrary real angles in the Construction Theorem (d=2, n=4,5) give largest gap of pair sums mod pi
#     below pi/p_2(n)?  (B) rho(P_0.3) for fig:d3.
import math, random
from itertools import combinations
random.seed(1)

def maxgap(th, d):
    s = sorted((sum(c)) % math.pi for c in combinations(th, d))
    gaps = [s[i+1]-s[i] for i in range(len(s)-1)] + [s[0] + math.pi - s[-1]]
    return max(gaps)

def search(n, d, iters=20000, restarts=200):
    best = math.pi
    for r in range(restarts):
        th = [random.random()*math.pi for _ in range(n)]
        g = maxgap(th, d); step = 0.3
        for it in range(iters):
            t2 = [x + random.gauss(0, step) for x in th]
            g2 = maxgap(t2, d)
            if g2 <= g:
                th, g = t2, g2
            if it % 2000 == 1999: step *= 0.5
        best = min(best, g)
    return best

for n, p in [(4, 6), (5, 9)]:
    b = search(n, 2, iters=6000, restarts=60)
    print("n=%d: best max gap found %.6f ; pi/p_2(n) = %.6f ; pi/C(n,2) = %.6f" % (n, b, math.pi/p, math.pi/math.comb(n,2)))

# (B) fig:d3: d=3, theta_k=(k-1/2)pi/4, eta=1/4, s=0.3 ; rho estimated by sampling the ball surface + interior
import numpy as np
th = [(k-0.5)*math.pi/4 for k in range(1,5)]
pts = []
for t in th:
    x = -1/math.tan(t); z = 0.3/complex(-x, 1)  # s/(i - x)
    pts.append(np.array([0.25*x, z.real, z.imag]))
planes = []
for F in combinations(range(4), 3):
    a, b, c = (pts[i] for i in F)
    nrm = np.cross(b-a, c-a); nrm /= np.linalg.norm(nrm)
    planes.append((nrm, nrm @ a))
N = 400000
v = np.random.default_rng(0).normal(size=(N,3)); v /= np.linalg.norm(v, axis=1)[:,None]
r = np.random.default_rng(1).random(N)**(1/3)
X = np.vstack([v, v*r[:,None]])
D = np.min(np.stack([np.abs(X @ n - m) for n, m in planes]), axis=0)
print("fig d3: max|y_k| = %.4f ; rho(P_0.3) ~ %.4f (sampled lower estimate)" % (max(np.linalg.norm(p) for p in pts), D.max()))
