#!/usr/bin/env python3
"""FLOATING POINT. Product witness on random near-extremal needles p_k = t_k w + r e_k (rho -> s as r -> 0).
Reports min over samples of (prod witness - s)/(rho - s) per r.  Usage: python3 pw_needle.py N"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tools import *
import prodrule as PR
PR.GRID = PR.fib(4000)
rng = np.random.default_rng(3); N = int(sys.argv[1])
for r in (0.3, 0.1, 0.03, 0.01, 0.003):
    worst = (9, None); neg = 0; ratios = []
    for _ in range(N):
        t = rng.uniform(-1, 1, 4); E = rng.normal(size=(4, 2))
        P = to_ball(np.c_[r * E, t]); U, m = facets(P)
        if U is None: continue
        pw = PR.prod_value(U, m); rho = rho_planes(U, m, sphere_only=True)
        ratios.append((pw - S) / (rho - S)); neg += pw < S
        if pw - S < worst[0]: worst = (pw - S, rho - S)
    q = np.quantile(ratios, [0, .1, .5])
    print(f'r={r}: {len(ratios)} samples, prod witness < s in {neg}; min(pw - s) {worst[0]:+.2e} (rho - s there {worst[1]:+.2e}); '
          f'(pw - s)/(rho - s) quantiles 0,10,50%: {np.round(q, 3)}', flush=True)
