#!/usr/bin/env python3
"""FLOATING POINT replay of the certificate's bisection tree (certificates/lambda3_four, read-only import of its
proposals.py and of the split rule of cert_lambda3_four.py) on a random sample of the initial work items, recording
every leaf (type, depth, centre, half-widths). No exact checks: the certificate log reports 0 rejected proposals, so
the floating-point tree is the certified tree (up to that caveat). Monitoring/statistics only.
Usage: python3 leafmap.py NSAMPLE SEED OUT.npz   (out of 4096 initial items)"""
import sys, os, time
import numpy as np
from multiprocessing import Pool
CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'certificates', 'lambda3_four')
sys.path.insert(0, CERT)
import proposals as P

DEN = 1 << 50
ROOT_LO = np.array([0, -DEN, -DEN, -DEN, 0, -DEN, 0, -DEN, -DEN], dtype=np.int64)
ROOT_HI = np.array([DEN] * 9, dtype=np.int64)

def split(lo, hi):   # same rule as cert_lambda3_four.split
    wd = (hi - lo).astype(float) / DEN * P.weights(lo.astype(float) / DEN, hi.astype(float) / DEN)
    dim = wd.argmax(axis=1); ar = np.arange(len(lo))
    mid = (lo[ar, dim] + hi[ar, dim]) // 2
    lo2 = lo.copy(); hi1 = hi.copy(); hi1[ar, dim] = mid; lo2[ar, dim] = mid
    return np.concatenate([lo, lo2]), np.concatenate([hi1, hi])

def worker(item):
    lo, hi = item
    st_lo, st_hi = lo[None], hi[None]
    leaves = []; B = 2000; nodes = 0
    while len(st_lo):
        l = st_lo[-B:]; h = st_hi[-B:]; st_lo = st_lo[:-B]; st_hi = st_hi[:-B]; nodes += len(l)
        fl = l.astype(float) / DEN; fh = h.astype(float) / DEN
        code = P.propose(fl, fh)[0]
        done = code > 0
        if done.any():
            leaves.append(np.c_[code[done], (fl[done] + fh[done]) / 2, (fh[done] - fl[done]) / 2])
        if (~done).any():
            a, b = split(l[~done], h[~done]); st_lo = np.concatenate([st_lo, a]); st_hi = np.concatenate([st_hi, b])
        if nodes > 3_000_000: raise RuntimeError('too big')
    return np.concatenate(leaves) if leaves else np.zeros((0, 19))

if __name__ == '__main__':
    n, seed, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    lo, hi = ROOT_LO[None], ROOT_HI[None]
    while len(lo) < 4096: lo, hi = split(lo, hi)
    pick = np.random.default_rng(seed).choice(4096, n, replace=False)
    t0 = time.time(); res = []
    with Pool(4) as pool:
        for r in pool.imap_unordered(worker, [(lo[k], hi[k]) for k in pick]):
            res.append(r)
    L = np.concatenate(res)
    np.savez_compressed(out, leaves=L, pick=pick)
    cnt = {c: int(np.sum(L[:, 0] == k)) for k, c in enumerate(['', 'DOM', 'ORD', 'INF', 'WIN', 'WIT']) if k}
    print(f'{n} items, {len(L)} leaves {cnt}, scaled x{4096/n:.1f}: {len(L)*4096/n:.3g}; time {time.time()-t0:.0f} s')
