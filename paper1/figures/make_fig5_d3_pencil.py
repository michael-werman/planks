#!/usr/bin/env python3
"""Figure 5 of the short version: the construction of Lemma lem:B-moment / Corollary cor:simplex for d = 3.
E = first coordinate axis; points y_k(r) = (eta*tau_k, r/(i - tau_k)), theta_k = (k - 1/2) pi/4, tau_k = -cot theta_k.
Left: the simplex for a moderate r with its four facet planes (discs of radius 1 about the foot of the centre);
right: the limit r -> 0 seen along E: four planes containing E, normals spaced pi/4, rho -> sin(pi/8).
Plotting only (floating point); no result depends on it."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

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

fig = plt.figure(figsize=(10, 4.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1])
ax = fig.add_subplot(gs[0], projection='3d')
P = pts(0.3)
uu, vv = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
ax.plot_wireframe(np.cos(uu) * np.sin(vv), np.sin(uu) * np.sin(vv), np.cos(vv), color='0.85', lw=0.4)
ax.plot([-1, 1], [0, 0], [0, 0], color='k', lw=1.5); ax.text(0.8, 0, -0.08, '$E$', fontsize=12)
cols = ['tab:red', 'tab:blue', 'tab:green', 'tab:orange']
for l, (u, m) in enumerate(facets(P)):
    a = np.cross(u, [0, 0, 1.0]);  a = a / np.linalg.norm(a) if np.linalg.norm(a) > 1e-9 else np.array([1.0, 0, 0])
    b = np.cross(u, a); c0 = m * u; R = np.sqrt(max(0.0, 1 - m * m))
    s, t = np.meshgrid(np.linspace(0, R, 8), np.linspace(0, 2 * np.pi, 40))
    X = c0[:, None, None] + a[:, None, None] * (s * np.cos(t)) + b[:, None, None] * (s * np.sin(t))
    ax.plot_surface(X[0], X[1], X[2], color=cols[l], alpha=0.18, linewidth=0)
for i in range(4):
    for j in range(i + 1, 4):
        ax.plot(*zip(P[i], P[j]), color='k', lw=1)
ax.scatter(P[:, 0], P[:, 1], P[:, 2], color='k', s=30, depthshade=False)
for k in range(4): ax.text(*(P[k] + np.array([0, 0.04, 0.07])), '$p_%d$' % (k + 1), fontsize=10)
ax.set_box_aspect((1, 1, 1)); ax.set_axis_off(); ax.view_init(elev=22, azim=-70)
ax.set_xlim(-0.75, 0.75); ax.set_ylim(-0.75, 0.75); ax.set_zlim(-0.75, 0.75)
ax.set_title('$d=3$: four points near a central line $E$', fontsize=10)

ax2 = fig.add_subplot(gs[1])
t = np.linspace(0, 2 * np.pi, 400); ax2.plot(np.cos(t), np.sin(t), color='0.5', lw=1)
for l, (u, m) in enumerate(facets(pts(1e-6))):
    v = u[1:] / np.linalg.norm(u[1:]); d = np.array([-v[1], v[0]])
    ax2.plot([-d[0], d[0]], [-d[1], d[1]], color=cols[l], lw=2)
ang = np.sort(np.mod([np.arctan2(*facets(pts(1e-6))[l][0][1:][::-1]) + np.pi / 2 for l in range(4)], np.pi))
mid = ang[0] + np.pi / 8
p = np.array([np.cos(mid), np.sin(mid)]); ax2.plot(*p, 'ko', ms=4)
ax2.annotate(r'distance $\sin(\pi/8)$', p, xytext=(p[0] + 0.05, p[1] + 0.12), fontsize=9)
ax2.set_aspect('equal'); ax2.set_axis_off()
ax2.set_title(r'limit $r\to0$, seen along $E$: gaps $\pi/4$', fontsize=10)
plt.tight_layout(); plt.savefig('fig5_d3_pencil.png', dpi=200); plt.savefig('fig5_d3_pencil.pdf')
print('angles of the limit traces mod pi (deg):', np.round(np.degrees(ang), 3))
