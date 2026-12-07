"""FLOATING POINT exploration (not a certificate) of the new incidence lemma:
  sum_F delta_F^2 <= (1+theta) sum_F s_F^2  for every unit v,
with (s_F, tau_F) = (sin psi, m cos psi) of H(F) for independent F and (1, 0) for dependent F,
delta_F = m0 - tau_F, m0 the mean height. Also checks the per-F inequality
  s_F^2 >= (1/d) sum_{p in F} (t_p - tau_F)^2  (localisation).
"""
import numpy as np
from itertools import combinations

rng = np.random.default_rng(7)
worst = 0.0
for trial in range(3000):
    d = int(rng.integers(2, 5)); n = int(rng.integers(d + 1, d + 5))
    P = rng.normal(size=(n, d)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
    P *= rng.uniform(0.2, 1.0, size=(n, 1)) ** (1 / d)
    if trial % 5 == 0 and d >= 3:   # force a dependent subset
        P[2] = 0.5 * (P[0] + P[1])
    if trial % 7 == 0:              # points on the sphere
        P /= np.linalg.norm(P, axis=1)[:, None]
    v = rng.normal(size=d); v /= np.linalg.norm(v)
    t = P @ v; m0 = t.mean()
    theta = (n - d) / (n * (d - 1))
    Sd = Ss = 0.0
    for Fs in combinations(range(n), d):
        Q = P[list(Fs)]
        A = np.hstack([Q, -np.ones((d, 1))])
        _, sv, Vt = np.linalg.svd(A)
        if sv[-1] < 1e-9 * sv[0] or np.linalg.norm(Vt[-1][:d]) < 1e-12:
            s, tau = 1.0, 0.0
        else:
            w = Vt[-1]; u = w[:d]; mm = w[d]; nu = np.linalg.norm(u); u, mm = u / nu, mm / nu
            if u @ v < 0: u, mm = -u, -mm
            c = u @ v; s, tau = np.sqrt(max(0, 1 - c * c)), mm * c
        assert np.mean((t[list(Fs)] - tau) ** 2) <= s * s + 1e-9
        Sd += (m0 - tau) ** 2; Ss += s * s
    worst = max(worst, Sd / ((1 + theta) * Ss))
print("max of sum delta^2 / ((1+theta) sum s^2) over 3000 random cases (float):", round(worst, 4))
