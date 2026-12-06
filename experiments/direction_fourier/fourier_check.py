"""FLOATING POINT (exploration only). For point sets P in the unit disc: the direction measure mu of the K spanned
lines (normal angles theta mod pi), its Fourier coefficients muhat_k = mean exp(2ik theta), and
max_v g(v), g(v) = mean |<u_F, v>|  (Bang: K rho >= 1 / max g)."""
import numpy as np, itertools, sys
def stats(P):
    i, j = np.triu_indices(len(P), 1)
    w = P[j] - P[i]
    th = np.arctan2(w[:, 1], w[:, 0]) + np.pi / 2          # normal angle
    mh = [abs(np.mean(np.exp(2j * k * th))) for k in (1, 2, 3, 4)]
    al = np.linspace(0, np.pi, 4001)
    g = np.abs(np.cos(th[None, :] - al[:, None])).mean(axis=1)
    return mh, g.max()
rng = np.random.default_rng(1)
def grid(m):
    x = np.linspace(-1, 1, m) / np.sqrt(2); X, Y = np.meshgrid(x, x); return np.c_[X.ravel(), Y.ravel()]
def disc(n):
    r = np.sqrt(rng.random(n)); t = 2 * np.pi * rng.random(n); return np.c_[r * np.cos(t), r * np.sin(t)]
def thin(n, eps):
    return np.c_[rng.uniform(-1, 1, n), eps * rng.uniform(-1, 1, n)]
def polygon(n):
    t = 2 * np.pi * np.arange(n) / n; return np.c_[np.cos(t), np.sin(t)]
print('set                      |mu_1|  |mu_2|  |mu_3|  |mu_4|   max g   (2/pi = %.4f)' % (2 / np.pi))
for name, P in [('square grid 12x12', grid(12)), ('random disc n=144', disc(144)), ('regular 144-gon', polygon(144)),
                ('thin strip eps=0.05', thin(144, 0.05)), ('thin strip eps=0.3', thin(144, 0.3))]:
    mh, gm = stats(P)
    print('%-24s ' % name + ' '.join('%6.3f' % v for v in mh) + '   %.4f' % gm)
