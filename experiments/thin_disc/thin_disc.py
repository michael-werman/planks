"""FLOATING-POINT exploration for Paper I, Section 5.4 ("Affine images"): the thin disc B^2 x [-t,t].
For N equally spaced line directions phi_k = k*pi/N in the plane E (horizontal x vertical), the map T = diag(1, kappa)
sends them to lines R*T*w_k. We compute C(t, kappa, N) = (2N/pi) * max over the rectangle [-1,1]x[-t,t] of the distance to the
nearest line, i.e. the constant replacing r_2 = 1 in Proposition 5.6(iv), and minimise over kappa.
Not used in any proof. Command: python3 thin_disc.py (prints a table)."""
import numpy as np
def const(t, kappa, N, m=200000):
    """(2N/pi) * max over the rectangle [-1,1]x[-t,t] of the distance to the nearest line R*T*w_k.
    The distance function is 1-homogeneous, so its maximum over the rectangle is on the boundary; we sample the
    boundary (the right and top edges suffice by symmetry) with m points each."""
    phi = np.arange(N) * np.pi / N
    dirs = np.stack([np.cos(phi), kappa * np.sin(phi)], 1)
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    ys = np.linspace(-t, t, m); xs = np.linspace(-1, 1, m)
    best = 0.0
    for pts in (np.stack([np.ones(m), ys], 1), np.stack([xs, t * np.ones(m)], 1)):
        for chunk in np.array_split(pts, 50):
            d = np.abs(chunk[:, :1] * dirs[None, :, 1] - chunk[:, 1:] * dirs[None, :, 0]).min(1)
            best = max(best, d.max())
    return best * 2 * N / np.pi
if __name__ == '__main__':
    N = 200
    print(' t      best kappa   C(t)    sqrt(t)   C at kappa=sqrt(t)   C at kappa=1')
    for t in (0.01, 0.04, 0.16):
        ks = np.geomspace(0.5*np.sqrt(t), 2*np.sqrt(t), 41)
        vals = [const(t, k, N) for k in ks]
        i = int(np.argmin(vals))
        print(f'{t:5.2f}   {ks[i]:9.4f}   {vals[i]:6.4f}   {np.sqrt(t):6.3f}   {const(t, np.sqrt(t), N):10.4f}   {const(t, 1.0, N):8.4f}')
