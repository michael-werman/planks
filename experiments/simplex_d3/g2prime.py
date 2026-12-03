#!/usr/bin/env python3
"""FLOATING POINT. Generalised Step 2 (G2'): for a labeling (global_window.LABELINGS) and window k (caps k..k+3), every
point x of K_k cap K_{k+3} lies in K_{k+1}, K_{k+2} if, for mid in {k+1, k+2}, some a, b >= 0 have
  a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid     (uses <x,c_k> >= t_k > 0, <x,c_{k+3}> >= t_{k+3} > 0).
If one labeling satisfies (G2') in all 8 windows, Step 1 (inequality (W) of local_lemma.md, valid for any labeling, M <=
s tan(pi/8)) finishes the proof for that configuration. slack(config) = max over labelings of min over windows and mids of
max_{a,b>=0} [a t_k + b t_{k+3} - |n| - t_mid]. Reports, for configurations with slack < 0, how small F - s gets.
Usage: python3 g2prime.py random N eps Mmax seed | python3 g2prime.py adversarial Mmax seed maxiter"""
import sys, math, numpy as np
from scipy.optimize import minimize, differential_evolution
import relaxed as R, global_window as GW
s = R.S8

def best_ab(cm, ck, ck3, tk, tk3, tm):
    f = lambda ab: -(abs(ab[0]) * tk + abs(ab[1]) * tk3 - np.linalg.norm(cm - abs(ab[0]) * ck - abs(ab[1]) * ck3) - tm)
    best = math.inf
    for start in ((math.sqrt(2), 1.0), (1.0, math.sqrt(2)), (1.0, 1.0)):
        r = minimize(f, start, method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-11, 'maxfev': 400})
        best = min(best, r.fun)
    return -best

def slack(U, m):
    out = -math.inf
    for perm, sg in GW.LABELINGS:
        c, t, l, Phi = GW.setup(U, m, perm, sg)
        if np.min(t) <= 0: continue
        w = math.inf
        for k in range(8):
            for mid in (k + 1, k + 2):
                w = min(w, best_ab(c[mid % 8], c[k], c[(k + 3) % 8], t[k], t[(k + 3) % 8], t[mid % 8]))
                if w < out: break
            if w < out: break
        out = max(out, w)
    return out

if __name__ == '__main__':
    if sys.argv[1] == 'random':
        N, eps, Mmax, seed = int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
        rng = np.random.default_rng(seed); ang = np.arange(4) * math.pi / 4
        U0 = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1); ok = 0; worstF = math.inf
        for _ in range(N):
            U = U0 + eps * rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; m = rng.uniform(-Mmax, Mmax, 4)
            if slack(U, m) >= 0: ok += 1
            else: worstF = min(worstF, R.value(U, m) - s)
        print(f'perturbation {eps}, Mmax {Mmax}: (G2\') holds in {ok}/{N}; min F-s where it fails: {worstF:.4f}', flush=True)
    else:
        Mmax, seed, maxiter = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        def obj(z):     # minimise F - s over configurations where (G2') fails (penalty if it holds)
            U = z[:12].reshape(4, 3); U = U / np.maximum(np.linalg.norm(U, axis=1), 1e-9)[:, None]; m = Mmax * np.tanh(z[12:])
            sl = slack(U, m)
            return R.value(U, m) - s + (10 * (sl + 1e-3) if sl > -1e-3 else 0.0)
        res = differential_evolution(obj, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=10, polish=False, tol=1e-12)
        z = res.x; U = z[:12].reshape(4, 3); U /= np.linalg.norm(U, axis=1)[:, None]; m = Mmax * np.tanh(z[12:])
        G = U @ U.T; ang = [round(math.degrees(math.acos(np.clip(abs(G[i, j]), 0, 1))), 2) for i, j in R.PAIRS]
        print(f"adversarial Mmax={Mmax} seed={seed}: min F-s with (G2') failing = {R.value(U, m) - s:.5f} (slack {slack(U, m):.4f}) "
              f"m={np.round(m, 3).tolist()} line angles={ang}", flush=True)
