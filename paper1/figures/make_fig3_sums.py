#!/usr/bin/env python3
"""Figure fig:sums of the short version (Section 1.3): chord directions are sums of angles.
Left: points at angles 2*pi*b/6, b in {0,1,2,4}, on a circle about the centre; the chord through b and b' has
direction pi(b+b')/6 + pi/2 mod pi, and the six pair sums are all residues mod 6.
Right: the limit as the points shrink to the centre: the regular pencil of six lines (gaps pi/6); the marked point
is at distance sin(pi/12) from the two nearest lines.
Plotting only (floating point); no result depends on it.  Outputs: fig3_sums.pdf (vector), fig3_sums.png.
Sized for inclusion at 0.85\\textwidth (about 5.5 in).  Replaces the Figure-2 block of figures_src/make_figures.py."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import combinations
from math import pi, sin, cos

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 12})
N, S = 6, [0, 1, 2, 4]
# Okabe-Ito colours (colour-blind safe), one per residue k = s + t mod 6
cols = ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#56B4E9']
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.1))
th = np.linspace(0, 2 * pi, 400)

ax = axs[0]
ax.plot(np.cos(th), np.sin(th), color='0.5', lw=1)
ax.plot(0, 0, 'k.', ms=4)
pts = {s: np.array([cos(2 * pi * s / N), sin(2 * pi * s / N)]) for s in S}
for s, t in combinations(S, 2):
    k = (s + t) % N
    ax.plot(*zip(pts[s], pts[t]), color=cols[k], lw=2)
    f = {(0, 2): 0.68, (1, 4): 0.42}.get((s, t), 0.5)      # label position along the chord, to avoid overlaps
    mid = (1 - f) * pts[s] + f * pts[t]
    ax.text(*mid, r'$%d{+}%d\equiv%d$' % (s, t, k), fontsize=11, color=cols[k], ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none', alpha=0.9))
for s, p in pts.items():
    ax.plot(*p, 'ko', ms=5, zorder=5)
    ax.text(*(p * (1.25 if s == 0 else 1.2)), r'$b=%d$' % s, ha='center', va='center', fontsize=12)
ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.3, 1.3)

ax = axs[1]
ax.plot(np.cos(th), np.sin(th), color='0.5', lw=1)
ax.plot(0, 0, 'k.', ms=4)
for k in range(N):
    ang = pi * k / N + pi / 2
    d = np.array([cos(ang), sin(ang)])
    ax.plot([-d[0], d[0]], [-d[1], d[1]], color=cols[k], lw=2)
    for e in (1, -1):
        ax.text(*(1.16 * e * d), r'$%d$' % k, color=cols[k], ha='center', va='center', fontsize=12)
# the farthest point: midway between the lines labelled 0 (angle pi/2) and 1 (angle pi/2 + pi/6)
mid = pi / 2 + pi / 12; p = np.array([cos(mid), sin(mid)])
for a_ in (pi / 2, pi / 2 + pi / 6):
    d = np.array([cos(a_), sin(a_)]); f = (p @ d) * d
    ax.plot(*np.array([p, f]).T, color='k', lw=1, ls='--')
ax.plot(*p, 'ko', ms=6, zorder=6)
s_ = np.linspace(0, pi / 6, 40); ax.plot(0.4 * np.cos(s_), 0.4 * np.sin(s_), color='0.2', lw=0.9)   # one gap
ax.text(0.58 * cos(pi / 12), 0.58 * sin(pi / 12), r'$\pi/6$', fontsize=12, ha='center', va='center')
ax.annotate(r'$\sin(\pi/12)$', p, xytext=(-1.55, 1.36), fontsize=12, ha='left', va='center',
            arrowprops=dict(arrowstyle='-', color='0.3', lw=0.7, shrinkA=1, shrinkB=4))
ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.6, 1.3); ax.set_ylim(-1.3, 1.45)
fig.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0, wspace=0.05)
plt.savefig('fig3_sums.png', dpi=200, bbox_inches='tight', pad_inches=0.03)
plt.savefig('fig3_sums.pdf', bbox_inches='tight', pad_inches=0.03)
sums = sorted((s + t) % N for s, t in combinations(S, 2))
dist = min(abs(sin(mid - (pi * k / N + pi / 2))) for k in range(N))
print('pair sums mod 6:', sums, ' distance of the marked point to the nearest line:', round(dist, 6),
      ' sin(pi/12) =', round(sin(pi / 12), 6))
