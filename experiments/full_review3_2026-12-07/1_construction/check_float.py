"""FLOATING-POINT sanity checks (not certificates) for packet 1_construction.
Estimate rho(P_s) by sampling the ball (grid lower bound) and compare with sin(G/2)."""
import numpy as np
from itertools import combinations

def points(thetas, d, s, eta=None):
    x = -1/np.tan(np.array(thetas))
    base = np.stack([x**e for e in range(1, d-1)], axis=1) if d > 2 else np.zeros((len(x), 0))
    if eta is None:
        m = np.max(np.sum(base**2, axis=1)) if d > 2 else 0
        eta = 0.99*np.sqrt(0.5/m) if m > 0 else 1.0
    lift = 1/(1j - x)
    return np.hstack([eta*base, (s*lift.real)[:, None], (s*lift.imag)[:, None]])

def hyperplanes(Y, d):
    H = []
    for F in combinations(range(len(Y)), d):
        A = Y[list(F)]
        M = A[1:] - A[0]
        nvec = np.linalg.svd(M)[2][-1]          # normal
        H.append((nvec, nvec @ A[0]))
    return H

def rho_est(Y, d, samples):
    H = hyperplanes(Y, d)
    D = np.min(np.stack([np.abs(samples @ n - c) for n, c in H]), axis=0)
    return D.max()

rng = np.random.default_rng(1)
def ball_samples(d, N):
    v = rng.normal(size=(N, d)); v /= np.linalg.norm(v, axis=1)[:, None]
    r = rng.random(N)**(1/d)
    return np.vstack([v, v*r[:, None]])      # sphere + interior

cases = [
  ("d=2 n=3 simplex", 2, [(k-0.5)*np.pi/3 for k in (1, 2, 3)], np.pi/3),
  ("d=2 n=4 seed N=6", 2, [np.pi*b/6 + 0.2 for b in (0, 1, 2, 4)], np.pi/6),
  ("d=3 n=4 simplex", 3, [(k-0.5)*np.pi/4 for k in (1, 2, 3, 4)], np.pi/4),
  ("d=3 n=5 seed N=9", 3, [np.pi*b/9 + 0.1 for b in (0, 1, 2, 3, 6)], np.pi/9),
  ("d=4 n=5 simplex", 4, [(k-0.5)*np.pi/5 for k in range(1, 6)], np.pi/5),
]
for name, d, th, G in cases:
    S = ball_samples(d, 400000)
    out = []
    for s in (0.5, 1e-2, 1e-4):
        Y = points(th, d, s)
        assert np.all(np.linalg.norm(Y, axis=1) <= 1)
        out.append(rho_est(Y, d, S))
    print(f"{name}: rho_est(s=.5,1e-2,1e-4) = {[round(v,5) for v in out]}  sin(G/2) = {np.sin(G/2):.5f}")

# Lemma (iii), j=d-1: phi_* = G/2 for random direction sets (float)
for trial in range(5):
    dirs = np.sort(rng.random(rng.integers(1, 6))*np.pi)
    vs = np.linspace(0, np.pi, 200001)
    dist = np.min(np.abs(((vs[:, None] - dirs[None, :]) + np.pi/2) % np.pi - np.pi/2), axis=1)
    phi = dist.max()
    g = np.diff(np.concatenate([dirs, [dirs[0]+np.pi]])).max()
    print(f"phi_* = {phi:.5f}  G/2 = {g/2:.5f}")
