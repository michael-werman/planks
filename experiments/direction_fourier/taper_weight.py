"""FLOATING POINT exploration (not a certificate): tapered far-end weight for a line measure with a dominant atom.

nu on the line l = {y = h}; dominant atom c0 = (x0, h) of mass f, t = |c0|; other atoms anywhere on l with
g = sum_{j>=1} f_j^2 (<= (1-f)^2 when f >= 1/2).  Circle weight
    w(theta) = alpha(theta) sin phi_0(theta) min(1, dist(theta, l)/delta),
alpha = (1 + beta s)/2 on the end of the chord from c0 through theta, s = clamp((r - r')/(2 eta), -1, 1)
(far end gets more).  Cost of c0's chords <= alpha + alpha' = 1.  Cost of any chord through a point c of l:
(w + w')/sin phi_c <= 2 sin(angle to l) max tau / delta <= 2 max tau / delta, since dist(theta,l) = |theta - c| sin(angle)
and sin phi_c = (r_c + r_c')/2.  Candidate bound:  liminf K rho >= (int w / 2) / (f^2 + g * 2 max tau / delta).
Usage: python3 -I -B taper_weight.py
"""
import numpy as np

TH = (np.arange(20000) + 0.5) * 2 * np.pi / 20000
P = np.stack([np.cos(TH), np.sin(TH)], 1)

def pieces(x0, h, beta, eta=1e-3):
    c = np.array([x0, h]); v = P - c; r = np.linalg.norm(v, axis=1); e = v / r[:, None]
    b = (c * e).sum(1); rp = b + np.sqrt(b * b - (c @ c - 1))      # distance from c to the other end
    sphi = (r + rp) / 2
    s = np.clip((r - rp) / (2 * eta), -1, 1)
    tau = (1 + beta * s) / 2 * sphi
    return tau, np.abs(P[:, 1] - h)

def bound(x0, h, f, g, betas=np.linspace(0, 1, 11), deltas=np.linspace(0.02, 1, 50)):
    best = 0
    for beta in betas:
        tau, d = pieces(x0, h, beta); mt = tau.max()
        for de in deltas:
            I = (tau * np.minimum(1, d / de)).sum() * 2 * np.pi / len(TH)
            best = max(best, (I / 2) / (f * f + g * 2 * mt / de))
    return best

if __name__ == '__main__':
    worst = (9, None)
    for h in [0.0, 0.3, 0.6, 0.9, 0.98]:
        for t in [h, (h + 1) / 2, h + 0.99 * (1 - h)]:
            x0 = np.sqrt(max(t * t - h * h, 0))
            for f in [0.5, 0.55, 0.6, 0.7, 0.8, 0.9, 0.97]:
                v = bound(x0, h, f, (1 - f) ** 2)
                if v < worst[0]: worst = (v, (h, round(t, 3), f))
        print('h =', h, 'worst so far', round(worst[0], 4), worst[1])
    print('pi/2 =', round(np.pi / 2, 4))


# ---- Closed-form version (angle taper): independent of the position h of l ----
from scipy.special import ellipe

def Lam(k):
    """int_0^pi (1 - |sin psi|/k)_+ dpsi, 0 < k <= 1."""
    return 2 * (np.arcsin(k) - (1 - np.sqrt(1 - k * k)) / k)

def closed_bound(t, f, g, betas=np.linspace(0, 1, 101), ks=np.linspace(0.005, 1, 200)):
    E = ellipe(t * t); best = 0
    for b in betas:
        A = max((1 + b) / 2, (1 - b) / (2 * (1 - t)) if t < 1 else (np.inf if b < 1 else 0))
        num = E + b * t - (1 + b * t) * Lam(ks) / 2
        best = max(best, np.max(num / (f * f + 2 * A * g / ks)))
    return best

def closed_check():
    worst = (9, None)
    for t in np.linspace(0, 1, 101):
        for f in np.linspace(0.5, 0.999, 100):
            v = closed_bound(t, f, (1 - f) ** 2)
            if v - np.pi / 2 < worst[0]: worst = (v - np.pi / 2, (round(t, 3), round(f, 4), round(v, 4)))
    return worst


# ---- Min-taper: w = min(tau, lam * dist(., l)); M_0 <= 1, M_j <= 2 lam for every point of l ----
def min_bound(x0, h, f, g, betas=np.linspace(0, 1, 21), lams=np.geomspace(0.05, 200, 120)):
    best = 0
    for beta in betas:
        tau, d = pieces(x0, h, beta)
        for lam in lams:
            I = np.minimum(tau, lam * d).sum() * 2 * np.pi / len(TH)
            best = max(best, (I / 2) / (f * f + 2 * lam * g))
    return best

def min_check(fs=(0.5, 0.55, 0.6, 0.7, 0.8, 0.9, 0.97, 0.999), gfun=lambda f: (1 - f) ** 2):
    worst = (9, None)
    for h in [0.0, 0.3, 0.6, 0.9, 0.98]:
        for t in np.linspace(h, 0.999, 5):
            x0 = np.sqrt(max(t * t - h * h, 0))
            for f in fs:
                v = min_bound(x0, h, f, gfun(f))
                if v - np.pi / 2 < worst[0]: worst = (v - np.pi / 2, (h, round(t, 3), f, round(v, 4)))
    return worst
