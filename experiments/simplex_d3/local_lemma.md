# Window lemma: the small-offset neighbourhood of the central pencil (d = 3)

Status: proof by hand (2026-12-03), sanity-checked numerically (`window_check.py`, FLOATING POINT); refereed
2026-12-03 (referee subagent, statement + proof + definitions only): correct, minor fixes applied (see end).
Used in the paper: Proposition prop:window (paper1/main_short.tex, Section sec:window); the paper version was refereed again 2026-12-03 (correct with fixes, applied: M as a bound reduced to M = max|m_k|, non-strict constants at M = 0, closing remark stated with mu = max|m_i|).

## Definitions
- s = sin(pi/8). For x in S^2 and a plane H = {y : <y,u> = m} with |u| = 1, dist(x,H) = |<x,u> - m|.
- d(a,b) = arccos<a,b> is the angular distance on S^2.
- For c in S^2 and t in (-1,1), the closed cap K(c,t) = {x in S^2 : <x,c> >= t} has angular radius arccos t.

## Statement
Let H_i = {<y,u_i> = m_i}, i = 0,1,2,3, be planes in R^3 with |u_i| = 1, and M = max_i |m_i|. Suppose there are signs
eps_0..eps_3 in {+1,-1} and orthonormal vectors e_1, e_2 such that, with q_k = cos(k pi/4) e_1 + sin(k pi/4) e_2,

  |eps_k u_k - q_k| <= alpha  (k = 0,1,2,3)     and     M + alpha <= s tan(pi/8) = (sqrt2 - 1) sin(pi/8)  (~ 0.1585).

Then some x in S^2 has dist(x, H_i) >= s for i = 0,1,2,3.

(No relation between the planes, such as the vertex constraints (P), is assumed. At alpha = M = 0 this is the equality
case of four equal central zones; the lemma says that every configuration within this explicit neighbourhood of the
central pencil, including off-centre planes, leaves a point of the sphere at distance >= s from all four planes.)

## Proof
**Caps.** For k in Z_8 put c_k = eps_k u_k for k = 0..3 and c_{k+4} = -c_k; write i(k) = k mod 4 and eps_{k+4} = -eps_k,
so c_k = eps_k u_{i(k)} for all k. Let t_k = s + eps_k m_{i(k)}; as |t_k| <= s + M < 1, the cap K_k = K(c_k, t_k) is
defined, with radius r_k = pi/2 - rho_k, rho_k = arcsin t_k. If x is in K_k then eps_k(<x,u_{i(k)}> - m_{i(k)}) >= s, so
dist(x, H_{i(k)}) >= s. Four caps K_k, K_{k+1}, K_{k+2}, K_{k+3} (a "window") belong to the four distinct planes
H_{i(k)}, ..., H_{i(k+3)}, so a common point of a window is a point as claimed.

**Step 1: two opposite caps of some window meet.** Let l_j = d(c_j, c_{j+1}) (j in Z_8); then l_{j+4} = l_j. The caps
K_j and K_{j+5} have centres c_j and c_{j+5} = -c_{j+1}, at distance pi - l_j. Two closed caps whose centres are at
distance D <= (sum of radii) meet: the point at distance min(r, D) from the first centre along a shortest geodesic is in
both (if D = 0 it is the common centre; if D = pi any half great circle will do; all radii arccos t lie in (0, pi)). Here r_j + r_{j+5} = pi - rho_j - rho_{j+5}, so K_j and K_{j+5} meet whenever

  Phi_j := l_j - rho_j - rho_{j+5} >= 0.

Put S_i = arcsin(s + m_i) + arcsin(s - m_i) and tau_k = rho_k - rho_{k+4}, so that rho_k + rho_{k+4} = S_{i(k)},
tau_{k+4} = -tau_k and |tau_k| = delta(|m_{i(k)}|), where delta(t) = arcsin(s+t) - arcsin(s-t). Then

  Phi_j + Phi_{j+4} = 2 l_j - S_{i(j)} - S_{i(j+1)},     Phi_j - Phi_{j+4} = tau_{j+1} - tau_j,

so, with j ranging over Z_8, max(Phi_j, Phi_{j+4}) = l_j - (S_{i(j)} + S_{i(j+1)})/2 + |tau_{j+1} - tau_j|/2. Averaging over j = 0,1,2,3,

  max_{j in Z_8} Phi_j >= (1/4) [ Lambda - sum_i S_i + (1/2) sum_{j=0}^{3} |tau_{j+1} - tau_j| ],   Lambda = l_0 + l_1 + l_2 + l_3.

