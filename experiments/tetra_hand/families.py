#!/usr/bin/env python3
"""FLOATING POINT. Random tetrahedra with vertices in B^3 from several families (for exploration)."""
import numpy as np, math
from tools import to_ball

def unit(x): return x / np.linalg.norm(x, axis=-1, keepdims=True)

def sample(rng, fam):
    if fam == 'ball':
        P = unit(rng.normal(size=(4, 3))) * rng.uniform(0, 1, (4, 1)) ** (1 / 3)
    elif fam == 'sphere':
        P = unit(rng.normal(size=(4, 3)))
    elif fam == 'needle':          # near a line through the centre (the extremal regime)
        w = unit(rng.normal(size=3)); r = 10 ** rng.uniform(-3, -0.3)
        t = rng.uniform(-1, 1, 4); E = rng.normal(size=(4, 3)); E -= np.outer(E @ w, w)
        P = to_ball(np.outer(t, w) + r * E)
    elif fam == 'needle_off':      # near a line not through the centre
        w = unit(rng.normal(size=3)); q = rng.normal(size=3); q -= (q @ w) * w; q = unit(q) * rng.uniform(0, 1)
        r = 10 ** rng.uniform(-3, -0.5); L = math.sqrt(max(1 - q @ q, 0))
        t = rng.uniform(-L, L, 4); E = rng.normal(size=(4, 3))
        P = to_ball(q + np.outer(t, w) + r * E)
    elif fam == 'cluster':         # small cluster anywhere
        c = unit(rng.normal(size=3)) * rng.uniform(0, 1) ** (1 / 3); r = 10 ** rng.uniform(-3, -0.5)
        P = to_ball(c + r * rng.normal(size=(4, 3)))
    elif fam == 'flat':            # near a plane
        n = unit(rng.normal(size=3)); h = rng.uniform(-1, 1); X = unit(rng.normal(size=(4, 3))) * rng.uniform(0, 1, (4, 1)) ** 0.5
        X -= np.outer(X @ n, n); X += (h + 10 ** rng.uniform(-3, -0.5) * rng.normal(size=4))[:, None] * n
        P = to_ball(X)
    elif fam == 'boundary':        # all vertices on S^2 near one point
        c = unit(rng.normal(size=3)); r = 10 ** rng.uniform(-2.5, -0.2)
        P = unit(c + r * rng.normal(size=(4, 3)))
    return P

FAMS = ['ball', 'sphere', 'needle', 'needle_off', 'cluster', 'flat', 'boundary']
