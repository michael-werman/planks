#!/usr/bin/env python3
"""Figure for Section 5.1 (three points, the six-arc proof): a triangle in the disc, the chords cut by its side lines,
their six endpoints P_0, ..., P_5 in counter-clockwise order (chord k joins P_k and P_{k+3}), the arcs of angles
2 pi t_0, ..., 2 pi t_5 between them, and the arc midpoint M_k farthest from the three lines, with its perpendiculars
to the lines (all of length at least 1/2).
Plotting only (floating point); no result depends on it.  Output: fig8_sixarc.pdf (vector).
Sized for inclusion at 0.55\\textwidth."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 12})

V = np.array([[-0.45, -0.25], [0.35, -0.42], [0.10, 0.40]])        # vertices in the disc
cols = ['#0072B2', '#D55E00', '#009E73']    # Okabe-Ito (colour-blind safe)
lss = ['-', '--', '-.']                      # side lines also differ in style (greyscale)


def chord(a, b):
    """Endpoint angles of the chord of the unit circle on the line through a and b."""
    d = (b - a) / np.linalg.norm(b - a)
    s0 = -a @ d; disc = s0 ** 2 - (a @ a - 1)
    return [np.arctan2(*(a + (s0 + e * np.sqrt(disc)) * d)[::-1]) % (2 * np.pi) for e in (-1, 1)]


ends = []                                    # (angle, line index)
for l, (i, j) in enumerate([(0, 1), (1, 2), (2, 0)]):
    ends += [(ang, l) for ang in chord(V[i], V[j])]
ends.sort()
ang = np.array([e[0] for e in ends]); lin = [e[1] for e in ends]
assert all(lin[k] == lin[k + 3] for k in range(3)), lin            # chord k joins P_k and P_{k+3}
arc = (np.roll(ang, -1) - ang) % (2 * np.pi)                         # arc from P_k to P_{k+1}
mid = ang + arc / 2


def dist(x, l):
    i, j = [(0, 1), (1, 2), (2, 0)][l]
    d = V[j] - V[i]; n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    return abs((x - V[i]) @ n), x - ((x - V[i]) @ n) * n            # distance and foot


M = [np.array([np.cos(m), np.sin(m)]) for m in mid]
best = max(range(6), key=lambda k: min(dist(M[k], l)[0] for l in range(3)))
assert min(dist(M[best], l)[0] for l in range(3)) >= 0.5

fig, ax = plt.subplots(figsize=(4.6, 4.6))
th = np.linspace(0, 2 * np.pi, 721)
ax.plot(np.cos(th), np.sin(th), color='0.45', lw=0.9)
for l in range(3):
    a = [e[0] for e in ends if e[1] == l]
    P = np.array([[np.cos(x), np.sin(x)] for x in a])
    ax.plot(*P.T, color=cols[l], lw=1.4, ls=lss[l])
ax.fill(*V.T, color='0.85', zorder=0)
ax.plot(*V.T, 'ko', ms=3)
for k in range(6):
    P = np.array([np.cos(ang[k]), np.sin(ang[k])])
    ax.plot(*P, 'o', color=cols[lin[k]], ms=5, zorder=4)
    ax.text(*(1.13 * P), '$P_%d$' % k, ha='center', va='center', fontsize=12)
    c = 0.86
    m = mid[k] + (arc[k] / 4 if k == best else 0)       # keep the label of the chosen arc off M_k
    ax.text(c * np.cos(m), c * np.sin(m), '$t_%d$' % k, ha='center', va='center', fontsize=10, color='0.3')
Mb = M[best]
for l in range(3):
    _, foot = dist(Mb, l)
    ax.plot(*np.array([Mb, foot]).T, color=cols[l], lw=0.9, ls=':')
ax.plot(*Mb, marker='*', color='k', ms=13, zorder=5)
ax.text(*(1.14 * Mb), '$M_%d$' % best, ha='center', va='center', fontsize=13)
ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig8_sixarc.pdf', bbox_inches='tight', pad_inches=0.02)
print('best arc', best, 'min distance', min(dist(Mb, l)[0] for l in range(3)), 'arcs/(2pi)', np.round(arc / (2 * np.pi), 3))