(i) Lambda is the length of a path c_0 -> c_1 -> c_2 -> c_3 -> c_4 = -c_0, so Lambda >= pi.
(ii) sum_i S_i = 8 arcsin s + sum_i e(m_i) = pi + sum_i e(m_i), where e(m) = arcsin(s+m) + arcsin(s-m) - 2 arcsin s.
(iii) The summands |tau_{j+1} - tau_j| are 4-periodic in j (by tau_{k+4} = -tau_k), so for every a,
     sum_{j=0}^{3} |tau_{j+1} - tau_j| = sum_{j=a}^{a+3} |tau_{j+1} - tau_j| >= |tau_{a+4} - tau_a| = 2|tau_a|;
     hence the sum is at least 2 max_i delta(|m_i|).
Therefore
  (W)  max_j Phi_j >= (1/4) [ (Lambda - pi) + max_i delta(|m_i|) - sum_i e(m_i) ] >= (1/4) [ max_i delta(|m_i|) - sum_i e(m_i) ].
(This holds for arbitrary unit vectors u_i and signs, whenever s + |m_i| < 1.)

Now bound the right side for M <= s tan(pi/8) (< s). Let f(y) = (1-y^2)^(-1/2); f >= 1, f is even, and f'(y) = y (1-y^2)^(-3/2) is
increasing on [0,1). For 0 <= t <= M: delta(t) = int_{s-t}^{s+t} f >= 2t; and, as 0 <= s - u for u <= t,
  e(t) = int_0^t (f(s+u) - f(s-u)) du <= int_0^t 2u f'(s+u) du <= t^2 f'(s+t).
Here s + t <= s(1 + tan(pi/8)) = sqrt2 s, and 1 - 2s^2 = cos(pi/4), so f'(s+t) <= f'(sqrt2 s) = sqrt2 s / 2^(-3/4) =
sqrt2 s * 2^(3/4) = 2^(5/4) s < 0.911. As e is even and nondecreasing in |m| (e'(t) = f(s+t) - f(s-t) >= 0 for t >= 0, since
|s+t| >= |s-t| and f is even and increasing in |y|), sum_i e(m_i) <= 4 e(M) <= 3.65 M^2 <= 3.65 s tan(pi/8) M < 0.579 M,
while max_i delta(|m_i|) = delta(M) >= 2M (delta'(t) = f(s+t) + f(s-t) > 0; delta is odd and increasing, which also
gives |tau_k| = delta(|m_{i(k)}|)). So max_j Phi_j >= (1/4)(2M - 0.579 M) >= 0.

**Step 2: the middle caps contain the meeting point.** Take j with Phi_j >= 0 and put k = j + 5; then k + 3 = j + 8 = j,
so by Step 1 there is x in K_k and K_{k+3}. As t_k, t_{k+3} >= s - M, we have <x,c_k>, <x,c_{k+3}> >= s - M.
In the plane of e_1, e_2 one checks q_{k+1} = sqrt2 q_k + q_{k+3} and q_{k+2} = q_k + sqrt2 q_{k+3} (rotation-equivariant
identities; at k = 0: (1/sqrt2, 1/sqrt2) = sqrt2 (1,0) + (-1/sqrt2, 1/sqrt2) and (0,1) = (1,0) + sqrt2 (-1/sqrt2, 1/sqrt2)).
Since q_{k+4} = -q_k and c_{k+4} = -c_k, the hypothesis gives |c_k - q_k| <= alpha for all k in Z_8. Hence
n = c_{k+1} - sqrt2 c_k - c_{k+3} = (c_{k+1} - q_{k+1}) - sqrt2 (c_k - q_k) - (c_{k+3} - q_{k+3}) has |n| <= (2+sqrt2) alpha, and
  <x, c_{k+1}> = sqrt2 <x,c_k> + <x,c_{k+3}> + <x,n> >= (1+sqrt2)(s - M) - (2+sqrt2) alpha.
The right side minus (s + M) equals sqrt2 s - (2+sqrt2)(M + alpha), which is >= 0 by the hypothesis
M + alpha <= sqrt2 s / (2+sqrt2) = s (sqrt2 - 1) = s tan(pi/8). Hence <x,c_{k+1}> >= s + M >= t_{k+1}. So x is in
K_{k+1}; the same computation with q_{k+2} = q_k + sqrt2 q_{k+3} gives x in K_{k+2}. Thus x lies in the whole window, and
dist(x, H_i) >= s for all i. QED

