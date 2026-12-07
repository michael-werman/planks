#!/usr/bin/env python3
"""FLOATING POINT. Witness rules (each value is a lower bound for rho, sphere version, except 'bang' which is Bang's
lemma bound 1/beta). All take (P, U, m)."""
import math, itertools, numpy as np
from tools import *

SIG16 = np.array(list(itertools.product([1.0, -1.0], repeat=4)))

def dmin(U, m, X):
    X = np.atleast_2d(X); return np.min(np.abs(X @ U.T - m), axis=1)

def r_bang(P, U, m): return 1 / bang_beta(U)

def r_poles(P, U, m):
    b, v = bang_beta(U, True); return float(max(dmin(U, m, np.array([v, -v]))))

def r_bpts(P, U, m):
    """points x = sum xi_i u_i / |sum xi_i u_i| for all 16 sign vectors (on the sphere)"""
    W = SIG16 @ U; nr = np.linalg.norm(W, axis=1); ok = nr > 1e-12
    return float(np.max(dmin(U, m, W[ok] / nr[ok, None])))

def r_bangpt(P, U, m):
    """Bang's point x = s sum xi_i u_i for a flip-stable xi (local max of f(xi) = s^2|sum xi u|^2 - 2 s sum xi m) with
    |x| <= 1; value s if such xi exists (then all distances >= s by Bang's flip argument), else -1."""
    W = SIG16 @ U
    f = S * S * np.einsum('ij,ij->i', W, W) - 2 * S * SIG16 @ m
    best = -1.0
    for a, xi in enumerate(SIG16):
        x = S * W[a]
        if x @ x > 1 + 1e-12: continue
        if np.all(xi * (U @ x - m) >= S - 1e-12): best = max(best, float(min(np.abs(U @ x - m))))
    return best

def r_cedge(P, U, m):
    return max(circle_value(U, m, P[j] - P[i]) for i in range(4) for j in range(i + 1, 4))

def r_anti(P, U, m):
    X = np.array([-p / np.linalg.norm(p) for p in P if np.linalg.norm(p) > 1e-9]); return float(max(dmin(U, m, X)))

RULES = dict(bang=r_bang, poles=r_poles, bpts=r_bpts, bangpt=r_bangpt, cedge=r_cedge, anti=r_anti)
