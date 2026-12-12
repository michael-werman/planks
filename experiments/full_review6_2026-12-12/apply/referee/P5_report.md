# Referee report P5: Section 5.2 (near the extremal pencil), Section 5.3 summary, Appendix C

Source: rd/referee/P5_sec52_appC.txt (line numbers below refer to that file).

## 1. Verdict

**ACCEPT WITH (COSMETIC) FIXES.** I found no FATAL or substantive FIXABLE error. The reorganisation is
consistent: the labelling indices, caps, admissibility and the WIN test all match Lemma `lem:caps`. A few
wording and precision points are listed in Section 3.

## 2. Per item

| Item | Verdict | Notes |
|---|---|---|
| Definitions (s_K, C(c,tau), labelling, (c4:eq:labels), Delta, chi, W_K, admissible, f) | CORRECT | Minor wording points m1, m2 |
| Lemma lem:opposite-caps | CORRECT | |
| Lemma lem:caps | CORRECT | Minor point m3 (letter j used twice) |
| Lemma lem:W (a), (b) | CORRECT | |
| Prop prop:window (statement, sine identity, g_i, admissibility, (caps-G)) | CORRECT | Minor points m4, m5 |
| Sec 5.3 summary (slack sqrt2 s_4, continuity) | CORRECT | Minor point m6 |
| App C: degenerate sets, normalisation, D, (F), (N), (O1)-(O3) | CORRECT | Minor point m7 |
| App C: r_i bound, DOM, ORD, INF, WIT | CORRECT | |
| App C: WIN and its use of lem:caps / lem:W(b), indices | CORRECT | Minor point m8 |
| App C: rounding rule, termination, conclusion | CORRECT | Minor points m8, m9 |

## 3. Issues (all COSMETIC unless stated otherwise)

- **m1 (COSMETIC, l.75-76).** In "put zeta_{k+K} = -zeta_k", zeta is so far given only on {0,...,K-1}.
  Say: "define zeta_{k+K} = -zeta_k for 0 <= k <= K-1; then zeta_{k+K} = -zeta_k for all k in Z_{2K}."
- **m2 (COSMETIC, l.65-66, "The idea").** C(u, s_K+m) is defined only when |s_K+m| < 1. Add "(when
  defined)" or "for |m| < 1-s_K". The paragraph is informal, so nothing depends on it.
- **m3 (COSMETIC, l.143 vs l.163-164).** In Lemma lem:caps, j is the middle index in the hypothesis
  (caps-G) but the Step-1 index in the proof, where the middle index becomes j'. This is correct, but
  writing j' (or i) in the hypothesis as well would avoid the clash.
- **m4 (COSMETIC, l.230).** "holds for K=3, since 12 pi < 41" also needs 41 <= 8*3^{3/2} = 24 sqrt3,
  which holds (41^2 = 1681 < 1728) but is not stated. Suggest "since 12 pi < 41 < 24 sqrt3".
- **m5 (minor GAP, cannot be checked from the excerpt, l.220-221).** "The constant s_K cannot be
  increased, even for simplices: the simplices of Corollary cor:simplex have rho tending to s_K." This
  shows optimality of the Proposition only if those simplices eventually satisfy its hypotheses
  (normals within alpha of the pencil and m_bar + alpha below the bound). The corollary is not in the
  excerpt. Add a half-sentence saying that they do; for hyperplanes alone, m_bar = alpha = 0 (the regular
  pencil) already shows it.
- **m6 (COSMETIC, l.281).** "either it contains no normalised tetrahedron": DOM, ORD and INF show more
  precisely that no point satisfies (F), (N), (O1)-(O3). The appendix says this correctly; the summary
  could match it.
- **m7 (COSMETIC, l.317-318).** An orthogonal map does not "not change ... the common points of the
  planes in B^3": it moves them by g. Say "or whether three of the planes have a common point in B^3".
