# Certificate: lambda_3(4) = sin(pi/8) (Conjecture conj:simplex for d = 3), computer-assisted, exact arithmetic

Status (2026-12-06): proof and certificate complete. **Refereed** in four parts (A normalisation, B box bounds and
DOM/ORD/INF/WIT, C Lemma G and WIN, D code audit), all "accept / sound with fixes"; all 15 fixes applied (write-up in
Sections 2.1-2.6; code: no asserts in decisions, refusal under python -O, exact integer volume check, Step 1 check
inside the driver, stall timeout, progress file outside the repository). Main certificate re-run after the fixes
(Section 4); the independent check is unchanged (same sha256) and its earlier run stands. Paper I: Theorem thm:tetra
and Appendix app:tetra (appendix refereed separately, fixes applied).

Names in the current paper (`paper1/main_lean.tex`, updated 2026-12-23): Lemma G below is Lemma `lem:caps`
(Appendix `app:window`) and its condition (G2') is `eq:caps-G`; Step 1 is Lemma `lem:opposite-caps`, and the bound
h(3/5) > 0 is Lemma `lem:W4` (h = W_4); the upper bound is Corollary `cor:simplex`; the box D is called Omega.

## 1. Statement

**Theorem.** Let s = sin(pi/8). Every set T of four points of the closed unit ball B of R^3 has rho(T) >= s.
With Corollary cor:simplex of Paper I (lambda_d(d+1) <= sin(pi/(2(d+1)))), lambda_3(4) = sin(pi/8).

Notation as in Paper I: rho(T) = max_{x in B} min_{H} dist(x, H) over the planes H spanned by affinely independent
triples of T (the minimum over an empty set is +infinity); dist(x, {<y,u> = m}) = |<x,u> - m| for |u| = 1.

## 2. Proof

**2.1 Degenerate T.** If T is affinely dependent it lies in a plane E, and every independent triple spans E (if there
is none, rho = +infinity). Writing E = {<y,u> = m}, |u| = 1, rho(T) = max_{|x| <= 1} |<x,u> - m| = 1 + |m| >= 1 > s,
attained at x = -sgn(m) u. From now on T is a tetrahedron with vertices p_1, .., p_4 in B; its spanned planes are its four facet
planes H_i (H_i through the vertices other than p_i), and:

(F) every three facet planes have a common point in B (the vertex they share).

**2.2 Normalisation.** rho and (F) are invariant under orthogonal maps of R^3. Write H_i = {<x,u_i> = m_i}, |u_i| = 1;
(u_i, m_i) and (-u_i, -m_i) give the same plane, and |m_i| <= 1 as H_i contains a vertex in B. Relabel: let {1,2} be a pair
of planes with the largest angle between their normal lines (|<u_1,u_2>| <= |<u_i,u_j>| for all pairs), label 1 the one
of the two with the larger |m|, and label 3 the one of the other two with the larger |m|. Orient u_1 so that m_1 >= 0
and rotate so that u_1 = e3. Orient u_2 so that its z-coordinate is >= 0 and rotate about e3 so that u_2 = (x, 0, z),
x >= 0. Orient u_3, u_4 so that their z-coordinates are >= 0, and if u_3 has y < 0 apply the reflection
(x,y,z) -> (x,-y,z) (it fixes e3, u_2 and all offsets). A unit vector with z >= 0 is St(a,b) for exactly one (a,b) in
the closed unit disc, (a,b) = (x,y)/(1+z), where St(a,b) = (2a, 2b, 1-a^2-b^2)/(1+a^2+b^2). So the configuration is
p = (m1, m2, m3, m4, a2, a3, b3, a4, b4) with u_1 = e3, u_2 = St(a2,0), u_3 = St(a3,b3), u_4 = St(a4,b4), in the box

  D = [0,1] x [-1,1]^3 x [0,1] x [-1,1] x [0,1] x [-1,1]^2,

and it satisfies (O1) |<u_i,u_j>| >= <u_1,u_2> = (1-a2^2)/(1+a2^2) for all pairs, (O2) m_1 >= |m_2|, (O3) |m_3| >= |m_4|,
(N) a3^2 + b3^2 <= 1, a4^2 + b4^2 <= 1, and (F), which as a condition on p reads: for every triple {i,j,k} the system
<x,u_l> = m_l (l in {i,j,k}) has a solution x in B. For p in D put rho(p) = max_{x in B} min_{i=1..4} |<x,u_i(p)> - m_i|.
Then rho(T) = rho(p): the spanned planes of T are exactly H_1, .., H_4; orthogonal maps fix B and send {<x,u> = m} to
{<x,Qu> = m}; (u,m) -> (-u,-m) does not change the plane; relabelling permutes the minimum. (For a genuine tetrahedron the
solution in (F) is the shared vertex, any three u_i are linearly independent and no two are parallel, so a2 > 0; boundary
cases of D such as a2 = 1, m1 = 0, equality in (O1)-(O3) and normals on the equator, a^2 + b^2 = 1, do occur.)

**2.3 Bounds on a cell.** A cell is a closed box Q in D with centre p^0 and half-widths h. For p in Q:
|m_i - m_i^0| <= hm_i; |u_i - u_i^0| <= r_i := 2/(1 + min_Q a^2 + min_Q b^2) * sqrt(ha^2 + hb^2) ((a,b) the parameters
of u_i; r_1 = 0; for u_2 = St(a2, 0) put b = 0, hb = 0), because St is conformal with |dSt| = 2/(1+a^2+b^2) |d(a,b)|
(|d_a St| = 2/(1+a^2+b^2) by direct computation, and d_a St, d_b St are orthogonal of equal length), integrated along the
segment from (a^0,b^0) to (a,b). The segment lies in the projection of Q to the (a,b)-coordinates of u_i (a box, so
convex) and has length <= sqrt(ha^2 + hb^2); on it a^2 >= min_Q a^2 and b^2 >= min_Q b^2 hold separately, so the factor
2/(1+a^2+b^2) is at most 2/(1 + min_Q a^2 + min_Q b^2). Here min of t^2 over an interval [lo, hi] is 0 if lo <= 0 <= hi
and min(lo^2, hi^2) otherwise.

**2.4 Leaf lemmas.** A cell Q is a leaf of one of the following types if the stated inequalities hold (they are checked
in exact arithmetic with rational upper bounds for the square roots and for s):

- DOM: min_Q(a3^2) + min_Q(b3^2) > 1 or the same for (a4,b4). Then no point of Q satisfies (N).
- ORD: for some pair (i,j) != (1,2), |<u_i^0,u_j^0>| + r_i + r_j < (1 - a2hi^2)/(1 + a2hi^2) (a2hi = max_Q a2); or
  min_Q|m_2| > max_Q m_1; or max_Q|m_3| < min_Q|m_4|. Then (O1), (O2) or (O3) fails strictly at every point of Q:
  <u,v> - <u^0,v^0> = <u - u^0, v> + <u^0, v - v^0>, so | |<u,v>| - |<u^0,v^0>| | <= |u - u^0| + |v - v^0| (using only
  |v| = 1 and |u^0| = 1, and ||alpha| - |beta|| <= |alpha - beta|); and (1-a^2)/(1+a^2) is decreasing on [0,1], a2 >= 0
  by D, so its minimum over Q is at a2hi.
- INF (Farkas-type; the argument is direct): for a triple {i,j,k} and lambda in Q^3, sum_l (lambda_l m_l^0 - |lambda_l| hm_l)
  - |sum_l lambda_l u_l^0| - sum_l |lambda_l| r_l > 0. Then at every point of Q, if y in B were on the three planes,
  sum lambda_l m_l = <y, sum lambda_l u_l> <= |sum lambda_l u_l|, but the left side is > the right side. So (F) fails.
  The lower bound for sum lambda_l m_l uses |lambda_l| in the error term, so no sign condition on lambda is needed.
  lambda may have a zero entry: then the two remaining planes have no common point in B, so every triple containing
  both fails. (Heuristic remark, not used: such PAIR certificates seem to be needed near configurations whose planes
  nearly share a line outside B, where every triple is nearly degenerate.)
- WIT: for some rational x with |x|^2 <= 1 (checked exactly), |<x,u_i^0> - m_i^0| - hm_i - |x| r_i >= s for i = 1..4.
  Then |<x,u_i> - m_i| >= |<x,u_i^0> - m_i^0| - |x| |u_i - u_i^0| - |m_i - m_i^0| >= s at every point of Q, so
  rho(p) >= s (definition of rho(p) in 2.2).
- WIN: max_Q |m_i| <= 3/5 for all i, and for some labelling (a bijection pi: {0,1,2,3} -> planes and signs
  zeta_0..zeta_3) and every k in Z_8 and mid in {k+1, k+2} there are a, b >= 0 with
      a (t_k^0 - hm_k - r_k) + b (t_{k+3}^0 - hm_{k+3} - r_{k+3}) - |c_mid^0 - a c_k^0 - b c_{k+3}^0| - (t_mid^0 + hm_mid + r_mid) >= 0,
  where c_k = zeta_k u_{pi(k)}, t_k = s + zeta_k m_{pi(k)} for k = 0..3, c_{k+4} = -c_k, t_{k+4} = s - zeta_k m_{pi(k)}
  (hm, r of the plane pi(k mod 4); superscript 0: at the centre). Then at every point of Q the hypotheses of Lemma G
  below hold, so rho >= s.

**Lemma G.** Let H_i = {<y,u_i> = m_i}, i = 0..3, be planes with |u_i| = 1 and max_i|m_i| <= 3/5, and fix a labelling
(pi, zeta) as above; let C_k = {x in S^2 : <x,c_k> >= t_k}, k in Z_8. Suppose that for every k in Z_8 and
mid in {k+1, k+2} there are a, b >= 0 with a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid (condition (G2')).
Then some x in S^2 has dist(x, H_i) >= s for all i.

(Here zeta_{k+4} := -zeta_k, so C_k = {x in S^2 : zeta_k(<x,u_{pi(k mod 4)}> - m_{pi(k mod 4)}) >= s} for all k in Z_8.)

*Proof.* Step 1 (Paper I, Lemma lem:opposite-caps, used at the start of the proof of Lemma lem:caps, which allows any
labelling). Step 1 uses only c_{k+4} = -c_k, the form
t_k = s + zeta_k m, t_{k+4} = s - zeta_k m, and |t_k| < 1 (here s + 3/5 < 1 and s - 3/5 > -1, so every cap has radius
arccos t_k in (0, pi)); the length Lambda >= pi of the path c_0, .., c_4 = -c_0 holds for any unit vectors by the triangle
inequality on S^2. So it applies to any labelling (pi, zeta): some j in Z_8 has Phi_j >= 0, i.e. C_j and C_{j+5} meet, provided
h(mu) := pi - 3 arcsin(s+mu) - 5 arcsin(s-mu) >= 0 for mu = max|m_i|. Paper I now proves this by hand for mu <= 3/5
(Lemma lem:W4). It was first proved in `experiments/simplex_d3/local_lemma.md`, "Addendum: Step 1 for offsets up to
3/5" (refereed 2026-12-03; h(0) = 0, h is unimodal on [0, 1-s), and h(3/5) = 0.0836 > 0). The value h(3/5) > 0 is re-checked by
`check_step1.py` with rigorous rational bounds: Maclaurin partial sums (lower bounds for arcsin on (0,1]), Machin's
formula with alternating arctan partial sums (upper bound for pi), s replaced by its rational upper bound and square
roots rounded down where this lowers the bound; the driver runs this check before it can print CERTIFIED. (Notation:
the addendum's notation differs from Paper I's; Paper I's W_K is the function h here for K = 4.) Step 2: put k = j + 5, so k + 3 = j, and take x in C_k cap C_{k+3}. For mid in {k+1, k+2} and the
a, b >= 0 of (G2'), as |x| = 1,
<x, c_mid> = a<x,c_k> + b<x,c_{k+3}> + <x, c_mid - a c_k - b c_{k+3}> >= a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid.
So x lies in C_k, .., C_{k+3}, which belong to the four distinct planes pi(k mod 4), .., pi(k+3 mod 4) (pi is a
bijection), and |<x,u> - m| >= s for each, i.e. dist(x, H_i) >= s for all i. QED

(Remark: the hypotheses of prop:window imply those of Lemma G with (a,b) = (sqrt2, 1) for mid = k+1 and (1, sqrt2) for
mid = k+2: this is exactly the last paragraph of Paper I's proof of prop:window, which checks condition eq:caps-G. So Lemma G contains prop:window; at the extremal pencil (G2') holds with
slack sqrt2 s.)

The robust inequality of WIN implies (G2') at every point of Q (a, b chosen at the centre are reused on all of Q,
which is allowed since (G2') only asks for existence), since t_k >= t_k^0 - hm_k, t_mid <= t_mid^0 + hm_mid and
|c_mid - a c_k - b c_{k+3}| <= |c_mid^0 - a c_k^0 - b c_{k+3}^0| + r_mid + a r_k + b r_{k+3}.

**2.5 The computation.** `cert_lambda3_four.py` bisects D (exact integer bisection, coordinates integer / 2^50)
until every cell is a DOM, ORD, INF, WIN or WIT leaf, each verified by `exact.py` in exact rational arithmetic
(Python ints and fractions.Fraction; square roots replaced by rational upper bounds via math.isqrt; s by rational bounds
S_LO < s < S_HI with S_HI - S_LO < 1e-30 (about 2.6e-31), derived from integer bounds for sqrt 2). Floating point (`proposals.py`) only
proposes which test to try and its data (witness x, multipliers lambda, labelling and a, b); a proposal that fails the
exact check just causes a further split. The run fails if a cell with all sides < 2^-30 is undecided.

**2.6 Conclusion.** Every normalised tetrahedron configuration (2.2) lies in some leaf. DOM, ORD and INF leaves exclude
(N), (O1)-(O3), (F) by a STRICT violation at every point of the closed leaf, and the configuration satisfies them (with
equality allowed), so it is not in such a leaf. So it is in a WIN or WIT leaf, and rho(T) = rho(p) >= s. QED (modulo the run below)

## 3. What is used from elsewhere

- Paper I, Corollary cor:simplex (upper bound) and the argument for affinely dependent T.
- Paper I, Lemmas lem:opposite-caps and lem:W4 (Step 1 for offsets <= 3/5), proved by hand; first proved in
  `experiments/simplex_d3/local_lemma.md` (addendum, refereed 2026-12-03).
- Not used: E4-E6 of `experiments/stability/NOTES.md` and the statement of prop:window. The neighbourhood of the
  extremal pencil, where rho - s -> 0, is covered by WIN leaves (Lemma G, checked cell by cell), so no region is cut out
  of the branch and bound and there is no matching of regions to check.

## 4. Run

Python 3.13.18, 4 cores. The main certificate was rerun on 2026-12-06 after the referee fixes; the independent check
and the mutation tests are from 2026-12-04, base commit 6bf74aea, when the scripts were not yet committed (the logs record
"untracked"). The log of the independent check records the hash of `verify_independent.py` only, not of the
`proposals.py` it imports, which was first committed on 2026-12-05 (56f0a16). Proposals are untrusted, so this does not
affect soundness, but the proposal code behind the count 13 372 144 is not pinned by a hash.

**Main certificate (after referee fixes).** `cd certificates/lambda3_four && python3 -I ../run_logged.py --log
cert_lambda3_four.log.txt --params "..." cert_lambda3_four.py 4 4096 30 500000`. Log: `cert_lambda3_four.log.txt`,
2026-12-06, base commit 56f0a16 with the fixed scripts not yet committed (their sha256 are in the log: the driver
6cf4968b...50da; exact.py, proposals.py, check_step1.py printed by the driver). Exit status 0, wall time 2374 s (machine
shared with other jobs; the first run, before the fixes, took 1857 s), output ends with `CERTIFIED`, including: Step 1
constant h(3/5) >= 0.083634337491 > 0 (exact), and the exact integer volumes of the leaves add up to the volume of D.
The bisection tree is the same as in the first run.

| quantity | value |
|---|---|
| cells processed | 27 066 615 (13 533 307 split, 13 533 308 leaves; tree count consistent) |
| leaves DOM / ORD / INF | 137 686 / 2 272 016 / 2 923 504 |
| leaves WIN / WIT | 68 782 / 8 131 320 |
| proposals rejected by the exact check | 0 |
| undecided cells | 0 |
| most cells in one task | 387 441 (no task reached CAP) |
| S_HI - S_LO | 2.6e-31 |

(The log line "smallest longest side of a split cell: 2^-5.0" means no cell with all sides below 2^-5 had to be split.
The "volume fraction" line is floating point and monitoring only.)

**Step 1 constant.** `check_step1.py` (log `check_step1.log.txt`): exact lower bound h(3/5) >= 0.083634337491 > 0;
exit 0, 0.07 s.

**Sanity and non-vacuity tests** (not part of the proof). `cert_mutation_tests.py` (log `cert_mutation_tests.log.txt`):
all pass, 45 s. They are: normalisation of 2000 random tetrahedra (FLOATING POINT, max |rho change| 5.6e-16); the
pencil cell (side 2^-12) is an exact WIN leaf, and without WIN the branch and bound does not close it in 20 000 cells;
a far pencil (rho = 0.275 < s) gives an exact INF leaf and its witness fails the exact WIT check; the inscribed regular
tetrahedron gives an exact WIT leaf.

**Independent check.** `verify_independent.py` (log `verify_independent.log.txt`): a second exact implementation of
the leaf checks (see its docstring) with a different bisection tree. RESULT: exit status 0, wall time 1835 s, output ends with `INDEPENDENT CHECK PASSED`; leaves DOM / ORD / INF / WIN / WIT = 123 577 / 2 176 946 / 2 917 475 / 65 625 / 8 088 521 (13 372 144 leaves, 13 372 143 internal nodes; tree count consistent); 0 proposals rejected by the exact check. Log: `verify_independent.log.txt`.
