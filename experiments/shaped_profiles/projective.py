#!/usr/bin/env python3
"""Projective images of the additive cluster (FLOATING POINT exploration).

The additive cluster of ../near_pencil/NOTES.md (O2) with m points on a circle of radius 1/2 has exactly N = a(m-a+1)
spanned directions, equally spaced (largest gap pi/N); most directions are realised by 2 chords. A projective map
T(p) = p / (1 + kappa <e, p>) has derivative the identity at 0, sends lines to lines, but sends parallel chords to
chords concurrent at a point of the image of the line at infinity; so coinciding directions split. We measure the
number of distinct directions, the largest gap relative to pi/N and to pi/(number of chords), and the local
irregularity (largest gap / mean gap in windows).

  python3 -I projective.py
"""
import math
import numpy as np


def two_ap_basis(m):
    a = (m + 1) // 2
    N = a * (m - a + 1)
    b = list(range(a)) + [a * j for j in range(1, m - a + 1)]
    return np.array(b, float), N


def additive_points(m):
    b, N = two_ap_basis(m)
    th = math.pi * (b + 0.5) / N
    z = np.sin(th) * np.exp(-1j * th)          # circle of radius 1/2 through 0, centre -i/2
    z = z + 0.5j                               # centre the circle at the origin
    return np.stack([z.real, z.imag], 1), N


def directions(P):
    I, J = np.triu_indices(len(P), 1)
    v = P[J] - P[I]
    return np.sort(np.mod(np.arctan2(v[:, 1], v[:, 0]), math.pi))


def gap_stats(D, tol=1e-11):
    D = np.sort(D)
    g = np.diff(np.concatenate([D, [D[0] + math.pi]]))
    distinct = int(np.sum(g > tol))
    gg = g[g > tol]
    return distinct, float(gg.max())


def main():
    print('# FLOATING POINT. T(p) = p / (1 + kappa p_x) applied to the additive cluster (circle of radius 1/2 about 0).')
    print('# N_add = number of directions of the additive cluster; C = C(m,2) chords.')
    for m in (16, 32, 64):
        P, N = additive_points(m)
        C = m * (m - 1) // 2
        for kappa in (0.0, 0.01, 0.1, 0.3, 0.6, 0.9):
            Q = P / (1 + kappa * P[:, :1])
            D = directions(Q)
            nd, G = gap_stats(D)
            # windowed irregularity: max gap / mean gap over 16 windows
            Ds = np.sort(D)
            g = np.diff(np.concatenate([Ds, [Ds[0] + math.pi]]))
            mids = np.mod(Ds + g / 2, math.pi)
            irr = []
            for w in range(16):
                sel = (mids >= w * math.pi / 16) & (mids < (w + 1) * math.pi / 16) & (g > 1e-11)
                if sel.any():
                    irr.append(g[sel].max() / g[sel].mean())
            print(f'm={m:3d} kappa={kappa:4.2f}: distinct dirs={nd:5d} (N_add={N}, C={C})  largest gap x N_add/pi = {G * N / math.pi:.3f}'
                  f'  x C/pi = {G * C / math.pi:.3f}   window max/mean gap: median {np.median(irr):.2f}, max {max(irr):.2f}')


if __name__ == '__main__':
    main()
