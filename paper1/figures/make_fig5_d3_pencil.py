#!/usr/bin/env python3
"""Figure fig:d3 of the short version: the construction of Lemma lem:B-moment / Corollary cor:simplex for d = 3.
E = first coordinate axis; points y_k(s) = (eta*tau_k, s/(i - tau_k)), theta_k = (k - 1/2) pi/4, tau_k = -cot theta_k.
Left: the simplex for a moderate scale (s = 0.3 in the code) with its four facet planes (discs of radius 1 about the foot of the centre);
right: the limit s -> 0 seen along E: four planes containing E, normals spaced pi/4, rho -> sin(pi/8).
Plotting only (floating point); no result depends on it.  Outputs: fig5_d3_pencil.pdf (vector), fig5_d3_pencil.png.
Sized for inclusion at 0.78\\textwidth (about 5.1 in) or wider."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 12})

th = (np.arange(1, 5) - 0.5) * np.pi / 4
tau = -1 / np.tan(th)
eta = 0.25

def pts(r):
    z = r / (1j - tau)
    return np.stack([eta * tau, z.real, z.imag], 1)

def facets(P):
    out = []
    for l in range(4):
        Q = np.delete(P, l, 0); u = np.cross(Q[1] - Q[0], Q[2] - Q[0]); u /= np.linalg.norm(u)
        out.append((u, u @ Q[0]))
    return out

cols = ['#D55E00', '#0072B2', '#009E73', '#E69F00']          # Okabe-Ito (colour-blind safe)
lss = ['-', '--', '-.', ':']                                  # and distinct line styles, the same in both panels
fig = plt.figure(figsize=(7.2, 3.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.1], wspace=0.02)

# ---- left: the simplex for r = 0.3 in the unit ball -------------------------------------------------------------
ax = fig.add_subplot(gs[0], projection='3d')
P = pts(0.3)
# the unit sphere: outline only (a few faint meridians and parallels)
for v0 in np.linspace(0, np.pi, 7)[1:-1]:
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t) * np.sin(v0), np.sin(t) * np.sin(v0), np.cos(v0) + 0 * t, color='0.92', lw=0.5)
for u0 in np.linspace(0, np.pi, 6)[:-1]:
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(u0) * np.sin(t), np.sin(u0) * np.sin(t), np.cos(t), color='0.92', lw=0.5)
for l, (u, m) in enumerate(facets(P)):
    a = np.cross(u, [0, 0, 1.0]);  a = a / np.linalg.norm(a) if np.linalg.norm(a) > 1e-9 else np.array([1.0, 0, 0])
    b = np.cross(u, a); c0 = m * u; R = np.sqrt(max(0.0, 1 - m * m))
    s, t = np.meshgrid(np.linspace(0, R, 8), np.linspace(0, 2 * np.pi, 60))
    X = c0[:, None, None] + a[:, None, None] * (s * np.cos(t)) + b[:, None, None] * (s * np.sin(t))
    ax.plot_surface(X[0], X[1], X[2], color=cols[l], alpha=0.13, linewidth=0, shade=False)
    t = np.linspace(0, 2 * np.pi, 200)                                   # boundary circle of the facet disc
    ax.plot(*(c0[:, None] + R * (np.outer(a, np.cos(t)) + np.outer(b, np.sin(t)))), color=cols[l], lw=1.1, ls=lss[l], alpha=0.9)
ax.plot([-1.2, 1.2], [0, 0], [0, 0], color='k', lw=1.8)                 # the central line E
ax.text(1.12, 0, 0.1, '$E$', fontsize=18, ha='center', va='bottom')
for i in range(4):
    for j in range(i + 1, 4):
        ax.plot(*zip(P[i], P[j]), color='k', lw=1.1)
ax.scatter(P[:, 0], P[:, 1], P[:, 2], color='k', s=22, depthshade=False)
offs = [(-0.02, 0, 0.13), (-0.10, 0, -0.24), (0.06, 0, -0.24), (0.05, 0, 0.13)]
for k in range(4):
    ax.text(*(P[k] + np.array(offs[k])), '$p_%d$' % (k + 1), fontsize=18, ha='center')
ax.set_box_aspect((1, 1, 1), zoom=1.38); ax.set_axis_off(); ax.view_init(elev=22, azim=-70)
ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_zlim(-1, 1)
fig.text(0.25, 0.95, 'four points near the line $E$', fontsize=16, ha='center')

# ---- right: the limit r -> 0 in the plane E^perp ------------------------------------------------------------------
ax2 = fig.add_subplot(gs[1])
t = np.linspace(0, 2 * np.pi, 400); ax2.plot(np.cos(t), np.sin(t), color='0.5', lw=1)
lim = facets(pts(1e-6))
for l, (u, m) in enumerate(lim):
    v = u[1:] / np.linalg.norm(u[1:]); d = np.array([-v[1], v[0]])
    ax2.plot([-d[0], d[0]], [-d[1], d[1]], color=cols[l], lw=2, ls=lss[l])
ang = np.sort(np.mod([np.arctan2(*lim[l][0][1:][::-1]) + np.pi / 2 for l in range(4)], np.pi))
# the gaps between consecutive traces, over a half-turn (the other half is the same, by symmetry through the centre)
ends = list(ang) + [ang[0] + np.pi]
for i in range(4):
    a0, a1 = ends[i], ends[i + 1]; am = 0.5 * (a0 + a1)
    rr = 0.3
    s = np.linspace(a0, a1, 50); ax2.plot(rr * np.cos(s), rr * np.sin(s), color='0.2', lw=0.9)
    ax2.text(0.47 * np.cos(am), 0.47 * np.sin(am), r'$\pi/4$', fontsize=16, ha='center', va='center')
mid = ang[0] + np.pi / 8
p = np.array([np.cos(mid), np.sin(mid)])
for a_ in (ang[0], ang[1]):                                               # perpendiculars to the two nearest traces
    d = np.array([np.cos(a_), np.sin(a_)]); f = (p @ d) * d
    ax2.plot(*np.array([p, f]).T, color='k', lw=1, ls='--')
ax2.plot(*p, 'ko', ms=6, zorder=5)
f0 = (p @ np.array([np.cos(ang[0]), np.sin(ang[0])])) * np.array([np.cos(ang[0]), np.sin(ang[0])])
ax2.annotate(r'$\sin(\pi/8)$', 0.5 * (p + f0), xytext=(0.5 * (p + f0)) + np.array([0.3, -0.1]), fontsize=17,
             ha='left', va='center', arrowprops=dict(arrowstyle='-', color='0.3', lw=0.7, shrinkA=1, shrinkB=2))
ax2.plot(0, 0, 'k.', ms=7, zorder=6)                                    # the trace of E
ame = ends[2] + np.pi / 8 + np.pi                                        # a free gap on the other half-turn
ax2.annotate('$E$', (0, 0), xytext=(0.42 * np.cos(ame), 0.42 * np.sin(ame)), fontsize=17, ha='center', va='center',
             arrowprops=dict(arrowstyle='-', color='0.3', lw=0.7, shrinkA=6, shrinkB=3))
ax2.set_aspect('equal'); ax2.set_axis_off()
ax2.set_xlim(-1.06, 1.5); ax2.set_ylim(-1.06, 1.06)
fig.text(0.71, 0.95, r'the limit, seen along $E$', fontsize=16, ha='center')
fig.subplots_adjust(left=0.0, right=1.0, top=0.93, bottom=0.02)
plt.savefig('fig5_d3_pencil.png', dpi=200, bbox_inches='tight', pad_inches=0.03)
plt.savefig('fig5_d3_pencil.pdf', bbox_inches='tight', pad_inches=0.03)
print('angles of the limit traces mod pi (deg):', np.round(np.degrees(ang), 3))
print('gaps (deg):', np.round(np.degrees(np.diff(ends)), 3), ' distance of the marked point to the nearest trace:',
      round(float(np.min([abs(np.cos(a_) * p[1] - np.sin(a_) * p[0]) for a_ in ang])), 6), ' sin(pi/8) =',
      round(np.sin(np.pi / 8), 6))
