#!/usr/bin/env python3
"""Figure for Lemma lem:pole (a ball near a pole), schematic planar section, not to scale.
v points up; heights t = <x, v>. Most points lie in a band around the mean height m0 (Lemma lem:heights).
D = ball of radius r about (1 - r) v. A shallow line H spanned by two high points meets D with its eps-slab;
every point of the disc on H has height >= t_* (dashed line). A steep line spanned by two low points can also
meet D, but there are few steep hyperplanes (tilt budget). A shallow line through low points misses D.
Plotting only (floating point); no result depends on it."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
import matplotlib.transforms as mtransforms
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True})
BLUE, RED, GREEN = '#0072B2', '#D55E00', '#009E73'   # Okabe-Ito (colour-blind safe)

r, eps, m0, w, tstar = 0.2, 0.05, -0.15, 0.1, 0.45

def clip_line(p, q):
    """Chord of the unit disc on the line through p, q."""
    d = (q - p) / np.linalg.norm(q - p)
    b = p @ d; c = p @ p - 1
    s = np.sqrt(b * b - c)
    return p + (-b - s) * d, p + (-b + s) * d

fig, ax = plt.subplots(figsize=(4.4, 4.4))
th = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(th), np.sin(th), color='0.4', lw=1)

# band of heights around m0
xb = np.sqrt(1 - np.minimum(1, np.array([m0 - w, m0 + w]) ** 2))
band = Polygon([[-xb[0], m0 - w], [xb[0], m0 - w], [xb[1], m0 + w], [-xb[1], m0 + w]], closed=True,
               color='0.88', lw=0)
ax.add_patch(band)
ax.text(-0.9, m0 - w - 0.13, r'$t_p\approx m_0$', fontsize=14)

# t = t_* line
xt = np.sqrt(1 - tstar ** 2)
ax.plot([-xt, xt], [tstar, tstar], color='0.3', lw=0.8, ls=(0, (4, 3)))
ax.text(xt - 0.02, tstar - 0.12, r'$t=t_*$', fontsize=13, ha='right')

# ball D near the pole
ax.add_patch(Circle((0, 1 - r), r, facecolor=BLUE, alpha=0.18, edgecolor=BLUE, lw=1))
ax.text(0.22, 1 - r + 0.02, '$D$', fontsize=15, color=BLUE)

# axis and v
ax.annotate('', xy=(0, 1), xytext=(0, 0), arrowprops=dict(arrowstyle='->', lw=1.2))
ax.plot(0, 0, 'k.', ms=4)
ax.text(0.05, 0.9, '$v$', fontsize=15)

# points
rng = np.random.default_rng(3)
low = np.stack([rng.uniform(-0.75, 0.75, 14), rng.uniform(m0 - 0.8 * w, m0 + 0.8 * w, 14)], 1)
low[0] = [-0.30, -0.20]; low[1] = [-0.26, -0.10]     # spanning the steep line
low[2] = [-0.70, -0.17]; low[3] = [0.62, -0.12]      # spanning the low shallow line
high = np.array([[-0.55, 0.55], [0.45, 0.72]])

# shallow H through two high points, with its eps-slab
a, b = clip_line(high[0], high[1])
disc = Circle((0, 0), 1, transform=ax.transData)
ang = np.degrees(np.arctan2(*(high[1] - high[0])[::-1]))
slab = Rectangle((-3, -eps), 6, 2 * eps, color=RED, alpha=0.15, lw=0,
                 transform=mtransforms.Affine2D().rotate_deg(ang).translate(*high[0]) + ax.transData)
ax.add_patch(slab); slab.set_clip_path(disc)
ax.plot([a[0], b[0]], [a[1], b[1]], color=RED, lw=1.6)
ax.text(-0.99, 0.63, 'shallow $H$', fontsize=13, color=RED)

# steep line through two low points
a, b = clip_line(low[0], low[1])
ax.plot([a[0], b[0]], [a[1], b[1]], color=GREEN, lw=1.4, ls=':')
ax.text(0.12, 0.26, 'steep:\nfew', fontsize=12.5, color=GREEN)

# shallow line through low points: misses D
a, b = clip_line(low[2], low[3])
ax.plot([a[0], b[0]], [a[1], b[1]], color='0.45', lw=1.1, ls='-.')

ax.scatter(low[:, 0], low[:, 1], s=12, color='k', zorder=5)
ax.scatter(high[:, 0], high[:, 1], s=16, color=RED, zorder=5, edgecolors='k', linewidths=0.5)

ax.set_aspect('equal'); ax.set_xlim(-1.05, 1.05); ax.set_ylim(-1.05, 1.05); ax.set_axis_off()
plt.tight_layout(); plt.savefig('fig7_pole.png', dpi=200); plt.savefig('fig7_pole.pdf')