## Numerical sanity check (`python3 window_check.py`, FLOATING POINT)
200000 random configurations: (W) holds in all (min slack 0.0011 over arbitrary configurations); max Phi >= 0 whenever
M <= s tan(pi/8) (min 0.0040); for 100000 random configurations satisfying the hypothesis, the point produced by the proof
has distance >= s from all four planes (min excess -7.8e-16, rounding, at the equality case).

## What this does and does not give for (R)
It settles (R), and hence Conjecture 2 for d = 3 restricted to such tetrahedra, in an explicit neighbourhood of the
extremal configurations: facet normals within alpha of a central pencil and offsets <= s tan(pi/8) - alpha. It does not
use (P). Remaining for (R): (i) configurations whose normals are farther than alpha from every central pencil (there the
margin over sin(pi/8) is only quadratic in the tilt near the boundary of the neighbourhood: F_central - s ~ 0.23 t^2 for
one tilted normal, `relaxed.py` data), and (ii) offsets M > s tan(pi/8) - alpha (margin >= ~0.017 numerically, family 2).
Inequality (W) itself holds for all configurations, so a global proof could try to replace Step 2 (middle caps).

## Referee (2026-12-03)
Verdict: correct (accept with fixes). Fixes applied: (1) the rounding slip 3.65 * 0.1585 replaced by 3.65 s tan(pi/8)
(< 0.579), since s tan(pi/8) = 0.15851 > 0.1585; (2) j ranges over Z_8; (3) the "iff" in Step 2 replaced by a direct
inequality; (4) degenerate cases D = 0, D = pi of the cap-meeting claim; (5) monotonicity of delta justified; (6) the
formula for f'(sqrt2 s) written plainly. The referee's independent checks: constants with mpmath (40 digits),
e(t) <= t^2 f'(s+t) on [1e-6, M_max], and an end-to-end test on 20000 random configurations building x as in the proof
(min slack -6.7e-16, rounding).

## Addendum: Step 1 for offsets up to 3/5 (2026-12-03; proof by hand, interval check `step1_interval.py`; refereed)
**Claim.** Inequality (W) gives max_{j in Z_8} Phi_j >= 0 whenever M = max_i |m_i| <= 3/5 (for arbitrary unit vectors
u_i and signs; Step 2 is not involved).
**Proof.** M <= 3/5 < 1 - s, so s + |m_i| < 1 and all caps are defined; Step 1 up to and including (W) uses only
|t_k| < 1 (not the bound M <= s tan(pi/8)), so (W) holds. On [0, 1-s), delta'(t) = f(s+t) + f(s-t) > 0 and
e'(t) = f(s+t) - f(s-t) >= 0 (f is even and increasing in |y|, and |s+t| >= |s-t|, also when s - t < 0); delta is odd
(so |tau_k| = delta(|m_{i(k)}|)) and e is even. Hence
max_i delta(|m_i|) - sum_i e(m_i) >= delta(M) - 4 e(M) = pi - 3 arcsin(s+M) - 5 arcsin(s-M) =: h(M)
(using 8 arcsin s = pi). Now h(0) = 0 and h'(M) = 5 f(s-M) - 3 f(s+M), f(y) = (1-y^2)^(-1/2). Since both terms are
positive, h'(M) >= 0 iff 25 (1 - (s+M)^2) >= 9 (1 - (s-M)^2) iff 16 M^2 + 68 s M - 16 (1 - s^2) <= 0, i.e. iff
M <= M_1 = (-68 s + sqrt((68 s)^2 + 1024 (1 - s^2)))/32 = 0.41759... So h is nondecreasing on [0, M_1] and nonincreasing
on [M_1, 1-s); hence h >= min(h(0), h(3/5)) on [0, 3/5]. Interval arithmetic (mpmath iv, 50 digits, arcsin(x) =
atan2(x, sqrt(1-x^2))) gives h(3/5) in [0.0836343374910, 0.0836343374911] > 0 and M_1 in [0.41759068686, 0.41759068687].
So h >= 0 on [0, 3/5], and (W) gives max_j Phi_j >= (1/4) h(M) >= 0. QED
(The root of h is M = 0.60647; beyond it the bound obtained from (W) by dropping Lambda - pi and taking the worst case
over the m_i, which is attained when all |m_i| = M, is negative. The value of M_1 is not needed: h is unimodal either way.)

