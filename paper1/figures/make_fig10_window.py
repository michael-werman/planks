#!/usr/bin/env python3
"""Figure fig:window (Appendix C): the regular pencil for K = 4 in the plane of e_1, e_2.  The eight cap centres
q_k = (cos(k pi/4), sin(k pi/4)); the window k = 0,1,2,3 (filled dots); its extreme caps C(q_0,s_4), C(q_3,s_4) shaded,
the two middle caps as outer arcs; the common point at angle 3 pi/8.
Plotting only (floating point); no result depends on it.  Output: fig10_window.pdf (vector)."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from math import pi, sin, cos

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 13})
K = 4
r = pi / 2 - pi / (2 * K)                       # angular radius of the caps
P = lambda t, R=1.0: np.array([R * np.cos(t), R * np.sin(t)])
fig, ax = plt.subplots(figsize=(4, 4))
th = np.linspace(0, 2 * pi, 400)
ax.plot(*P(th), color='0.4', lw=1)
cols = {0: '#0072B2', 1: '#009E73', 2: '#E69F00', 3: '#D55E00'}
for k in (0, 3):                                # extreme caps
    t = np.linspace(k * pi / K - r, k * pi / K + r, 200)
    ax.add_patch(Polygon(P(t).T, closed=True, color=cols[k], alpha=0.22, lw=0))
    ax.plot(*P(t), color=cols[k], lw=3)
for k, R in ((1, 1.32), (2, 1.42)):             # middle caps
    t = np.linspace(k * pi / K - r, k * pi / K + r, 200)
    ax.plot(*P(t, R), color=cols[k], lw=2)
for k in range(2 * K):
    t = k * pi / K
    ax.plot(*P(t), 'o', ms=6.5, mfc='k' if k < K else 'white', mec='k', zorder=5)
    ax.text(*P(t, 1.17), r'$q_%d$' % k, ha='center', va='center')
m = (K - 1) * pi / (2 * K)
ax.plot(*P(m), '*', ms=14, color='k', zorder=6)
for k in range(K):
    assert cos(m - k * pi / K) >= sin(pi / (2 * K)) - 1e-12
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.3, 1.5); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig10_window.pdf', bbox_inches='tight', pad_inches=0.02)
