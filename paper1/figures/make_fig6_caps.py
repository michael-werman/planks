#!/usr/bin/env python3
"""Figure for Section 4 (three points): a triangle in the disc, its three side lines, and on the unit circle the caps
C_j = {e(theta): |theta - psi_j| <= R(tau_j)}, R(t) = arccos(1/2 - sin t), at distance >= 1/2 from line L_j, one on each
side of each line (indices j and j+3).  A point X of the circle in three caps of three different lines is marked.
Plotting only (floating point); no result depends on it.  Output: fig6_caps.pdf (vector)."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

V = np.array([[-0.16, -0.06], [0.14, -0.12], [0.03, 0.16]])           # vertices in the disc
cols = ['#2a6fb0', '#c0392b', '#2e8b57']
lines = []
for a, b in [(0, 1), (1, 2), (2, 0)]:
    d = V[b] - V[a]; u = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    psi = np.arctan2(u[1], u[0]) % np.pi                                # normal angle in [0, pi)
    u = np.array([np.cos(psi), np.sin(psi)]); p = u @ V[a]
    lines.append((psi, p, (a, b)))
lines.sort()
R = lambda t: np.arccos(0.5 - np.sin(t))

fig, ax = plt.subplots(figsize=(5.2, 5.2))
th = np.linspace(0, 2 * np.pi, 721)
ax.plot(np.cos(th), np.sin(th), color='0.55', lw=0.8)
for k, (psi, p, (a, b)) in enumerate(lines):
    c = cols[k]
    u = np.array([np.cos(psi), np.sin(psi)]); t = np.array([-u[1], u[0]])
    P0 = p * u; s = np.sqrt(max(0, 1 - p * p))
    ax.plot(*np.array([P0 - s * t, P0 + s * t]).T, color=c, lw=1.2)
    for side in (+1, -1):                                               # index j (side +1) and j+3 (side -1)
        tau = np.arcsin(-side * p)                                      # p_j = -sin tau_j, p_{j+3} = -p_j
        if tau < -np.pi / 6:
            continue
        cen = psi if side > 0 else psi + np.pi
        r = 1.04 + 0.05 * k
        a_ = np.linspace(cen - R(tau), cen + R(tau), 200)
        ax.plot(r * np.cos(a_), r * np.sin(a_), color=c, lw=3, solid_capstyle='butt')
        ax.plot([0.0, 0.97 * np.cos(cen)], [0.0, 0.97 * np.sin(cen)], color=c, lw=0.6, ls=':')
ax.fill(*V.T, color='0.85', zorder=0)
ax.plot(*V.T, 'ko', ms=3)
# best point of the circle
def mind(x):
    return min(abs(np.cos(psi) * x[0] + np.sin(psi) * x[1] - p) for psi, p, _ in lines)
g = np.linspace(0, 2 * np.pi, 20001)
vals = [mind((np.cos(x), np.sin(x))) for x in g]
xb = g[int(np.argmax(vals))]
X = np.array([np.cos(xb), np.sin(xb)])
ax.plot(*X, marker='*', color='k', ms=11)
ax.annotate('$X$', X, xytext=(8, 4), textcoords='offset points', fontsize=11)
ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig6_caps.pdf', bbox_inches='tight')
print('min distance at X: %.4f' % max(vals))