Referee (2026-12-03, statement + proof + definitions only): correct; cosmetic fixes applied (range-free derivative
formulas for delta and e stated in the addendum; wording of the remark on the root). Independent checks: mpmath 60
digits, sympy, interval arithmetic, sign scan of h' on 20000 points, and a floating-point test of (W) (min slack +0.0042).

---

## Helly reduction (refereed 2026-12-03: CORRECT; cosmetic fixes 1-4 and the note of item 5 applied)

Definitions: S^2 unit sphere, B closed unit ball in R^3; K(c,t) = {x in S^2 : <x,c> >= t} for a unit vector c;
c_1..c_k are *positively dependent* if sum lambda_i c_i = 0 for some lambda >= 0, lambda != 0.
Gordan's alternative: for a matrix A exactly one holds: Az > 0 for some z, or A^T y = 0 for some y >= 0, y != 0.

**Lemma (Helly reduction).** Let c_1..c_4 be unit vectors in R^3, t_1..t_4 > 0, K_i = K(c_i, t_i), and suppose
c_1..c_4 are not positively dependent. Then K_1 ∩ ... ∩ K_4 != ∅ iff ∩_{j != i} K_j != ∅ for every i.

*Proof.* "Only if" is clear. Let H_i = {x : <x,c_i> >= t_i}. By Helly's theorem in R^3 it suffices that every four
of the five convex sets B, H_1..H_4 meet. (a) {B} ∪ {H_j : j != i}: a point of ∩_{j != i} K_j lies in S^2 ⊂ B and in
each H_j. (b) {H_1..H_4}: by Gordan (A with rows c_i) there is z with <z,c_i> > 0 for all i, and N z with
N >= max_i t_i / <z,c_i> lies in all H_i. So some x lies in B ∩ H_1 ∩ ... ∩ H_4; <x,c_1> >= t_1 > 0 gives x != 0, and
|x| <= 1. Then y = x/|x| in S^2 has <y,c_i> = <x,c_i>/|x| >= t_i/|x| >= t_i. ∎

*The hypothesis cannot be dropped.* c_i the vertices of a regular tetrahedron (sum 0, pairwise products -1/3),
t_i = cos 85°: every three caps meet (-c_l is at angle arccos(1/3) ≈ 70.5° from the other three), all four do not
(sum <x,c_i> = 0). This is the excluded case of the Corollary (m = 0, eps = sign(a), a = (1,1,1,1)).

**Remark.** Let u_1..u_4 in R^3 with every three linearly independent. The kernel of [u_1..u_4] is spanned by some a
with all a_i != 0, and eps_1 u_1, .., eps_4 u_4 (eps in {+-1}^4) are positively dependent iff eps = ±sign(a).
*Proof.* Rank 3, so the kernel is one-dimensional; a_i = 0 would make the other three dependent. If lambda >= 0,
lambda != 0, sum lambda_i eps_i u_i = 0, then lambda_i eps_i = kappa a_i with kappa != 0, so all lambda_i > 0 and
eps = sign(kappa) sign(a). Conversely, if eps = sigma sign(a), sigma = ±1, then lambda_i = |a_i| works:
sum |a_i| eps_i u_i = sigma sum a_i u_i = 0. ∎ By Gordan, the two patterns ±sign(a) (distinct, as all a_i != 0) are
exactly those realised by no open region {x : eps_i <x,u_i> > 0 for all i}; the other 14 are the 14 regions of
the arrangement of the four central planes.

**Corollary (four planes).** Planes P_i = {<x,u_i> = m_i}, |u_i| = 1, every three u_i linearly independent; s > 0.
(i) If eps != ±sign(a) and s + eps_i m_i > 0 for all i: some x in S^2 has eps_i(<x,u_i> - m_i) >= s for all four i
iff for each i some x_i in S^2 does so for the three j != i. (Lemma with c_i = eps_i u_i, t_i = s + eps_i m_i.)
(ii) If eps = ±sign(a) and all s + eps_i m_i > 0, no such x exists (take lambda > 0 from the Remark:
sum lambda_i <x,c_i> = 0, so some <x,c_i> <= 0 < t_i).
Since dist(x, P_i) = |<x,u_i> - m_i|, (R) holds iff for some eps the four caps K(eps_i u_i, s + eps_i m_i) meet.

