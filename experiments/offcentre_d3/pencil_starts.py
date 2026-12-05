#!/usr/bin/env python3
"""FLOATING POINT. Actual configurations of the line-cluster pencil (paper's Lemma B-moment lifts in the model of
near_central.py: p_k = (r Re e_k, r Im e_k, t_k), t_k = -cot theta_k (scaled into the ball), e_k = 1/(i - t_k),
theta_k = pi (b_k + 1/2)/N) for a basis b of Z_N, at several r; prints rho and writes them as refine.py starts.
n = 5 uses the free-optimised line cluster of near_central_n5.json instead (its limit value 0.170442).
Usage: python3 -I pencil_starts.py n
"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from rhoball import rho
n = int(sys.argv[1])
if n == 6:
    S, N = (0, 1, 2, 4, 7, 13), 20
    th = np.array([math.pi * (b + 0.5) / N for b in S]); t = -1 / np.tan(th); e = 1 / (1j - t)
else:
    R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'near_central_n%d.json' % n)))['line']
    t = np.array(R['t']); e = np.array(R['e_re']) + 1j * np.array(R['e_im'])
t = t / np.max(np.abs(t)); e = e / np.max(np.abs(e))
runs = []
for r in (0.003, 0.03, 0.1, 0.3):
    P = np.array([[r * ek.real, r * ek.imag, tk] for tk, ek in zip(t, e)])
    P /= np.maximum(1.0, np.linalg.norm(P, axis=1))[:, None]
    v = rho(P); runs.append(dict(r=r, value=v, P=P.tolist()))
    print('n=%d r=%.3f rho=%.6f (barrier %.6f)' % (n, r, v, math.sin(math.pi / (2 * math.comb(n, 3)))))
json.dump(dict(runs=runs), open('pencil_starts_n%d.json' % n, 'w'), indent=1)
