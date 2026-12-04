#!/usr/bin/env python3
"""FLOATING POINT. Effect of the Cauchy-Schwarz ('matrix') refinement of Lemma heights on the constant of
Proposition alld (main_short.tex).

Paper:   sum_F V_F <= sum_F sin^2 psi + A_dep <= 2 (K - 1/eps)          ->  Q_P <= 4 eta n / (1+eta)
Matrix:  sum_F sin^2 psi + A_dep <= K - 1/(K eps^2)  (CS with the Bang v)  ->  Q_P <= 2 n (1 - 1/(1+eta)^2)
(the steep count of Lemma pole keeps the scalar bound (K-1/eps)/(1-c0), which is the optimal one given only
sum cos psi >= 1/eps).  We maximise eta over (s0, r) with the conditions of the proof of Prop. alld:
  t* = (1-r) c0 - r - s0 - eps_max >= theta,  eps_max = (1+eta)/3,  gamma = (r - eta/(1-c0))/(1+eta),
  q = Qcoef(eta) / theta^2 <= 1,  q^2 < gamma,   with theta = t* (the best choice).
"""
import math
import numpy as np


def ok(eta, s0, r, version):
    c0 = math.sqrt(1 - s0 * s0)
    eps = (1 + eta) / 3
    th = (1 - r) * c0 - r - s0 - eps
    if th <= 0:
        return False
    gam = (r - eta / (1 - c0)) / (1 + eta)
    Q = 4 * eta / (1 + eta) if version == 'paper' else 2 * (1 - 1 / (1 + eta) ** 2)
    q = Q / th ** 2
    return q <= 1 and q * q < gam


def best_eta(version):
    best = (0, None)
    for s0 in np.linspace(0.05, 0.6, 221):
        for r in np.linspace(0.01, 0.4, 157):
            lo, hi = 0.0, 0.05
            if not ok(1e-9, s0, r, version):
                continue
            for _ in range(50):
                mid = (lo + hi) / 2
                if ok(mid, s0, r, version):
                    lo = mid
                else:
                    hi = mid
            if lo > best[0]:
                best = (lo, (s0, r))
    return best


if __name__ == '__main__':
    print('FLOATING POINT grid search')
    for v in ('paper', 'matrix'):
        eta, (s0, r) = best_eta(v)
        print('%-6s max eta = %.6g = 1/%.1f at s0=%.4f r=%.4f' % (v, eta, 1 / eta, s0, r))
    print('paper parameters s0=1/4, r=1/10 at eta=1/600:', ok(1 / 600, .25, .1, 'paper'), ok(1 / 600, .25, .1, 'matrix'))
