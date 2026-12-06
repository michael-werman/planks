#!/usr/bin/env python3
"""Certificate: every tetrahedron with vertices in the closed unit ball B of R^3 has rho >= sin(pi/8).

EXACT ARITHMETIC for every inequality used (exact.py: Python ints and fractions.Fraction). Floating point
(proposals.py, numpy) is used only to PROPOSE how to split a cell and which certificate to try on it; every leaf is
accepted only after its certificate has been re-checked exactly in exact.py. Splitting is exact integer bisection.

Domain (the normalised 9-parameter space of NOTES.md, Section 2), cell coordinates integer / 2^50:
  m1 in [0,1], m2, m3, m4 in [-1,1], a2 in [0,1], a3 in [-1,1], b3 in [0,1], a4, b4 in [-1,1].
Every cell of a bisection tree of this box ends as one of the leaves
  DOM (no normalised configuration), ORD (labelling conditions fail throughout), INF (some triple of planes has no
  common point in B throughout), WIN (Step 1 of prop:window for max|m| <= 3/5 + condition (G2')), WIT (witness point),
each verified exactly on the whole closed cell. The run FAILS (exit status 1) if a cell is still undecided when all
its sides are below 2^-MINLOG2 (or on any other inconsistency).

Usage: python3 cert_lambda3_four.py [NWORKERS] [NITEMS] [MINLOG2] [CAP]
  defaults 4 workers, 4096 work items (first bisections), MINLOG2 = 30, CAP = 500000 cells per task (a task that
  reaches CAP returns its unprocessed cells, which are re-queued as new tasks; this only bounds memory).
"""
import sys, os, time, hashlib, tempfile
from collections import deque
from fractions import Fraction as Fr
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact as E
import proposals as P
import check_step1 as S1

DEN = E.DEN
ROOT_LO = [0, -DEN, -DEN, -DEN, 0, -DEN, 0, -DEN, -DEN]
ROOT_HI = [DEN] * 9
CODES = ['SPLIT', 'DOM', 'ORD', 'INF', 'WIN', 'WIT']


def dy(x, k=40):
    """a dyadic rational near the float x (the choice is irrelevant for soundness)."""
    return Fr(int(round(float(x) * (1 << k))), 1 << k)


def split(lo, hi):
    """bisect each cell (int64 arrays (N,9)) along its widest weighted side; exact integer midpoints."""
    wd = (hi - lo).astype(float) / DEN * P.weights(lo.astype(float) / DEN, hi.astype(float) / DEN)
    dim = wd.argmax(axis=1)
    ar = np.arange(len(lo))
    s = lo[ar, dim] + hi[ar, dim]
    if np.any(s % 2):
        raise RuntimeError('FAIL: odd width, inexact midpoint')
    mid = s // 2
    lo2 = lo.copy(); hi1 = hi.copy()
    hi1[ar, dim] = mid; lo2[ar, dim] = mid
    return np.concatenate([lo, lo2]), np.concatenate([hi1, hi])


def exact_check(code, ilo, ihi, k, prop):
    inf_t, inf_lam, win_L, win_a, win_b, wit_x = prop
    C = E.Cell(ilo, ihi)
    if code == 1:
        return E.check_dom(C)
    if code == 2:
        return E.check_ord(C)
    if code == 3:
        lam = [Fr(float(v)) for v in inf_lam[k]]
        return E.check_inf(C, int(inf_t[k]), lam)
    if code == 4:
        perm, sg = P.LABS[int(win_L[k])]
        ab = [(dy(win_a[k, n], 30), dy(win_b[k, n], 30)) for n in range(16)]
        return E.check_win(C, list(perm), list(sg), ab)
    if code == 5:
        x = [dy(v * (1 - 2.0 ** -30), 40) for v in wit_x[k]]
        return E.check_wit(C, x)
    raise ValueError(code)


DOMVOL = float(np.prod((np.array(ROOT_HI, float) - np.array(ROOT_LO, float)) / DEN))


def worker(item):
    """process the cells of one task depth-first; stop after CAP cells (or if the stack gets large) and return the
    unprocessed cells, which the master re-queues as new tasks (bounded memory per worker)."""
    stack_lo, stack_hi, minlog2, cap = item
    minw = DEN >> minlog2
    stack_lo = np.array(stack_lo, dtype=np.int64); stack_hi = np.array(stack_hi, dtype=np.int64)
    counts = [0] * 6; xfail = 0; unresolved = []; nodes = 0; minside = DEN; vol = 0.0; ivol = 0
    B = 2000
    while len(stack_lo) and nodes < cap and len(stack_lo) < 100000 and len(unresolved) < 100:
        lo = stack_lo[-B:]; hi = stack_hi[-B:]
        stack_lo = stack_lo[:-B]; stack_hi = stack_hi[:-B]
        nodes += len(lo)
        flo = lo.astype(float) / DEN; fhi = hi.astype(float) / DEN
        code, *prop = P.propose(flo, fhi)
        tosplit = np.zeros(len(lo), bool)
        for k in range(len(lo)):
            c = int(code[k])
            if c and exact_check(c, lo[k].tolist(), hi[k].tolist(), k, prop):
                counts[c] += 1
                vol += float(np.prod((fhi[k] - flo[k])))      # monitoring only
                w = 1
                for j in range(9):                                # exact integer volume of the leaf
                    w *= int(hi[k, j]) - int(lo[k, j])
                ivol += w
            else:
                if c:
                    xfail += 1
                tosplit[k] = True
        if tosplit.any():
            l = lo[tosplit]; h = hi[tosplit]
            small = np.max(h - l, axis=1) < minw
            for k in np.where(small)[0]:
                unresolved.append((l[k].tolist(), h[k].tolist()))
            l = l[~small]; h = h[~small]
            counts[0] += len(l)
            if len(l):
                minside = min(minside, int(np.min(np.max(h - l, axis=1))))
                cl, ch = split(l, h)
                stack_lo = np.concatenate([stack_lo, cl]); stack_hi = np.concatenate([stack_hi, ch])
    return counts, xfail, unresolved, nodes, minside, vol / DOMVOL, (stack_lo, stack_hi), ivol


