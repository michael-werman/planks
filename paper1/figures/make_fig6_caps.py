#!/usr/bin/env python3
"""Figure for Section 5.1 (three points): a triangle in the disc, its three side lines, and on the unit circle the caps
C_j = {e(theta): |theta - psi_j| <= R(tau_j)}, R(t) = arccos(1/2 - sin t), at distance >= 1/2 from line L_j, one on each
side of each line (indices j and j+3).  A point X of the circle in three caps of three different lines is marked.
Right panel: the passing triple (C_{k-1}, C_k, C_{k+1}) containing X, lifted to the real line in the angle coordinate:
three pairwise-overlapping intervals [psi_j - R_j, psi_j + R_j] with a common point (one-dimensional Helly).
Indices as in the proof: psi_1 < psi_2 < psi_3 < psi_1 + pi (normal angles of the three lines in [0, pi)),
psi_{j+3} = psi_j + pi, m_j = -sin tau_j, tau_{j+3} = -tau_j.
Plotting only (floating point); no result depends on it.  Output: fig6_caps.pdf (vector).
Sized for inclusion at 0.9\\textwidth."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 12})

V = np.array([[-0.16, -0.06], [0.14, -0.12], [0.03, 0.16]])           # vertices in the disc
cols = ['#0072B2', '#D55E00', '#009E73']   # Okabe-Ito (colour-blind safe)
lss = ['-', '--', '-.']                     # side lines also differ in style (greyscale)
lines = []
for a, b in [(0, 1), (1, 2), (2, 0)]:
    d = V[b] - V[a]; u = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    psi = np.arctan2(u[1], u[0]) % np.pi                                # normal angle in [0, pi)
    u = np.array([np.cos(psi), np.sin(psi)]); p = u @ V[a]
    lines.append((psi, p, (a, b)))
lines.sort()
R = lambda t: np.arccos(0.5 - np.sin(t))

# the six caps, indexed j = 1..6 in the cyclic order of their centres psi_j (j and j+3: same line, opposite sides)
caps = {}
for j in range(1, 7):
    psi, p, _ = lines[(j - 1) % 3]; side = +1 if j <= 3 else -1
    tau = np.arcsin(-side * p)                                          # p_j = -sin tau_j, p_{j+3} = -p_j
    cen = psi if side > 0 else psi + np.pi
    caps[j] = dict(line=(j - 1) % 3, cen=cen, tau=tau, R=R(tau) if tau >= -np.pi / 6 else None)

# best point of the circle
def mind(x):
    return min(abs(np.cos(psi) * x[0] + np.sin(psi) * x[1] - p) for psi, p, _ in lines)
g = np.linspace(0, 2 * np.pi, 20001)
vals = [mind((np.cos(x), np.sin(x))) for x in g]
xb = g[int(np.argmax(vals))]
X = np.array([np.cos(xb), np.sin(xb)])

def wrap(x):                                                            # to (-pi, pi]
    return (x + np.pi) % (2 * np.pi) - np.pi
containing = [j for j in range(1, 7) if caps[j]['R'] is not None and abs(wrap(xb - caps[j]['cen'])) <= caps[j]['R']]
assert len(containing) == 3 and len({caps[j]['line'] for j in containing}) == 3, containing
# the triple must be k-1, k, k+1 cyclically (mod 6); find k
k = next(k for k in range(1, 7) if sorted(containing) == sorted(((k + e - 1) % 6) + 1 for e in (-1, 0, 1)))
trip = [((k + e - 1) % 6) + 1 for e in (-1, 0, 1)]

fig = plt.figure(figsize=(8.4, 4.2))
gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.1], wspace=0.06)

# ---- left: the triangle, its side lines and the caps ----------------------------------------------------------------
ax = fig.add_subplot(gs[0])
th = np.linspace(0, 2 * np.pi, 721)
ax.plot(np.cos(th), np.sin(th), color='0.55', lw=0.8)
for l, (psi, p, (a, b)) in enumerate(lines):
    u = np.array([np.cos(psi), np.sin(psi)]); t = np.array([-u[1], u[0]])
    P0 = p * u; s = np.sqrt(max(0, 1 - p * p))
    ax.plot(*np.array([P0 - s * t, P0 + s * t]).T, color=cols[l], lw=1.3, ls=lss[l])
for j, c in caps.items():
    if c['R'] is None:
        continue
    l = c['line']; r = 1.04 + 0.05 * l
    a_ = np.linspace(c['cen'] - c['R'], c['cen'] + c['R'], 200)
    ax.plot(r * np.cos(a_), r * np.sin(a_), color=cols[l], lw=3, solid_capstyle='butt')
    ax.plot([0.0, 0.97 * np.cos(c['cen'])], [0.0, 0.97 * np.sin(c['cen'])], color=cols[l], lw=0.6, ls=':')
    ax.text(1.29 * np.cos(c['cen']), 1.29 * np.sin(c['cen']), '$C_%d$' % j, color=cols[l], fontsize=12,
            ha='center', va='center')
ax.fill(*V.T, color='0.85', zorder=0)
ax.plot(*V.T, 'ko', ms=3)
ax.plot(*X, marker='*', color='k', ms=12, zorder=5)
ax.annotate('$X$', X, xytext=(-0.17, 0.17), textcoords='offset fontsize', fontsize=13, ha='right', va='bottom')
ax.set_xlim(-1.38, 1.38); ax.set_ylim(-1.38, 1.38); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('a triangle, its side lines\nand the six caps $C_1,\\dots,C_6$', fontsize=12)

# ---- right: the triple containing X, lifted to the real line --------------------------------------------------------
ax2 = fig.add_subplot(gs[1])
c0 = caps[trip[0]]['cen']
cens = [c0 + wrap(caps[j]['cen'] - c0) % (2 * np.pi) for j in trip]   # increasing lift: psi_{k-1} < psi_k < psi_{k+1}
xl = c0 + wrap(xb - c0) % (2 * np.pi)                                  # the lifted angle of X
lo = max(cn - caps[j]['R'] for cn, j in zip(cens, trip)); hi = min(cn + caps[j]['R'] for cn, j in zip(cens, trip))
assert lo <= xl <= hi
ax2.axvspan(lo, hi, color='0.88', zorder=0, lw=0)
for h, (cn, j) in enumerate(zip(cens, trip)):
    y = 3 - h; Rj = caps[j]['R']; col = cols[caps[j]['line']]
    ax2.plot([cn - Rj, cn + Rj], [y, y], color=col, lw=4, solid_capstyle='butt')
    ax2.plot([cn, cn], [y - 0.16, y + 0.16], color=col, lw=1.5)
    ax2.text(cn - Rj - 0.06, y, '$C_%d$' % j, color=col, fontsize=13, ha='right', va='center')
ax2.plot([xl, xl], [0.0, 3.55], color='k', lw=1.1, ls='--')
ax2.text(xl, 3.6, '$X$', fontsize=13, ha='center', va='bottom')
# the gaps between consecutive centres, alpha_{k-1} and alpha_k
for i in range(2):
    ax2.annotate('', (cens[i], 0.45), (cens[i + 1], 0.45),
                 arrowprops=dict(arrowstyle='<->', color='0.3', lw=0.8, shrinkA=0, shrinkB=0))
    ax2.text(0.5 * (cens[i] + cens[i + 1]), 0.52, r'$\alpha_%d$' % (trip[i]), fontsize=12, ha='center', va='bottom')
ax2.set_xticks(cens); ax2.set_xticklabels([r'$\psi_%d$' % j for j in trip], fontsize=13)
for tl, j in zip(ax2.get_xticklabels(), trip):
    tl.set_color(cols[caps[j]['line']])
ax2.set_yticks([])
for s in ('left', 'right', 'top'):
    ax2.spines[s].set_visible(False)
ax2.spines['bottom'].set_position(('data', 0.1))
ax2.set_xlim(min(cn - caps[j]['R'] for cn, j in zip(cens, trip)) - 0.45,
             max(cn + caps[j]['R'] for cn, j in zip(cens, trip)) + 0.1)
ax2.set_ylim(0.1, 4.1)
ax2.text(1.0, 0.03, r'$\theta$', transform=ax2.transAxes, fontsize=13, ha='right', va='bottom')
ax2.set_title('lifted to the line: three pairwise-overlapping intervals\n'
              'have a common point (one-dimensional Helly)', fontsize=12)

fig.savefig('fig6_caps.pdf', bbox_inches='tight', pad_inches=0.03)
print('min distance at X: %.4f' % max(vals))
print('X at angle %.2f deg; caps containing X: %s (k = %d)' % (np.degrees(xb), trip, k))
for j in range(1, 7):
    c = caps[j]
    print('  C_%d: line %d, psi = %7.2f deg, tau = %6.2f deg, R = %s' % (j, c['line'], np.degrees(c['cen']),
          np.degrees(c['tau']), 'undefined' if c['R'] is None else '%.2f deg' % np.degrees(c['R'])))
print('common part of the lifted triple: [%.2f, %.2f] deg, X at %.2f deg' % tuple(np.degrees([lo, hi, xl])))
