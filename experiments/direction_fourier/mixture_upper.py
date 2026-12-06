"""FLOATING POINT exploration (not a certificate).

Upper bound for the F8 quantity B(nu) on the rotation-invariant family
    nu = (1 - f) delta_0 + f sigma_eps,   sigma_eps = uniform measure on the circle |x| = eps.
Bang term: G_nu(v) = (1-f)^2 + (1 - (1-f)^2)(2/pi) for every v, so it equals 1/G.
Test term: for every closed S, D_S(nu) >= (1/pi) integral_S Kfun(|y|) dA, with
    Kfun(r) = (1 - f^2)/r + f^2 (2/pi) integral_{w in [0,pi/2], eps cos w < r} dw / sqrt(r^2 - eps^2 cos^2 w),
so sup_S area(S)/(2 D_S) <= (pi/2) / min_r Kfun(r)   (see NOTES.md, F10).
Usage: python3 -I -B mixture_upper.py
"""
import numpy as np
from scipy.integrate import quad


def kfun(r, f, eps):
    lo = 0.0 if r >= eps else np.arccos(r / eps)
    g = quad(lambda w: 1 / np.sqrt(r * r - (eps * np.cos(w)) ** 2), lo, np.pi / 2, limit=400)[0] * 2 / np.pi
    return (1 - f * f) / r + f * f * g


def bounds(f, eps, nr=1500):
    rs = np.linspace(1e-3, 1, nr)
    km = min(kfun(r, f, eps) for r in rs)
    G = (1 - f) ** 2 + (1 - (1 - f) ** 2) * 2 / np.pi
    return 1 / G, (np.pi / 2) / km


if __name__ == '__main__':
    np.seterr(divide='ignore')  # integrable endpoint singularity at r = eps = 1
    print('eps   best f   Bang term   test bound   B upper')
    for eps in [0.1, 0.3, 0.5, 0.7, 0.9, 0.99, 1.0]:
        rows = [(max(bounds(f, eps)), f) + bounds(f, eps) for f in np.linspace(0.30, 0.95, 27)]
        b, f, bang, test = min(rows)
        print(f'{eps:4.2f}  {f:6.3f}  {bang:9.4f}  {test:10.4f}  {b:8.4f}')
    print('pi/2 =', np.pi / 2)
