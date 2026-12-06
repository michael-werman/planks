"""FLOATING POINT (exploration). Single-atom limit at |c| = t with the boundary-layer test region of F5':
   ratio(t) = (1/2) * int_0^pi max(r(psi), r(psi+pi)) dpsi,  r(psi) = distance from c to the unit circle along direction psi;
   closed form E(t) + t (E = complete elliptic integral of the second kind, modulus t). Also: a direct check of
   area(S)/(2 W) for a finite layer thickness W."""
import numpy as np
from scipy.special import ellipe
def r(t, psi):            # c = (t, 0)
    return -t * np.cos(psi) + np.sqrt(1 - (t * np.sin(psi)) ** 2)
ps = np.linspace(0, np.pi, 200001)
for t in (0, 0.25, 0.5, 0.75, 0.9, 1.0):
    m = np.maximum(r(t, ps), r(t, ps + np.pi))
    num = 0.5 * np.trapezoid(m, ps)
    print('t = %.2f  layer ratio = %.5f   E(t) + t = %.5f' % (t, num, ellipe(t * t) + t))
# finite W, t = 0.6: area of S = {c + s e(psi): r - a <= s <= r}, a = W on the longer side; chords through c have length W
t, W = 0.6, 0.02
psi = np.linspace(0, 2 * np.pi, 400001)[:-1]; R = r(t, psi); Ro = r(t, psi + np.pi)
a = np.where(R >= Ro, np.minimum(W, R), 0.0)
area = np.trapezoid(R * a - a * a / 2, psi, dx=None) if False else np.sum(R * a - a * a / 2) * (2 * np.pi / len(psi))
print('t = 0.6, W = %.2f: area/(2W) = %.5f  (limit %.5f)' % (W, area / (2 * W), ellipe(t * t) + t))
