#!/usr/bin/env python3
"""FLOATING POINT DRY RUN (not a certificate). Witness-point branch and bound for lambda_3(4) >= sin(pi/8) in PLANE
coordinates, on slices of the 9-dimensional parameter space, to estimate cell counts and runtimes.

Gauge: u_1 = e3; u_2 = (sin t2, 0, cos t2), t2 in [0, pi/2]; u_3, u_4 with polar angle in [0, pi/2] (sign symmetry
(u, m) ~ (-u, -m)), azimuth phi_3 in [0, pi] (reflection y -> -y), phi_4 in [0, 2 pi).
Offsets m_i in [-1, 1] where free (slice-dependent), 0 otherwise; m_1 >= 0 by the reflection x -> -x when m_1 is free
(then the sign of m_1 is fixed and phi_3 can no longer be halved, so phi_3 in [0, 2 pi) in that case).

A cell (box) is closed by one of
  CERT   witness: x = maximiser of rho at the centre; |<x,u_i> - m_i| changes by at most r_i = |du_i| + |dm_i| over the cell
         (|x| <= 1), with |du| <= dt + sin(t_max) dphi; closed if |<x,u_i^0> - m_i^0| - r_i >= sin(pi/8) for all i;
  WIN    inside the window neighbourhood of prop:window: W(centre) + max r_i <= (sqrt 2 - 1) sin(pi/8), W from Procrustes
         (an upper bound);
  INF    some triple has no common point in B^3 anywhere in the cell: lower bound for
         min_{|x|<=1} max_j |<x,u_j> - m_j| from (|A^{-1} m| - 1) / (sqrt 3 ||A^{-1}||_2) exceeds max_j r_j;
otherwise it is bisected along its widest (Lipschitz-weighted) side; below width WMIN it is UNRESOLVED.

Options (2026-12-03, second round):
  --witness  CERT uses the cell-optimised witness: x maximising min_i (|<x,u_i^0> - m_i^0| - r_i)
             (rho_planes(..., shift=r)), instead of the rho-maximiser at the centre;
  --order    planes labelled by decreasing |m| (plane 1 = largest |m|, then |m_2| >= |m_3| >= |m_4|); a cell is ORD
             (discarded) if for some consecutive pair the order fails throughout the cell;
  --phi3half keep phi_3 in [0, pi] also when m_1 is free: the mirror y -> -y fixes e3, u_2 and every offset, so the
             earlier choice phi_3 in [0, 2 pi) was over-conservative.
Usage: python3 bnb_dryrun.py SLICE [WMIN [NSAMPLE SEED MAXEVALS]] [--witness] [--order] [--phi3half]
       SLICE in {central, m1, m12}
  With NSAMPLE: split the domain in two along EVERY dimension, solve NSAMPLE random sub-boxes (each capped at MAXEVALS
  evaluations; a capped box counts as CAPPED and makes the estimate a lower bound), and extrapolate the total.
"""
import sys, math, time, itertools, numpy as np
from multiprocessing import Pool
from rho_fast import rho_planes
from degenerate import window_dist
S = math.sin(math.pi / 8); WIN = (math.sqrt(2) - 1) * S
TRIPLES = list(itertools.combinations(range(4), 3))

OPTS = set()

def setup(slice_):
    # dims: (name, lo, hi)
    d = [('t2', 0, math.pi / 2), ('t3', 0, math.pi / 2), ('p3', 0, math.pi), ('t4', 0, math.pi / 2), ('p4', 0, 2 * math.pi)]
    if slice_ in ('m1', 'm12'):
        if '--phi3half' not in OPTS: d[2] = ('p3', 0, 2 * math.pi)
        d.append(('m1', 0, 1))
    if slice_ == 'm12':
        d.append(('m2', -1, 1))
    return d

def config(c, names):
    v = dict(zip(names, c))
    t2, t3, p3, t4, p4 = v['t2'], v['t3'], v['p3'], v['t4'], v['p4']
    U = np.array([[0, 0, 1.0], [math.sin(t2), 0, math.cos(t2)],
                  [math.sin(t3) * math.cos(p3), math.sin(t3) * math.sin(p3), math.cos(t3)],
                  [math.sin(t4) * math.cos(p4), math.sin(t4) * math.sin(p4), math.cos(t4)]])
    m = np.array([v.get('m1', 0.0), v.get('m2', 0.0), 0.0, 0.0])
    return U, m

def radii(lo, hi, names):
    h = dict(zip(names, (hi - lo) / 2)); L = dict(zip(names, lo)); H = dict(zip(names, hi))
    def smax(t): return 1.0 if L[t] <= math.pi / 2 <= H[t] else max(math.sin(L[t]), math.sin(H[t]))
    r = np.array([0.0, h['t2'], h['t3'] + smax('t3') * h['p3'], h['t4'] + smax('t4') * h['p4']])
    r[0] += h.get('m1', 0.0); r[1] += h.get('m2', 0.0)
    return r

def weights(lo, hi, names):
    w = []
    for k, n in enumerate(names):
        if n[0] == 'p':
            t = 't' + n[1]; j = names.index(t)
            w.append(1.0 if lo[j] <= math.pi / 2 <= hi[j] else max(math.sin(lo[j]), math.sin(hi[j])))
        else:
            w.append(1.0)
    return np.array(w) * (hi - lo)