*Not covered by this proof* (referee, item 6): sign patterns with some s + eps_i m_i <= 0. Superseded: the Lemma
below (refereed) has no sign condition on t, so Corollary (i) holds without "s + eps_i m_i > 0".

---

## Helly reduction for caps, any t (refereed 2026-12-03: CORRECT; fixes 1-6 applied)

Definitions as above; t_i are arbitrary reals (K(c,t) = ∅ if t > 1, = S^2 if t <= -1).

**Lemma.** Let c_1..c_4 be unit vectors in R^3, not positively dependent, and t_1..t_4 real. If for every i the
three caps K(c_j,t_j), j != i, have a common point, then the four caps have a common point.
*Stronger form (referee, item 6).* If the four caps do not meet, then some subfamily indexed by A', |A'| <= 3, with
linearly independent centres, does not meet.

*Proof.* Let phi(x) = min_i (<x,c_i> - t_i) (concave, continuous) and x^ a maximiser of phi over the unit ball B,
v = phi(x^), A = {i : <x^,c_i> - t_i = v} != ∅.
Step 1 (optimality, normal-cone form; only necessity is used). Since -phi is finite and continuous on R^3, x^
maximises phi on B only if some g in the superdifferential of phi at x^, which is conv{c_i : i in A}, lies in the
normal cone N_B(x^) (= {mu x^ : mu >= 0} if |x^| = 1, {0} if |x^| < 1). [Sum rule for subdifferentials and the
max rule for a minimum of affine functions: TODO verify ref, e.g. Rockafellar, Convex Analysis, Thm 23.8, 27.4.]
So sum_{A} lambda_i c_i = mu x^ with lambda_i >= 0, sum lambda_i = 1, mu >= 0. If mu = 0, extending lambda by zeros
makes c_1..c_4 positively dependent, a contradiction. So mu > 0, |x^| = 1 (an interior maximiser is impossible),
and x^ lies in the cone generated by {c_i : i in A}.
Step 2. If v >= 0, x^ in S^2 lies in every cap. Suppose v < 0.
Step 3 (conic Caratheodory). x^ = sum_{i in A'} kappa_i c_i with A' ⊆ A, {c_i : i in A'} linearly independent,
|A'| <= 3, kappa_i > 0; A' != ∅ since x^ != 0. As |A'| <= 3 < 4, A' lies in a triple T; let y in S^2 satisfy
<y,c_i> >= t_i for i in T.
Step 4. Every i in A' is active, so 1 = <x^,x^> = sum_{A'} kappa_i (t_i + v). Hence
<y,x^> = sum_{A'} kappa_i <y,c_i> >= sum kappa_i t_i = 1 - v sum kappa_i > 1, contradicting |<y,x^>| <= 1. ∎
(Only the caps indexed by A' were used, which gives the stronger form.)

Remarks (referee).
(a) The sign of t_i is not used. If all t_i <= 0 the conclusion is trivial: by Gordan some u has <u,c_i> > 0 for all
    i, and u/|u| lies in every cap. The new content is mixed signs (and a shorter proof for all t_i > 0).
(b) In S^{d-1} ⊂ R^d: caps K(c_i,t_i), i = 1..n, n >= d, centres not positively dependent, meet iff every d of them
    meet (same proof, conic Caratheodory in R^d). For n < d the statement must read "every min(n,d)"; as stated with
    "every d" it is vacuous and false (n = 1, t_1 = 2). Referee's floating-point test at d = 4, n = 5, 6: no violation.
    Such a Helly-type statement for caps is probably classical: TODO verify ref.
(c) The hemisphere hypothesis cannot be dropped: regular-tetrahedron centres (sum 0, products -1/3) and any
    t in (0, 1/3]: every three caps meet (the triple without i contains -c_i), the four do not (sum <x,c_i> = 0).

Consequence for (R) (with the Remark above): for four planes with every three normals linearly independent, if for
one of the 14 admissible sign patterns eps (eps != ±sign(a)) every three of the four caps K(eps_i u_i, s + eps_i m_i)
meet, then some x in S^2 has distance >= s from all four planes. No condition on the offsets. This direction is all
a proof of (R) needs. The converse holds when the two excluded patterns cannot work, e.g. by Corollary (ii) when
their t_i are all > 0; with some t_i <= 0 an excluded pattern may meet, and then the converse is not claimed.
