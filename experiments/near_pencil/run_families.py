#!/usr/bin/env python3
"""FLOATING POINT. n^2 rho(P_n) for candidate families and growing n; rho by rho_bb (tol 0.5%: the printed value is
the certified-up-to-rounding lower bound L, and rho <= (1+TOL) L).
Usage: python3 -I run_families.py GROUP [nmax]     (GROUP in: base, scale, spread, clusters, mixed)
Prints one row per (family, n): n^2 L, time, and concentration fractions c(r) for r = 1/n, n^-1/2, 0.1."""
import sys, os, time, math, json, platform
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rho_bb import rho_bb
import families as F

GROUP = sys.argv[1]
ONLY = sys.argv[3] if len(sys.argv) > 3 else None   # substring filter on family names
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 64
TOL = 0.01
NS = [n for n in (8, 12, 16, 24, 32, 48, 64, 96, 128) if n <= NMAX]
if GROUP == 'clusters2':
    NS = [n for n in (14, 21, 28, 42, 56, 84, 112) if n <= NMAX]   # multiples of 7

def circ_centres(k, R=0.6):
    return [(R * math.cos(2 * math.pi * j / k + 0.3), R * math.sin(2 * math.pi * j / k + 0.3)) for j in range(k)]

fams = {
  'base': {
    'ring R=1.3/n (best small-n family)': lambda n: F.ring(n, 1.3 / n),
    'ring R=1.6/n': lambda n: F.ring(n, 1.6 / n),
    'ring R=2/n': lambda n: F.ring(n, 2.0 / n),
    'additive cluster r=1e-9': lambda n: F.additive_cluster(n, 1e-9),
    'inscribed regular n-gon': lambda n: F.ring(n, 1.0),
  },
  'scale': {
    'additive cluster r=1/n^2': lambda n: F.additive_cluster(n, 1 / n**2),
    'additive cluster r=1/n': lambda n: F.additive_cluster(n, 1 / n),
    'additive cluster r=n^-1/2': lambda n: F.additive_cluster(n, n**-0.5),
    'additive cluster r=0.5': lambda n: F.additive_cluster(n, 0.5),
    'additive circle R=1/n^2': lambda n: F.additive_circle(n, 1 / n**2),
    'additive circle R=1/n': lambda n: F.additive_circle(n, 1 / n),
    'additive circle R=n^-1/2': lambda n: F.additive_circle(n, n**-0.5),
    'additive circle R=0.5': lambda n: F.additive_circle(n, 0.5),
    'ring R=3/n': lambda n: F.ring(n, 3.0 / n),
    'ring R=n^-1/2': lambda n: F.ring(n, n**-0.5),
    'ring R=0.3': lambda n: F.ring(n, 0.3),
  },
  'spread': {
    'uniform random in B (seed 1)': lambda n: F.random_disc(n, 1),
    'uniform random in B (seed 2)': lambda n: F.random_disc(n, 2),
    'uniform random in D(0,0.2) (seed 1)': lambda n: F.random_disc(n, 1, R=0.2),
    'square grid filling B': lambda n: F.grid(n),
    'jittered grid sigma=0.2h (seed 1)': lambda n: F.jittered_grid(n, 0.2, 1),
    'noisy segment len 1, sigma .02 (seed 1)': lambda n: F.noisy_segment(n, 1),
    'arc R=1 span pi/3 (equal)': lambda n: F.arc(n, 1.0, math.pi / 3),
    'arc R=0.5 span pi (random, seed 1)': lambda n: F.arc(n, 0.5, math.pi, seed=1),
    'two concentric rings R=1/2,1 (n/2 each)': lambda n: np.vstack([F.ring(n // 2, 0.5), F.ring(n - n // 2, 1.0, phase=0.1)]),
  },
  'clusters': {
    '2 tiny additive clusters (r=1e-9) at +-0.5 e1': lambda n: F.tiny_clusters(n, 2, 1e-9, [(-0.5, 0), (0.5, 0)]),
    '4 tiny additive clusters on circle .6': lambda n: F.tiny_clusters(n, 4, 1e-9, circ_centres(4)),
    'k=round(sqrt n) tiny clusters on circle .6': lambda n: F.tiny_clusters(n, max(2, round(math.sqrt(n))), 1e-9, circ_centres(max(2, round(math.sqrt(n))))),
    'k=round(sqrt n) tiny clusters, random centres in D(0,.8) (seed 3)': lambda n: F.tiny_clusters(n, max(2, round(math.sqrt(n))), 1e-9, [tuple(c) for c in F.random_disc(max(2, round(math.sqrt(n))), 3, R=0.8)]),
    '2 additive clusters r=0.1 at +-0.5 e1': lambda n: F.tiny_clusters(n, 2, 0.1, [(-0.5, 0), (0.5, 0)]),
    '2 rings R=1.3/(n/2) at +-0.5 e1': lambda n: np.vstack([F.ring(n // 2, 2.6 / n, (-0.5, 0)), F.ring(n - n // 2, 2.6 / n, (0.5, 0))]),
  },
  'scale2': {
    'additive cluster r=4/n': lambda n: F.additive_cluster(n, 4 / n),
    'additive cluster r=16/n': lambda n: F.additive_cluster(n, 16 / n),
    'additive cluster r=n^-3/4': lambda n: F.additive_cluster(n, n**-0.75),
    'additive circle R=4/n': lambda n: F.additive_circle(n, 4 / n),
    'additive circle R=n^-3/4': lambda n: F.additive_circle(n, n**-0.75),
  },
  'clusters2': {
    '1 tiny additive cluster at (0.5,0)': lambda n: F.additive_cluster(n, 1e-9, (0.5, 0.0)),
    '3 tiny additive clusters on circle .5': lambda n: F.tiny_clusters(n, 3, 1e-9, circ_centres(3, 0.5)),
    '7 tiny additive clusters: centre + hexagon .6': lambda n: F.tiny_clusters(n, 7, 1e-9, [(0.0, 0.0)] + circ_centres(6, 0.6)),
  },
  'mixed': {
    f'tiny cluster fraction {f} + uniform rest (seed 1)': (lambda f: (lambda n: F.mixed(n, f, 1)))(f)
    for f in (1.0, 0.5, 0.25)
  },
}

def main():
    out = []
    print(f"# group={GROUP} ns={NS} python={platform.python_version()} numpy={np.__version__} (FLOATING POINT)")
    print(f"# columns: family | n | n^2 rho (lower bound L; rho <= {1+TOL:.3f} L) | time s | c(1/n) c(n^-1/2) c(0.1)")
    for name, gen in fams[GROUP].items():
        if ONLY and ONLY not in name:
            continue
        for n in NS:
            P = gen(n)
            assert len(P) == n
            if np.hypot(P[:, 0], P[:, 1]).max() > 1 + 1e-12:
                print(f'{name:55s} | {n:4d} | skipped (points outside B)', flush=True)
                continue
            t0 = time.time()
            r, x = rho_bb(P, tol=TOL)
            dt = time.time() - t0
            c = F.concentration(P, [1 / n, n**-0.5, 0.1])
            print(f"{name:55s} | {n:4d} | {n*n*r:9.4f} | {dt:6.1f} | {c[0]:.2f} {c[1]:.2f} {c[2]:.2f}", flush=True)
            out.append(dict(family=name, n=n, n2rho_lower=n * n * r, time=dt, conc=c, argmax=list(map(float, x))))
    with open(f'results_{GROUP}' + (f'_{ONLY}'.replace(' ', '_').replace('/', '_') if ONLY else '') + '.json', 'w') as fh:
        json.dump(out, fh, indent=1)

if __name__ == '__main__':
    main()