def main():
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    nitems = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
    minlog2 = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    cap = int(float(sys.argv[4])) if len(sys.argv) > 4 else 500000
    here = os.path.dirname(os.path.abspath(__file__))
    if sys.flags.optimize:
        sys.exit('FAIL: do not run with python -O')
    h35 = S1.h35_lower()[0]                                # exact lower bound for h(3/5), needed by WIN leaves
    if not h35 > 0:
        sys.exit('FAIL: Step 1 constant h(3/5) not certified positive')
    print('Step 1 constant (check_step1.py): h(3/5) >= %.12f > 0 (exact)' % float(h35))
    progress = os.path.join(tempfile.gettempdir(), 'lambda3_four_progress.txt')   # monitoring only, outside the repo
    for f in ('exact.py', 'proposals.py', 'check_step1.py'):
        print('sha256 %s %s' % (hashlib.sha256(open(os.path.join(here, f), 'rb').read()).hexdigest(), f))
    print('S_LO, S_HI =', float(E.S_LO), float(E.S_HI), ' (exact rationals; S_HI - S_LO =', float(E.S_HI - E.S_LO), ')')
    t0 = time.time()
    # initial work items: plain bisection (no tests; splitting is always sound)
    lo = np.array([ROOT_LO], dtype=np.int64); hi = np.array([ROOT_HI], dtype=np.int64)
    while len(lo) < nitems:
        lo, hi = split(lo, hi)
    pending = deque((lo[k:k + 1], hi[k:k + 1], minlog2, cap) for k in range(len(lo)))
    # the initial cells are internal nodes: count them as splits
    tot = [0] * 6; tot[0] = len(lo) - 1
    xfail = 0; unres = []; nodes = len(lo) - 1; minside = DEN; done = 0; requeued = 0; vol = 0.0
    maxnodes_task = 0; last = 0.0; ivol = 0; last_done = time.time(); STALL = 7200
    with Pool(nw) as pool:
        active = []
        while pending or active:
            while pending and len(active) < 2 * nw:
                active.append(pool.apply_async(worker, (pending.popleft(),)))
            ready = [a for a in active if a.ready()]
            if not ready:
                if time.time() - last_done > STALL:
                    pool.terminate()
                    print('FAIL: no task finished for %d s (worker lost?)' % STALL); sys.exit(1)
                time.sleep(0.02)
                continue
            last_done = time.time()
            for a in ready:
                active.remove(a)
                counts, xf, un, nd, ms, vl, left, iv = a.get()
                ivol += iv
                for c in range(6):
                    tot[c] += counts[c]
                xfail += xf; unres += un; nodes += nd; minside = min(minside, ms); done += 1; vol += vl
                maxnodes_task = max(maxnodes_task, nd)
                if len(left[0]):
                    requeued += 1
                    for st in range(0, len(left[0]), 20000):
                        pending.append((left[0][st:st + 20000], left[1][st:st + 20000], minlog2, cap))
            if len(unres) >= 100:
                pool.terminate()
                break
            if time.time() - last > 60:
                last = time.time()
                line = ('  %8.0f s, tasks done %d (re-queued %d), pending %d, nodes %d, volume certified %.6f, leaves %s, '
                        'exact-check failures (re-split) %d, unresolved %d'
                        % (time.time() - t0, done, requeued, len(pending), nodes, vol,
                           dict(zip(CODES[1:], tot[1:])), xfail, len(unres)))
                print(line, flush=True)
                with open(progress, 'a') as f:   # monitoring only
                    f.write(line + '\n')
    leaves = sum(tot[1:])
    print('tasks: %d (of which %d re-queued their leftover cells), max cells in one task %d' % (done, requeued, maxnodes_task))
    print('nodes (all cells processed):', nodes, ' internal (split):', tot[0], ' leaves:', leaves)
    print('leaves by type:', dict(zip(CODES[1:], tot[1:])))
    print('proposals rejected by the exact check (cell split instead):', xfail)
    print('smallest longest side of a split cell: 2^%.1f' % (np.log2(minside / DEN)))
    print('volume fraction of D in verified leaves (floating point, monitoring only): %.9f' % vol)
    print('wall time %.1f s' % (time.time() - t0))
    if unres:
        print('FAIL: %d unresolved cells, e.g.' % len(unres))
        for l, h in unres[:10]:
            print('   ', [float(Fr(v, DEN)) for v in l], [float(Fr(v, DEN)) for v in h])
        sys.exit(1)
    if tot[0] + 1 != leaves:
        print('FAIL: tree bookkeeping inconsistent (leaves != splits + 1)'); sys.exit(1)
    rootvol = 1
    for j in range(9):
        rootvol *= ROOT_HI[j] - ROOT_LO[j]
    print('exact integer volume of the leaves equals the volume of D:', ivol == rootvol)
    if ivol != rootvol:
        print('FAIL: leaf volumes do not add up to the volume of D'); sys.exit(1)
    print('CERTIFIED: every cell of the normalised domain is a DOM/ORD/INF/WIN/WIT leaf (all checked exactly), '
          'the leaf volumes add up exactly to the volume of D, and h(3/5) > 0 (Step 1) is certified.')


if __name__ == '__main__':
    main()