def infeasible(U, m, r):
    for T in TRIPLES:
        A = U[list(T)]
        try: Ai = np.linalg.inv(A)
        except np.linalg.LinAlgError: continue
        if abs(np.linalg.det(A)) < 1e-9: continue
        lb = (np.linalg.norm(Ai @ m[list(T)]) - 1) / (math.sqrt(3) * np.linalg.norm(Ai, 2))
        if lb > r[list(T)].max(): return True
    return False

def absmin(a, b):
    return 0.0 if a <= 0 <= b else min(abs(a), abs(b))

def solve_box(args):
    lo, hi, names, wmin, maxevals, opts = args
    OPTS.clear(); OPTS.update(opts)
    mi = [names.index(n) for n in ('m1', 'm2', 'm3', 'm4') if n in names]
    stack = [(np.array(lo, float), np.array(hi, float), 0)]
    cnt = dict(CERT=0, WIN=0, INF=0, ORD=0, UNRES=0, evals=0, maxdepth=0); worst = []
    while stack:
        if cnt['evals'] >= maxevals: cnt['CAPPED'] = 1; break
        lo, hi, dep = stack.pop()
        cnt['maxdepth'] = max(cnt['maxdepth'], dep)
        if '--order' in OPTS and any(absmin(lo[b], hi[b]) > max(abs(lo[a]), abs(hi[a])) for a, b in zip(mi, mi[1:])):
            cnt['ORD'] += 1; continue
        c = (lo + hi) / 2; U, m = config(c, names); r = radii(lo, hi, names)
        if window_dist(U, m) + r.max() <= WIN: cnt['WIN'] += 1; continue
        if np.any(m != 0) and infeasible(U, m, r): cnt['INF'] += 1; continue
        cnt['evals'] += 1
        if '--witness' in OPTS:
            val, x = rho_planes(U, m, return_x=True, shift=r)
        else:
            val, x = rho_planes(U, m, return_x=True)
        if np.min(np.abs(U @ x - m) - r) >= S: cnt['CERT'] += 1; continue
        w = weights(lo, hi, names)
        if w.max() < wmin:
            cnt['UNRES'] += 1; worst.append((float(val), c.tolist())); continue
        k = int(np.argmax(w)); mid = c[k]
        hi1 = hi.copy(); hi1[k] = mid; lo2 = lo.copy(); lo2[k] = mid
        stack.append((lo, hi1, dep + 1)); stack.append((lo2, hi, dep + 1))
    return cnt, sorted(worst)[:5]

if __name__ == '__main__':
    OPTS.update(a for a in sys.argv[1:] if a.startswith('--'))
    sys.argv = [a for a in sys.argv if not a.startswith('--')]
    slice_ = sys.argv[1]; wmin = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-3
    dims = setup(slice_); names = [n for n, _, _ in dims]
    lo = np.array([a for _, a, _ in dims], float); hi = np.array([b for _, _, b in dims], float)
    nsample = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    maxevals = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 12
    # initial split: 2 per dimension along the first 5 dims (all dims when sampling)
    boxes = []
    for bits in itertools.product([0, 1], repeat=len(dims) if nsample else 5):
        l, h = lo.copy(), hi.copy()
        for k, b in enumerate(bits):
            mid = (lo[k] + hi[k]) / 2
            if b: l[k] = mid
            else: h[k] = mid
        boxes.append((l, h, names, wmin, maxevals, sorted(OPTS)))
    nbox = len(boxes)
    if nsample:
        rng = np.random.default_rng(seed); boxes = [boxes[i] for i in rng.choice(nbox, nsample, replace=False)]
    print('# FLOATING POINT DRY RUN, slice %s, dims %s, wmin %g, %d of %d sub-boxes, cap %g evals/box, options %s' %
          (slice_, names, wmin, len(boxes), nbox, maxevals, sorted(OPTS)), flush=True)
    t0 = time.time(); tot = dict(CERT=0, WIN=0, INF=0, ORD=0, UNRES=0, evals=0, maxdepth=0, CAPPED=0); worst = []
    with Pool(4) as p:
        for i, (cnt, wst) in enumerate(p.imap_unordered(solve_box, boxes)):
            for k in tot: tot[k] = max(tot[k], cnt.get(k, 0)) if k == 'maxdepth' else tot[k] + cnt.get(k, 0)
            worst += wst
            print('box %2d/%d  %s  t=%.0fs' % (i + 1, len(boxes), cnt, time.time() - t0), flush=True)
    print('# TOTAL %s  leaves=%d  wall %.0f s' % (tot, tot['CERT'] + tot['WIN'] + tot['INF'] + tot['ORD'] + tot['UNRES'],
                                                  time.time() - t0))
    if nsample:
        print('# extrapolated total evals ~ %.3g (%s)' % (tot['evals'] * nbox / len(boxes),
              'LOWER BOUND: %d boxes capped' % tot['CAPPED'] if tot['CAPPED'] else 'no box capped'))
    for v, c in sorted(worst)[:5]: print('# unresolved: rho(centre)=%.6f at %s' % (v, np.round(c, 4).tolist()))
