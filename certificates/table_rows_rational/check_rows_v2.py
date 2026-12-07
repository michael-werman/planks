#!/usr/bin/env python3
"""Exact confirmation (Python Fractions; no floating point in any decision) of Table tab:rows of Paper I
(paper1/main_short.tex), version with rational c0 (v2, 2026-12-07: labels after the merge of prop:uniform into prop:alld, and row F used
for d >= 8 instead of d >= 11; otherwise identical to check_rows.py): in every row (s0, c0) is a rational point of the unit circle
(a Pythagorean triple), so c0 = sqrt(1 - s0^2) holds exactly and every entry is computed exactly.
Lemma lem:criteria: eps_bar = (1+eta0)/K0, t_bar = (1-r)c0 - r - s0 - eps_bar, gamma = (r - eta0/(1-c0))/(1+eta0),
q = (4 eta0/(1+eta0)) tau^-2. Criterion (i): t_bar > 0 and gamma > 2^-d (for all d >= d0, i.e. gamma > 2^-d0).
Criterion (ii): t_bar >= tau and q^2 < gamma. Also s0, r in (0,1), eta0 >= 0, and K0 <= d0+1 (rows A-C)
or K0 <= 1000 (rows D-F), so that K0 is a lower bound for K.
The proofs are by hand; this script only confirms their arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
# row: (used for, criterion, d0, eta0, s0, c0, r, K0, tau, table entries: t_bar, gamma, q, q^2 upper bound)
rows = {
 'A': ('prop:alld, d>=2',         'ii', 2,  F(1,600), F(16,65),   F(63,65),   F(1,10),   3,    F(9,50),
       F(4499,23400),     F(55,1202), F(10000,48681), F(423,10000)),
 'B': ('prop:alld, d>=3',         'i',  3,  F(1,300), F(7,25),    F(24,25),   F(21,100), 4,    None,
       F(527,30000),      F(38,301),  None, None),
 'C': ('prop:alld, d>=11',        'i',  11, F(1,50),  F(189,389), F(340,389), F(4,25),   12,   None,
       F(259,77800),      F(1,833),   None, None),
 'D': ('cor:bang-large-n, d>=2',  'ii', 2,  F(1,180), F(12,37),   F(35,37),   F(7,50),   1000, F(17,50),
       F(2318903,6660000), F(67,1810), F(10000,52309), F(366,10000)),
 'E': ('cor:bang-large-n, d>=3',  'i',  3,  F(1,90),  F(36,85),   F(77,85),   F(1,4),    1000, None,
       F(7453,1530000),   F(95,728),  None, None),
 'F': ('cor:bang-large-n, d>=8',  'i',  8,  F(1,40),  F(28,53),   F(45,53),   F(17,100), 1000, None,
       F(11427,2120000),  F(7,1640),  None, None),
}
for k, (use, cr, d0, eta, s0, c0, r, K0, tau, tb_t, g_t, q_t, q2_t) in rows.items():
    p = f'{k} ({use})'
    chk(f'{p}: s0^2 + c0^2 = 1, 0 < s0, c0, r < 1', s0**2 + c0**2 == 1 and 0 < s0 < 1 and 0 < c0 < 1 and 0 < r < 1)
    chk(f'{p}: eta0 >= 0, K0 > 0', eta >= 0 and K0 > 0)
    # K0 is a lower bound for K = C(n,d): K >= d+1 >= d0+1 (rows A-C), K >= 1000 by hypothesis (rows D-F)
    chk(f'{p}: K0 <= ' + ('d0 + 1' if k in 'ABC' else '1000'), K0 <= (d0 + 1 if k in 'ABC' else 1000))
    eb = (1 + eta) / K0
    tb = (1 - r) * c0 - r - s0 - eb
    g = (r - eta / (1 - c0)) / (1 + eta)
    chk(f'{p}: t_bar = {tb_t}', tb == tb_t)
    chk(f'{p}: gamma = {g_t}', g == g_t)
    if cr == 'i':
        chk(f'{p}: (i) t_bar > 0 and gamma > 2^-{d0} >= 2^-d', tb > 0 and g > F(1, 2**d0))
    else:
        q = 4 * eta / (1 + eta) / tau**2
        chk(f'{p}: q = {q_t}', q == q_t)
        chk(f'{p}: (ii) t_bar >= tau > 0, q^2 < {float(q2_t)} < gamma', tb >= tau > 0 and q**2 < q2_t < g)
for name, v in ok: print('%-75s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
