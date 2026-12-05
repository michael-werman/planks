#!/usr/bin/env python3
"""FLOATING POINT prototype (not a certificate): branch and bound for lambda_3(4) >= sin(pi/8) in plane coordinates.

Configuration = four planes H_i = {<x,u_i> = m_i}, |u_i| = 1. Gauge (see NOTES.md, Section 2):
  u_1 = e3, m_1 in [0,1];  u_2 = St(a2, 0), a2 in [0,1];  u_3 = St(a3, b3), a3 in [-1,1], b3 in [0,1];
  u_4 = St(a4, b4) in [-1,1]^2;  m_2, m_3, m_4 in [-1,1];
  St(a,b) = (2a, 2b, 1-a^2-b^2)/(1+a^2+b^2) (inverse stereographic projection; |dSt| = 2|d(a,b)|/(1+a^2+b^2)).
  Labels: {1,2} is a pair with the largest angle between normal LINES; m_1 >= |m_2|; |m_3| >= |m_4|.
Parameter vector (9): [m1, m2, m3, m4, a2, a3, b3, a4, b4].

A cell (box) is closed by
  DOM  (a3,b3) or (a4,b4) entirely outside the closed unit disc (normal with z < 0: a duplicate);
  ORD  the labelling conditions fail on the whole cell;
  INF  some triple of planes has no common point in the closed ball on the whole cell (Farkas certificate lambda:
       sum lambda_l m_l > |sum lambda_l u_l| on the cell);
  WIN  max|m_i| <= 3/5 on the cell and, for some labelling of the 8 caps C_k = {x in S^2: <x,c_k> >= t_k}
       (c_k = zeta_k u_{pi(k)}, t_k = s + zeta_k m_{pi(k)}, c_{k+4} = -c_k), for all windows k in Z_8 and middle caps
       mid in {k+1, k+2}: a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid with some a, b >= 0 (G2');
       then Step 1 of prop:window (valid for M <= 3/5, local_lemma.md addendum) + G2' give rho >= s;
  WIT  a witness x in the ball with sigma_i(<x,u_i> - m_i) >= s on the whole cell.
Over a cell, |u_i - u_i^0| <= r_i := 2/(1 + rmin_i^2) * sqrt(ha_i^2 + hb_i^2), |m_i - m_i^0| <= hm_i.
Otherwise the cell is bisected along its widest weighted side.

Usage: python3 tbb_float.py run [MAXCELLS] [SEED-subbox options...]   (see main)
"""
import sys, math, time, itertools
import numpy as np

S = math.sin(math.pi / 8)
MWIN = 0.6
USE_E = False


def step1_ok(lo, hi):
    """Step 1 eligibility of a cell: max|m| <= 3/5, or max|m| < 1 - s and
    E = pi - sum_i A(max|m_i|) + max_i Delta(min|m_i|) > 0 (A(m) = asin(s+m) + asin(s-m), Delta(t) = asin(s+t) - asin(s-t))."""
    M = np.maximum(np.abs(lo[:, :4]), np.abs(hi[:, :4]))
    mu = np.sqrt(minsq(lo[:, :4], hi[:, :4]))
    ok1 = M.max(axis=1) <= MWIN
    Mc = np.minimum(M, 1 - S - 1e-6)
    A = np.arcsin(S + Mc) + np.arcsin(S - Mc)
    D = np.arcsin(S + mu) - np.arcsin(S - mu)
    E = math.pi - A.sum(axis=1) + D.max(axis=1)
    ok2 = (M.max(axis=1) < 1 - S - 0.002) & (E > 0.01) & USE_E
    return ok1 | ok2