- **m8 (COSMETIC, l.389-394).** WIN's gamma, gamma' (like xi and x) must be rational for the exact
  check. Implied by "checked in exact rational arithmetic", but worth stating. In WIN, s_4 occurs on both
  sides (coefficient gamma + gamma' on the left, 1 on the right), so it needs the lower bound on the left
  and the upper bound on the right. The generic sentence "chosen so that the rational inequality implies
  the real one" covers this.
- **m9 (COSMETIC, l.388).** "No box with all sides below 2^{-5} needed splitting" is a fact about the run
  and is not needed for the proof. It belongs in "The run" paragraph, not "The computation".

## 4. What I checked and how

All of this was checked by hand, step by step. The numerical checks are floating point
(python3 -I -B) and are sanity checks only.

**Definitions.**
- I checked that x in C(c_k, tau_k) iff zeta_k(<x,u_{iota(k)}> - m_{iota(k)}) >= s_K, which gives
  c_{k+K} = -c_k and tau_{k+K} = s_K - zeta_k m.
- Each window (K consecutive residues of Z_{2K}) meets each residue mod K once.
- W_K = Delta - K chi = pi - (K-1) arcsin(s_K+t) - (K+1) arcsin(s_K-t), using 2K arcsin s_K = pi.
- The radius interpretations of Delta and chi (chi >= 0) are correct.
- Admissibility passes to smaller values, as claimed.

**Lemma lem:opposite-caps.**
- The identities beta_k + beta_{k+K} = A_{iota(k)} (A_i is even in m_i), delta_k = Delta(zeta_k m) and
  delta_{k+K} = -delta_k hold.
- Phi_j +/- Phi_{j+K} are correct (they use l_{j+K} = l_j), and max(a,b) = (a+b)/2 + |a-b|/2.
- Averaging uses that iota(j) and iota(j+1) each run over I.
- Sum A_i = pi + sum chi(m_i) <= pi + K chi(mu_0): chi is even and nondecreasing on [0, 1-s_K), since
  f(|s-t|) <= f(s+t).
- The |delta_{j+1} - delta_j| are K-periodic, and the telescoping bound gives 2|delta_a|.
- Delta is odd and increasing, so max |delta_a| = Delta(mu_0).
- The proof uses only W_K(mu_0) >= 0. The interval form of admissibility is what makes the
  "smaller values" remark valid.
- Float test: 16000 random instances for K = 3, 4, 5, 7, with mu at 0.999 of the largest admissible
  value, random iota, zeta and l (including some negative l_j). The minimum over instances of max Phi was
  +0.0565, and no instance failed.

**Lemma lem:caps.**
- The caps are well defined.
- Cap membership implies dist >= s_K.
- l_{j+K} = l_j.
- C_j and C_{j+K+1} have centres at angle pi - l_j and radii summing to pi - beta_j - beta_{j+K+1}.
- The two-cap meeting argument is correct, including the cases omega <= r and omega = pi.
- Sum l_j >= pi by the triangle inequality along c_0 -> ... -> c_K = -c_0.
- With k = j+K+1 we get k+K-1 = j in Z_{2K}, so the two meeting caps are the extreme caps of window k.
- Step 2 uses gamma, gamma' >= 0 and Cauchy-Schwarz with |x| = 1.
- Indices: the middle indices are k+1, ..., k+K-2, and the extreme index is k+K-1.

**Lemma lem:W.**
- (a) 2 sqrt K < K+1. The integral form of W_K is correct, as are the bound using f >= 1 and f
  increasing, and the equivalence f(y) <= (K+1)/(K-1) iff y^2 <= 4K/(K+1)^2. Float check: W_K >= 0 on
  [0, 2 sqrt K/(K+1) - s_K] for K = 3..39. The remark 4/5 - s_4 = 0.41732 is correct.
- (b) I re-derived the quadratic 16t^2 + 68 s t - 16(1-s^2) <= 0 and its positive root
  t* = (sqrt(64+225 s^2) - 17 s)/8 = 0.417591 (< 1 - s_4).
  - The monotonicity of W_4 (up, then down) gives min = min(W_4(0), W_4(3/5)).
  - The arcsin identities are valid at y = s_4 + 3/5 = 0.9827 and z = 3/5 - s_4 >= 0.
  - The lower bound is decreasing in s, so s_4 < 0.382684 may be used: it gives 0.07165 > 0.07.
  - Float values: W_4(3/5) = 0.0836, and min of W_4 on a grid of [0, 0.6] is 0 (at t = 0).
  - s_4 = 0.38268343 < 0.382684.

**Proposition prop:window.**
- c_k = zeta_k u_k and tau_k are in [s - m_bar, s + m_bar].
- m_bar < s_K/2 because cos/(1+cos) < 1/2. Then sin x <= x, and 3 pi (K+1) <= 8 K^{3/2}: true at
  K = 3 (37.70 <= 41.57), and the derivative 12 sqrt K - 3 pi > 0.
- q_{k+K} = -q_k and q is 2K-periodic, so |c_k - q_k| <= alpha on all of Z_{2K}.
- The sine identity holds: both sides are linear in (cos theta, sin theta) and agree on a basis.
- With phi = k pi/K, psi = (k+K-1) pi/K and theta = (k+i) pi/K, the coefficients gamma_i, gamma'_i are
  correct and positive for 1 <= i <= K-2.
- The K = 4 instances check out (verified at k = 0).
- g_i = sin((2i+1)pi/(2K)) / sin(pi/(2K)) by sum-to-product.
- min g_i = g = 3 - 4 s^2 = 1 + 2 cos(pi/K): sin is concave and symmetric on the interval, which needs
  K >= 3. For K = 3 the interval is a single point.
- Float check of these identities for K = 3..11.
- |nu| <= (1 + g_i) alpha.
- The final inequality reduces to (g_i - 1) s - (g_i + 1)(m_bar + alpha) >= 0, and (g-1)/(g+1) is
  increasing in g.
- The constants 1/6, (sqrt2 - 1) s_4 = 0.15851 and (5 - sqrt5)/20 = 0.13820 match the float values.
- The simplex corollary holds: the facet hyperplanes are the spanned hyperplanes.
- Float test (d = 3): 300 random configurations satisfying the hypotheses (random e1, e2, alpha and
  m_bar on the bound, random signs). A sphere sample always found a point with min dist >= s_4 - 1e-3,
  and no configuration failed.

**Sec 5.3 summary.**
- At the pencil the slack is (g_i - 1) s_4 = sqrt2 s_4 for i = 1, 2.
- The pencil satisfies (F), because three planes through a common line meet in the ball. So pencil
  points lie in the region to be certified, and WIN with its positive slack is what covers them. The
  continuity claim is plausible because the WIN inequality is continuous in (p^0, h) and
  max |m_i| is about 0 <= 3/5 there.

**App C.**
- Degenerate cases: rho = infinity, or 1 + |m|.
- |m_i| <= 1, and (F) holds for tetrahedra.
- Relabelling exists. Steps (i)-(iv) preserve |m_i| and |<u_i,u_j>|, and step (iv) fixes e_3, u_2, the
  offsets and the third coordinates.
- St is the inverse stereographic projection from (0,0,-1), and it is a bijection from the closed unit
  disc onto the closed upper hemisphere.
- The sign conventions give a_2 in [0,1] and b_3 in [0,1]. The coordinate order of D matches p.
- (O1): <u_1,u_2> = (1 - a_2^2)/(1 + a_2^2) >= 0. (O2) follows from |m_1| >= |m_2| and m_1 >= 0.
- r_i: the conformal factor 2/(1+a^2+b^2) is correct (float check of the Jacobian singular values,
  error 1.5e-10). The segment lies in the projected rectangle, and r_1 = 0.
- DOM, ORD and INF each show strict failure at every point of the closed box:
  - DOM: min a^2 + min b^2 > 1.
  - ORD: |<u,v>| moves by at most r_i + r_j for unit vectors with |u^0| = 1, and (1 - a^2)/(1 + a^2) is
    decreasing with abar <= 1. The m-comparisons are strict.
  - INF: the duality argument with |y| <= 1.
- WIT: the reverse triangle inequality.
- WIN: with k in Z_8, j in {k+1, k+2} and extreme index k+3, the indices match (caps-G) for K = 4.
  - From tau_k >= tau_k^0 - h_k, tau_j <= tau_j^0 + h_j and
    |c - c^0| <= r_{iota(.)}, the box inequality implies (caps-G) at every p in Q.
  - Accounting: the left side loses r_j, gamma r_k and gamma' r_{k+3}; the right side carries +r_j.
  - max_Q |m_i| <= 3/5, which is admissible by lem:W(b), so max |m_i| is admissible by monotonicity.
  - Lemma lem:caps applies with I = {1,2,3,4}, d = 3, K = 4 and |u_i| = 1.
  - Float test: 23760 random points in small random boxes, for random labellings and gamma, gamma' with
    the WIN inequality satisfied at the centre. No violation of (caps-G) or of |u_i - u_i^0| <= r_i.
- Rounding: every irrational quantity sits on the side where an upper bound (norms, r_i, |x|) or the
  appropriate bound for s_4 is safe.
- Run arithmetic: DOM + ORD + INF + WIT + WIN = 13,533,308, and 27,066,615 - 13,533,308 = 13,533,307
  splits, so there is one more leaf than splits, consistent. vol D = 64.
- Conclusion: a point p in the domain lies in some closed leaf. That leaf cannot be DOM, ORD or INF, so
  it is WIT or WIN.

**Not checked.** The certificate code and logs, Corollary cor:simplex, Remark rem:square, the figure,
and the intro lines 46-50. For the intro I only checked the arithmetic: 1 - 1/d >= 2/d for d >= 3, and
2/d > pi/(2(d+1)).

The float scripts are in scratchpad/p5chk/ (num.py, rnd.py, win.py).
