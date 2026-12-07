"""FLOATING POINT (evidence only). 'Clusters on a circle are not always best' (n=5, d=2):
For a cluster on a circle the limit line directions are (up to sign/shift) the pair sums
theta_i+theta_j mod pi. Minimise the largest gap over REAL theta (not only multiples of pi/N),
and compare with pi/9 (lattice optimum, p_2(5)=9) and with the paper's non-circle cluster
(largest gap ~1.0904*pi/10).
"""
import numpy as np
from itertools import combinations
from math import pi
from scipy.optimize import minimize

rng = np.random.default_rng(1)
pairs = list(combinations(range(5), 2))

def maxgap(th):
    s = np.sort(np.array([(th[i] + th[j]) % pi for i, j in pairs]))
    g = np.diff(np.concatenate([s, [s[0] + pi]]))
    return g.max()

# LP-free approach: smooth max via many random restarts of Nelder-Mead on maxgap
best = (10, None)
for r in range(3000):
    x0 = rng.random(5) * pi
    res = minimize(maxgap, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 20000})
    if res.fun < best[0]:
        best = (res.fun, res.x)
print(f"[float] best largest gap over real theta: {best[0]/(pi/10):.6f} * pi/10   (pi/9 = {10/9:.6f} * pi/10)")
print(f"[float] paper's non-circle cluster: 1.0904 * pi/10")
th = np.sort(best[1] % pi)
print("[float] theta/pi (shifted to start at 0):", np.round((th - th[0]) / pi, 6))