LO0 = np.array([0., -1, -1, -1, 0, -1, 0, -1, -1])
HI0 = np.array([1., 1, 1, 1, 1, 1, 1, 1, 1])
TRIPLES = [(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]  # triple without plane l
PAIRS_ORD = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def stereo(a, b):
    r2 = a * a + b * b
    d = 1 + r2
    return np.stack([2 * a / d, 2 * b / d, (1 - r2) / d], axis=-1)


def minsq(lo, hi):
    return np.where((lo <= 0) & (hi >= 0), 0.0, np.minimum(lo * lo, hi * hi))


def geometry(lo, hi):
    """centre normals U0 (N,4,3), offsets m0 (N,4), radii r (N,4), hm (N,4)."""
    c = (lo + hi) / 2; h = (hi - lo) / 2
    N = len(lo)
    U0 = np.empty((N, 4, 3))
    U0[:, 0] = [0, 0, 1]
    U0[:, 1] = stereo(c[:, 4], np.zeros(N))
    U0[:, 2] = stereo(c[:, 5], c[:, 6])
    U0[:, 3] = stereo(c[:, 7], c[:, 8])
    r = np.zeros((N, 4))
    r[:, 1] = 2 / (1 + minsq(lo[:, 4], hi[:, 4])) * h[:, 4]
    r[:, 2] = 2 / (1 + minsq(lo[:, 5], hi[:, 5]) + minsq(lo[:, 6], hi[:, 6])) * np.hypot(h[:, 5], h[:, 6])
    r[:, 3] = 2 / (1 + minsq(lo[:, 7], hi[:, 7]) + minsq(lo[:, 8], hi[:, 8])) * np.hypot(h[:, 7], h[:, 8])
    return U0, c[:, :4].copy(), r, h[:, :4].copy()


# ---------------------------------------------------------------- DOM / ORD
def test_dom(lo, hi):
    out3 = minsq(lo[:, 5], hi[:, 5]) + minsq(lo[:, 6], hi[:, 6]) > 1
    out4 = minsq(lo[:, 7], hi[:, 7]) + minsq(lo[:, 8], hi[:, 8]) > 1
    return out3 | out4


def test_ord(lo, hi, U0, r):
    a2h = hi[:, 4]
    c12lo = (1 - a2h ** 2) / (1 + a2h ** 2)       # <u1,u2> is decreasing in a2 >= 0
    bad = np.zeros(len(lo), bool)
    for i, j in PAIRS_ORD:
        up = np.abs(np.einsum('ni,ni->n', U0[:, i], U0[:, j])) + r[:, i] + r[:, j]
        bad |= up < c12lo
    # m1 >= |m2|
    absm2min = minsq(lo[:, 1], hi[:, 1]) ** 0.5
    bad |= absm2min > hi[:, 0]
    absm3max = np.maximum(np.abs(lo[:, 2]), np.abs(hi[:, 2]))
    absm4min = minsq(lo[:, 3], hi[:, 3]) ** 0.5
    bad |= absm3max < absm4min
    return bad


# ---------------------------------------------------------------- INF
def test_inf(U0, m0, r, hm):
    """returns best slack over the 4 triples (>0 => infeasible cell) and the triple index and lambda"""
    N = len(U0)
    best = np.full(N, -np.inf); bl = np.zeros((N, 3)); bt = np.zeros(N, int)
    for l, T in enumerate(TRIPLES):
        A = U0[:, T]                     # (N,3,3) rows u
        b = m0[:, T]
        det = np.linalg.det(A)
        ok = np.abs(det) > 1e-9
        As = np.where(ok[:, None, None], A, np.eye(3))
        p = np.linalg.solve(As, b[..., None])[..., 0]
        pn = np.linalg.norm(p, axis=1)
        w = p / np.maximum(pn, 1e-300)[:, None]
        lam = np.linalg.solve(np.transpose(As, (0, 2, 1)), w[..., None])[..., 0]
        sl = pn - 1 - np.sum(np.abs(lam) * (hm[:, T] + r[:, T]), axis=1)
        sl = np.where(ok & (pn > 1), sl, -np.inf)
        better = sl > best
        best = np.where(better, sl, best); bl[better] = lam[better]; bt[better] = l
    # pairs: the line H_i cap H_j misses the ball (lambda supported on two planes of a triple)
    for i, j in itertools.combinations(range(4), 2):
        l = min(t for t in range(4) if t not in (i, j)); T = TRIPLES[l]
        pi, pj = T.index(i), T.index(j)
        ui = U0[:, i]; uj = U0[:, j]
        c = np.einsum('ni,ni->n', ui, uj); det = 1 - c * c
        ok = det > 1e-12; dets = np.where(ok, det, 1)
        li = (m0[:, i] - c * m0[:, j]) / dets; lj = (m0[:, j] - c * m0[:, i]) / dets
        p = li[:, None] * ui + lj[:, None] * uj
        pn = np.linalg.norm(p, axis=1); pns = np.maximum(pn, 1e-300)
        li = li / pns; lj = lj / pns
        sl = pn - 1 - np.abs(li) * (hm[:, i] + r[:, i]) - np.abs(lj) * (hm[:, j] + r[:, j])
        sl = np.where(ok & (pn > 1), sl, -np.inf)
        better = sl > best
        lam = np.zeros((N, 3)); lam[:, pi] = li; lam[:, pj] = lj
        best = np.where(better, sl, best); bl[better] = lam[better]; bt[better] = l
    return best, bt, bl


# ---------------------------------------------------------------- WIN (G2')
def _labellings():
    labs = []
    for perm in itertools.permutations([1, 2, 3]):
        if perm[0] > perm[2]:
            continue                      # reversal
        for sg in itertools.product([1, -1], repeat=3):
            labs.append(((0,) + perm, (1,) + sg))
    return labs


LABS = _labellings()                      # 24


def _g2_index():
    """for each labelling, window k, mid: (plane, sign) of p=c_k, q=c_{k+3}, v=c_mid"""
    P = np.zeros((len(LABS), 16, 3), int); Z = np.zeros((len(LABS), 16, 3))
    for L, (perm, sg) in enumerate(LABS):
        def cap(k):
            k %= 8
            return perm[k % 4], sg[k % 4] * (1 if k < 4 else -1)
        n = 0
        for k in range(8):
            for mid in (k + 1, k + 2):
                for t, kk in enumerate((k, k + 3, mid)):
                    P[L, n, t], Z[L, n, t] = cap(kk)
                n += 1
    return P, Z


G2P, G2Z = _g2_index()


def g2_value(p, q, v, t1, t2):
    """max_{a,b>=0} a t1 + b t2 - |v - a p - b q| (lower bound: best of a few candidates); returns value, a, b."""
    def f(a, b):
        return a * t1 + b * t2 - np.linalg.norm(v - a[..., None] * p - b[..., None] * q, axis=-1)
    t1c = np.clip(t1, -0.999999, 0.999999); t2c = np.clip(t2, -0.999999, 0.999999)
    gp = np.einsum('...i,...i->...', v, p); gq = np.einsum('...i,...i->...', v, q)
    cands = [(np.zeros_like(t1), np.zeros_like(t1))]
    a1 = np.maximum(gp + t1c * np.sqrt(np.maximum(1 - gp * gp, 0) / (1 - t1c * t1c)), 0)
    cands.append((a1, np.zeros_like(t1)))
    b1 = np.maximum(gq + t2c * np.sqrt(np.maximum(1 - gq * gq, 0) / (1 - t2c * t2c)), 0)
    cands.append((np.zeros_like(t1), b1))
    c = np.einsum('...i,...i->...', p, q)
    det = 1 - c * c
    ok = det > 1e-10
    dets = np.where(ok, det, 1)
    # G^{-1} = [[1,-c],[-c,1]]/det
    d1 = (t1 - c * t2) / dets; d2 = (t2 - c * t1) / dets          # G^{-1} t
    qq = t1 * d1 + t2 * d2
    w1 = (gp - c * gq) / dets; w2 = (gq - c * gp) / dets          # G^{-1} A^T v (projection coefficients)
    perp = v - w1[..., None] * p - w2[..., None] * q
    pn = np.linalg.norm(perp, axis=-1)
    beta = np.sqrt(np.maximum(1 - qq, 1e-300))
    rn = pn / beta
    ya = np.where(ok & (qq < 1), w1 + rn * d1, 0); yb = np.where(ok & (qq < 1), w2 + rn * d2, 0)
    cands.append((np.maximum(ya, 0), np.maximum(yb, 0)))
    cands.append((np.where(ok, np.maximum(w1, 0), 0), np.where(ok, np.maximum(w2, 0), 0)))
    big = ok & (qq >= 1) & (d1 >= 0) & (d2 >= 0)
    cands.append((np.where(big, 1e3 * d1, 0), np.where(big, 1e3 * d2, 0)))
    best = np.full(t1.shape, -np.inf); ba = np.zeros_like(t1); bb = np.zeros_like(t1)
    for a, b in cands:
        val = f(a, b)
        bt = val > best
        best = np.where(bt, val, best); ba = np.where(bt, a, ba); bb = np.where(bt, b, bb)
    return best, ba, bb


def test_win(U0, m0, r, hm, return_ab=False):
    """best over labellings of min over the 16 G2' conditions of the robust slack. Only meaningful if max|m| <= 3/5."""
    N = len(U0)
    pl = G2P.reshape(-1, 3); zs = G2Z.reshape(-1, 3)      # (384, 3)
    cvec = U0[:, pl] * zs[None, :, :, None]               # (N,384,3,3)
    tv = S + zs[None] * m0[:, pl]                         # (N,384,3)
    loss = (hm + r)[:, pl]                                # (N,384,3)
    t1 = tv[..., 0] - loss[..., 0]; t2 = tv[..., 1] - loss[..., 1]
    C = tv[..., 2] + loss[..., 2]
    val, a, b = g2_value(cvec[..., 0, :], cvec[..., 1, :], cvec[..., 2, :], t1, t2)
    sl = (val - C).reshape(N, len(LABS), 16)
    per = sl.min(axis=2)
    L = per.argmax(axis=1)
    best = per[np.arange(N), L]
    if return_ab:
        return best, L, a.reshape(N, len(LABS), 16)[np.arange(N), L], b.reshape(N, len(LABS), 16)[np.arange(N), L]
    return best, L


# ---------------------------------------------------------------- WIT (shifted KKT enumeration, batched)
def _kkt_plan():
    groups = []
    for k in (1, 2, 3):
        idx, sg = [], []
        for A in itertools.combinations(range(4), k):
            for s in itertools.product([1.0, -1.0], repeat=k):
                idx.append(A); sg.append(s)
        groups.append((k, np.array(idx), np.array(sg)))
    sig = np.array(list(itertools.product([1.0, -1.0], repeat=4)))
    return groups, sig


KKT_GROUPS, KKT_SIG = _kkt_plan()


def best_witness(U0, m0, w):
    """x maximising min_i (|<x,u_i> - m_i| - w_i) over the ball (KKT candidates). Returns value (N,), x (N,3)."""
    N = len(U0)
    cands = []
    # interior: sigma_i(<x,u_i> - m_i) - w_i = t
    M = np.zeros((N, 16, 4, 4))
    M[..., :3] = KKT_SIG[None, :, :, None] * U0[:, None, :, :]
    M[..., 3] = -1.0
    rhs = KKT_SIG[None] * m0[:, None, :] + w[:, None, :]
    det = np.linalg.det(M)
    ok = np.abs(det) > 1e-12
    Ms = np.where(ok[..., None, None], M, np.eye(4))
    sol = np.linalg.solve(Ms, rhs[..., None])[..., 0][..., :3]
    sol = np.where(ok[..., None], sol, 0.0)
    cands.append(sol)
    for k, idx, sg in KKT_GROUPS:
        UA = U0[:, idx]                                   # (N,B,k,3)
        G = UA @ np.swapaxes(UA, -1, -2)                  # (N,B,k,k)
        dG = np.linalg.det(G)
        good = np.abs(dG) > 1e-12
        Gs = np.where(good[..., None, None], G, np.eye(k))
        mA = m0[:, idx] + sg[None] * w[:, idx]            # (N,B,k)
        a = np.linalg.solve(Gs, np.broadcast_to(sg[None], mA.shape)[..., None])[..., 0]
        b = np.linalg.solve(Gs, mA[..., None])[..., 0]
        Ga = np.einsum('nbij,nbj->nbi', G, a); Gb = np.einsum('nbij,nbj->nbi', G, b)
        qa = np.einsum('nbi,nbi->nb', a, Ga); qb = np.einsum('nbi,nbi->nb', a, Gb)
        qc = np.einsum('nbi,nbi->nb', b, Gb) - 1
        disc = qb * qb - qa * qc
        okd = good & (disc >= 0) & (np.abs(qa) > 1e-14)
        sq = np.sqrt(np.maximum(disc, 0)); qas = np.where(okd, qa, 1)
        for sgn in (1, -1):
            t = (-qb + sgn * sq) / qas
            y = t[..., None] * a + b
            x = np.einsum('nbi,nbij->nbj', y, UA)
            x = np.where(okd[..., None], x, 0.0)
            cands.append(x)
    X = np.concatenate(cands, axis=1)                      # (N,C,3)
    nx = np.linalg.norm(X, axis=2)
    X = X / np.maximum(nx, 1.0)[..., None]                 # project into the ball (safe)
    vals = np.min(np.abs(np.einsum('ncj,nij->nci', X, U0) - m0[:, None, :]) - w[:, None, :], axis=2)
    j = vals.argmax(axis=1)
    return vals[np.arange(N), j], X[np.arange(N), j]


# ---------------------------------------------------------------- driver
def weights(lo, hi):
    wgt = np.ones_like(lo)
    wgt[:, 4] = 2 / (1 + minsq(lo[:, 4], hi[:, 4]))
    f3 = 2 / (1 + minsq(lo[:, 5], hi[:, 5]) + minsq(lo[:, 6], hi[:, 6]))
    f4 = 2 / (1 + minsq(lo[:, 7], hi[:, 7]) + minsq(lo[:, 8], hi[:, 8]))
    wgt[:, 5] = f3; wgt[:, 6] = f3; wgt[:, 7] = f4; wgt[:, 8] = f4
    return wgt


def classify(lo, hi, eps=1e-9):
    """returns code array: 0 split, 1 DOM, 2 ORD, 3 INF, 4 WIN, 5 WIT; and the witness/window slack for stats"""
    N = len(lo)
    code = np.zeros(N, int)
    m = test_dom(lo, hi); code[m] = 1
    U0, m0, r, hm = geometry(lo, hi)
    rest = code == 0
    if rest.any():
        b = test_ord(lo[rest], hi[rest], U0[rest], r[rest])
        idx = np.where(rest)[0][b]; code[idx] = 2
    rest = code == 0
    if rest.any():
        sl, _, _ = test_inf(U0[rest], m0[rest], r[rest], hm[rest])
        idx = np.where(rest)[0][sl > eps]; code[idx] = 3
    rest = (code == 0) & step1_ok(lo, hi)
    if rest.any():
        ii = np.where(rest)[0]
        for st in range(0, len(ii), 2000):
            jj = ii[st:st + 2000]
            sl, _ = test_win(U0[jj], m0[jj], r[jj], hm[jj])
            code[jj[sl > eps]] = 4
    rest = code == 0
    wslack = np.full(N, np.nan)
    if rest.any():
        ii = np.where(rest)[0]
        val, x = best_witness(U0[ii], m0[ii], r[ii] + hm[ii])
        wslack[ii] = val - S
        code[ii[val - S > eps]] = 5
    return code, wslack


def run(lo0, hi0, maxcells=10 ** 8, batch=4000, minw=1e-5, verbose=True):
    stack_lo = [lo0[None]]; stack_hi = [hi0[None]]
    counts = np.zeros(6, np.int64); nodes = 0; unresolved = 0
    t0 = time.time(); last = t0; maxdepthw = 1.0
    lo_all = np.concatenate(stack_lo); hi_all = np.concatenate(stack_hi)
    pend_lo = [lo_all]; pend_hi = [hi_all]
    worst_split = np.inf
    while pend_lo:
        lo = np.concatenate(pend_lo); hi = np.concatenate(pend_hi)
        pend_lo = []; pend_hi = []
        # take a batch from the end (depth-first-ish), keep the rest pending
        if len(lo) > batch:
            pend_lo.append(lo[:-batch]); pend_hi.append(hi[:-batch])
            lo = lo[-batch:]; hi = hi[-batch:]
        nodes += len(lo)
        code, wsl = classify(lo, hi)
        for c in range(1, 6):
            counts[c] += np.sum(code == c)
        sp = code == 0
        if sp.any():
            l = lo[sp]; h = hi[sp]
            wd = (h - l) * weights(l, h)
            small = np.max(h - l, axis=1) < minw
            unresolved += int(small.sum())
            l = l[~small]; h = h[~small]; wd = wd[~small]
            dim = wd.argmax(axis=1)
            mid = (l[np.arange(len(l)), dim] + h[np.arange(len(l)), dim]) / 2
            l2 = l.copy(); h1 = h.copy()
            h1[np.arange(len(l)), dim] = mid; l2[np.arange(len(l)), dim] = mid
            pend_lo.append(np.concatenate([l, l2])); pend_hi.append(np.concatenate([h1, h]))
        if nodes >= maxcells:
            break
        if verbose and time.time() - last > 30:
            last = time.time()
            npend = sum(len(x) for x in pend_lo)
            print(f'  {time.time()-t0:7.0f}s nodes {nodes:,} leaves DOM/ORD/INF/WIN/WIT {list(counts[1:])} pending {npend:,} unres {unresolved}', flush=True)
    npend = sum(len(x) for x in pend_lo)
    return dict(nodes=nodes, counts=counts[1:].tolist(), pending=npend, unresolved=unresolved, time=time.time() - t0)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'run'
    if mode == 'run':
        maxcells = int(float(sys.argv[2])) if len(sys.argv) > 2 else 10 ** 6
        print(run(LO0, HI0, maxcells))
    elif mode == 'sample':
        # split the domain in 2^9 sub-boxes; solve NS random ones; extrapolate
        ns = int(sys.argv[2]); seed = int(sys.argv[3]); cap = int(float(sys.argv[4]))
        rng = np.random.default_rng(seed)
        tot = 0; capped = 0; res = []
        for t in range(ns):
            bits = rng.integers(0, 2, 9)
            mid = (LO0 + HI0) / 2
            lo = np.where(bits == 0, LO0, mid); hi = np.where(bits == 0, mid, HI0)
            out = run(lo, hi, cap, verbose=False)
            res.append(out); tot += out['nodes']; capped += out['pending'] > 0
            print(t, bits, out, flush=True)
        print('estimate total nodes', tot / ns * 512, 'capped boxes', capped)
