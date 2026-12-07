#!/usr/bin/env python3
"""FLOATING POINT exploration of a great-circle Step 2 ("V2"): which (M, alpha) would a uniform perturbation argument
give?  Setting (proof idea in NOTES.md): window k with extreme caps C = C(c, t), C' = C(c', t') that meet,
D = angle(c, c'), R = arccos t, R' = arccos t'.  The arc J = {x(tau) : D - R' <= tau <= R} of the great circle from c
to c', x(tau) = [sin(D - tau) c + sin(tau) c'] / sin D, lies in C and C'.  For a middle cap j = k + i,
<x(tau), c_j> = [sin(D - tau) cos(theta) + sin(tau) cos(theta')] / sin D with theta = angle(c, c_j),
theta' = angle(c', c_j); this is a sinusoid in tau, so on J (length < pi, positive at the ends) its minimum is at an end.
Under |c_k - q_k| <= alpha (angles within a = 2 arcsin(alpha/2)) and |m_k| <= M:
  D in [D0 - 2a, D0 + 2a], theta <= i pi/K + 2a, theta' <= (K-1-i) pi/K + 2a, t, t', t_j in [s - M, s + M],
and the worst case takes theta, theta' maximal and t_j = s + M.  This script minimises the end values over
D, R, R' (grid + polish) subject to D <= R + R' (the caps meet) and reports the slack.
Usage: python3 -I -B v2_bound.py
"""
import math
import numpy as np

K = 5; s = math.sin(math.pi / (2 * K)); D0 = (K - 1) * math.pi / K; R0 = math.acos(s)


def worst_slack(M, alpha, n=81):
    a = 2 * math.asin(alpha / 2)
    Rlo, Rhi = math.acos(min(1, s + M)), math.acos(max(-1, s - M))
    Ds = np.linspace(D0 - 2 * a, min(math.pi - 1e-9, D0 + 2 * a), n)
    Rs = np.linspace(Rlo, Rhi, n)
    D, R, R2 = np.meshgrid(Ds, Rs, Rs, indexing='ij')
    ok = (D <= R + R2) & (D - R2 >= 0) & (D >= R)
    worst = math.inf
    for i in range(1, K - 1):
        th = min(math.pi, i * math.pi / K + 2 * a); th2 = min(math.pi, (K - 1 - i) * math.pi / K + 2 * a)
        for tau in (R, D - R2):
            v = (np.sin(D - tau) * math.cos(th) + np.sin(tau) * math.cos(th2)) / np.sin(D) - (s + M)
            v = np.where(ok, v, np.inf)
            worst = min(worst, float(v.min()))
    return worst


def worst_slack_gram(M, alpha, n=41):
    """As worst_slack, but with the consistency of theta, theta', D enforced: c_j projects to rho e(psi) in the plane
    of c, c' (rho <= 1), so cos theta = rho cos psi, cos theta' = rho cos(D - psi); <x(tau), c_j> = rho cos(tau - psi).
    Grid over D, rho, psi and the end tau; constraints as in the docstring."""
    a = 2 * math.asin(alpha / 2)
    Rlo, Rhi = math.acos(min(1, s + M)), math.acos(max(-1, s - M))
    Ds = np.linspace(D0 - 2 * a, min(math.pi - 1e-9, D0 + 2 * a), n)
    rhos = np.linspace(0.0, 1.0, n)
    worst = math.inf
    for i in range(1, K - 1):
        th0, th20 = i * math.pi / K, (K - 1 - i) * math.pi / K
        psis = np.linspace(th0 - 2 * a - 0.3, th0 + 2 * a + 0.3, 2 * n)
        Rs = np.linspace(Rlo, Rhi, n)
        D, rho, psi, R = np.meshgrid(Ds, rhos, psis, Rs, indexing='ij')
        th = np.arccos(np.clip(rho * np.cos(psi), -1, 1)); th2 = np.arccos(np.clip(rho * np.cos(D - psi), -1, 1))
        ok = (np.abs(th - th0) <= 2 * a + 1e-12) & (np.abs(th2 - th20) <= 2 * a + 1e-12)
        # end tau = R (needs some R' in [Rlo,Rhi] with D - R' <= R, i.e. D - R <= Rhi), and end tau = D - R'
        for tau, cond in ((R, (D - R <= Rhi) & (D >= R)), (D - R, (D - R >= 0) & (R <= Rhi))):
            v = np.where(ok & cond, rho * np.cos(tau - psi) - (s + M), np.inf)
            worst = min(worst, float(v.min()))
    return worst


def thresholds(fn, n):
    for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
        lo, hi = 0.0, 0.6
        for _ in range(22):
            mid = 0.5 * (lo + hi)
            if fn((1 - lam) * mid, lam * mid, n) >= 0:
                lo = mid
            else:
                hi = mid
        print('  lam=%.2f  threshold r ~ %.4f  (alpha=%.4f, M=%.4f)' % (lam, lo, lam * lo, (1 - lam) * lo), flush=True)


if __name__ == '__main__':
    print('# FLOATING POINT. python3 -I -B v2_bound.py  (K=5, s=%.6f)' % s)
    print('# worst-case V2 end slack on the grid; threshold r(lam) = sup{r : slack >= 0 at alpha = lam r, M = (1-lam) r}')
    for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
        lo, hi = 0.0, 0.6
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            if worst_slack((1 - lam) * mid, lam * mid, 41) >= 0:
                lo = mid
            else:
                hi = mid
        print('lam=%.2f  threshold r ~ %.4f  (alpha=%.4f, M=%.4f); slack at 0.9 r: %.4f' %
              (lam, lo, lam * lo, (1 - lam) * lo, worst_slack((1 - lam) * 0.9 * lo, lam * 0.9 * lo, 81)))
    print('# with the Gram consistency (c_j projects into the plane of c and c_prime, with |P c_j| <= 1):')
    thresholds(worst_slack_gram, 25)
