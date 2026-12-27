#!/usr/bin/env python3
"""Figure for Lemma two-caps ("Two balls"), d = 2, with v pointing up: the unit disc, the mean height tbar of the
points, one spanned line H with tilt psi and level tau_H, its eps-slab (shaded, clipped to the disc), the height
tbar - L_H - eps below which the slab cannot reach inside the disc (Lemma localisation(i)), and the small ball Q
tangent to the circle at -v, whose top is at height tbar - a - eps with a > L_H, so that the slab misses Q.
Plotting only (floating point); no result depends on it.  Output: fig9_twoballs.pdf (vector).
Sized for inclusion at 0.45\\textwidth."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 12})

tbar, eps = 0.2, 0.08                         # mean height and slab half-width
psi, tau = 0.35, 0.05                         # tilt and level of H
u = np.array([np.sin(psi), np.cos(psi)])      # unit normal of H; v = (0, 1)
m = tau / np.cos(psi)                         # H = {<x,u> = m}, level tau = m <u,v>
sH = np.sin(psi); LH = sH + (tbar - tau)      # L_H = s_H + Delta_H
low = tbar - LH - eps                         # slab stays above this height in the disc
a = LH + 0.06                                 # any a > L_H
R = (1 + tbar - a - eps) / 2                  # Q = ball of radius R tangent at -v, top at tbar - a - eps
assert 2 * R - 1 < low

fig, ax = plt.subplots(figsize=(4.4, 4.4))
disc = Circle((0, 0), 1, fill=False, lw=1.2, color='k')
ax.add_patch(disc)
t = np.array([-u[1], u[0]])                   # direction of H
strip = Polygon([m * u + eps * u - 3 * t, m * u + eps * u + 3 * t, m * u - eps * u + 3 * t, m * u - eps * u - 3 * t],
                closed=True, color='#0072B2', alpha=0.25, lw=0)
ax.add_patch(strip); strip.set_clip_path(Circle((0, 0), 1, transform=ax.transData))
line, = ax.plot(*np.array([m * u - 3 * t, m * u + 3 * t]).T, color='#0072B2', lw=1.4)
line.set_clip_path(Circle((0, 0), 1, transform=ax.transData))
ax.add_patch(Circle((0, -1 + R), R, color='#D55E00', alpha=0.35, lw=0))
xs = lambda h: np.sqrt(1 - h ** 2)
ax.plot([-xs(tbar), xs(tbar)], [tbar, tbar], 'k--', lw=1)
ax.plot([-xs(low), xs(low)], [low, low], 'k:', lw=1.2)
ax.annotate('', xy=(1.22, 0.55), xytext=(1.22, 0.05), arrowprops=dict(arrowstyle='->', lw=1.2))
ax.text(1.27, 0.3, r'$v$', va='center')
ax.text(xs(tbar) + 0.04, tbar, r'$\bar t$', va='center')
ax.text(xs(low) + 0.04, low, r'$\bar t-L_H-\varepsilon$', va='center')
ax.text(-0.62, -0.05, r'$H$', color='#0072B2')
ax.text(0, -1 + R, r'$Q$', ha='center', va='center')
ax.set_xlim(-1.08, 1.75); ax.set_ylim(-1.08, 1.08); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig9_twoballs.pdf', bbox_inches='tight', pad_inches=0.02)
