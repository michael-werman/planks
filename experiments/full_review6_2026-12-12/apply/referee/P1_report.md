# Referee report: P1_sigma.txt (sigma_d renormalisation)

## 1. Verdict: ACCEPT WITH FIXES

I found no FATAL issue and no ERROR. Every sigma_d bound in the excerpt matches the new normalisation
sigma_d = lim p_d(n)/C(n,d) = sup_{n>d} d! p_d(n)/n^d <= 1. All the fixes below are FIXABLE or COSMETIC.

## 2. Item-by-item

### Prop. prop:B-blowup(c) and its proof (taking (b) as given): CORRECT
- liminf >= S: (b) applies to the seed (m, p_d(m)) because m > d >= d. Taking the sup over m gives
  liminf_n d! p_d(n)/n^d >= S.
- limsup <= S holds trivially, since each term with n > d is <= S.
- S <= 1: p_d(n) <= C(n,d) <= n^d/d!.
- Converting to C(n,d): n^d/(d! C(n,d)) = prod_{i<d} (1-i/n)^{-1} -> 1. Correct.
- Comment (COSMETIC): sigma_d is NOT sup_n p_d(n)/C(n,d). That sup is 1, attained at n = d+1. The text never
  claims it is, but a reader may assume it. One clause ("note sigma_d < sup p_d(n)/C(n,d) = 1 in general")
  would prevent this.
- (a) checked: d(n-d)+1-n = (d-1)(n-d-1). Brute force (floating point is not involved; integer search)
  gives p_2(3..7) = 3, 6, 9, 13, 17 and p_3(4) = 4, p_3(5) = 9. These agree with (a), with p_d(d+1) = d+1,
  with Fig. 2 (p_2(4) = 6) and with the sin(pi/18) remark (p_2(5) = 9).

### Lemma lem:B-seed (sigma_2 >= 7/9): CORRECT
I checked this with exact integer arithmetic (python3 -I -B):
- A_56 has 12 distinct elements in [0,56). Its pairwise sums cover all of Z_56.
- The first block (0+b, 1+b) has exactly 20 distinct residues. The only repeat is 44.
- The table has 36 entries, as stated. Every entry has a < b, a, b in A_56 and r = (a+b) mod 56. The 36
  values of r are distinct, disjoint from the first block, and are exactly the 36 remaining residues.
- 2*56/144 = 7/9. Since 12 > 2, part (c) applies.
- COSMETIC: "the table lists, for each such a, the pairs b -> r" reads as if it lists ALL pairs, but it is a
  selection (for example 12+32 = 44 is omitted). Say "a pair b -> r for each remaining residue".
- MINOR: "Haanpaa also shows p_2(12) = 56 [Table 1]" and "[Table 4]" are citations I could not check (no web
  search). Mark them `TODO verify ref` unless the authors have checked them. The proof does not depend on
  them.

### Prop. prop:B-random, Steps 1-3: CORRECT (with one FIXABLE presentation point)
- Step 1:
  - log 55 = 4.007 > 4, so delta < 1/4 and 1+2 delta <= 3/2.
  - N = 1 satisfies (H1).
  - For N >= 2, (H1) gives mu >= log 4 > 1, so N < C(n0,d). Therefore a largest N exists.
  - C(n0,d) <= n0^d/d! <= (e n0/d)^d.
- Step 2(i):
  - mu = (1+1/N) C/(N+1) < (1+2 delta)(1+1/N) log(2N+2), with 2N+2 <= 4N for N >= 1.
  - Then log N <= d log(e n0/d).
  - With n0 <= d^3 (log d)^3 + 1, the expansion of log(e n0/d) is right.
- Step 2(ii): (n0/d)^d <= C(n0,d), and d^{2d} <= (n0/d)^d. The chain n0^2 <= ... <= C/mu = N is right
  "for large d".
- Step 2(iii):
  - N >= n0^2 gives 1+1/N <= 1+d^{-6}.
  - The error terms are 2/log d, (3 log log d + 1)/(2 log d), log4/(d log d), d^{-6} and d^2/(2n0). All are
    O(log log d / log d), so the stated rate is right.
  - mu d^2/delta <= (2+o(1)) d^3 (log d)^2 << n0. Correct.
- Step 3:
  - prod (1-i/n0) >= 1 - d(d-1)/(2n0) by the Weierstrass product inequality.
  - d! N/n0^d = (C d!/n0^d)/mu. Correct.
  - The final bound is one-sided: it is a lower bound on sigma_d, so the o(1) only needs a lower bound. Fine.
- FIXABLE (presentation): "Let d >= 55" is only the threshold for delta <= 1/4. (H2) actually FAILS at d = 55.
  Floating-point exploration solved for the maximal N in logs. The ratio mu d^2 / (delta (n0-d+1)) is:

  | d    | ratio  |
  |------|--------|
  | 55   | 1.215  |
  | 100  | 0.994  |
  | 1000 | 0.557  |
  | 1e6  | 0.219  |

  (H3) holds throughout. The proof says "for large d", so it is not wrong. Still, a reader may take 55 as the
  range of validity. Write "for d >= d_0 (d_0 large; d >= 55 ensures delta <= 1/4)".
- Numerical sanity (floating point): mu/(d log d) is 4.87 at d = 55, 3.03 at d = 1e6 and 2.26 at d = 1e30.
  This approaches 2 very slowly, consistent with the O(log log d / log d) rate. The bound
  sigma_d * 2 d log d is about 0.41 at d = 55, 0.66 at 1e6 and 0.88 at 1e30, increasing toward 1.

### Proof of Main Theorem (b): CORRECT
- C(n,d) lambda <= (pi/2) C(n,d)/p_d(n) follows from the Construction Theorem and sin x <= x.
  C/p_d -> 1/sigma_d needs sigma_d > 0. That is supplied by bullet 1, and also follows directly from the sup
  formula.
- Bullet 1: p_d(d+1) = d+1, because n <= p <= C(d+1,d) = d+1. So sigma_d >= d!(d+1)^{1-d}. Exact values are
  d = 2: 2/3, d = 3: 3/8, d = 4: 24/125. pi/(2 sigma_d) equals pi (d+1)^{d-1}/(2 d!), checked numerically for
  d = 2..7.
- Bullet 2: 9 pi/14 = 2.0196, so "approx 2.02" is right. It beats the all-d bound 3 pi/4 = 2.356.
- Bullet 3: 1/sigma_d <= 2 d log d/(1+o(1)) = (2+o(1)) d log d. So pi/(2 sigma_d) <= (pi+o(1)) d log d. Correct.

### Bounds after the Main Theorem (Sec. 1, lines 93-95): CORRECT
- All three bounds agree with the proof above and with the new normalisation.
- "If sigma_d = 1 and Conjecture conj:asymp holds, then lim = pi/2": conj:asymp is not in the excerpt, so I
  cannot check this. It is consistent provided the conjecture gives liminf C(n,d) lambda_d(n) >= pi/2.
- Note: d! p_d(n)/n^d < 1 for every n > d, so sigma_d = 1 is never attained at a finite n. It would need
  p_d(n)/C(n,d) -> 1. Whether sigma_2 < 1 is already known from the literature I cannot say without a lookup
  (TODO verify). If it is known, the sentence is vacuous for d = 2 and should say so.

### Remark "Origin of the factor 2": CORRECT as a heuristic; FIXABLE wording
- The arithmetic is right. (H2) gives n0 >~ mu d^2/delta >= d^3 log(n0/d)/delta. Hence log(n0/d) >=
  (2+o(1)) log d, and mu >~ (2+o(1)) d log d.
- "Loss in the seeds" is slightly too strong. It is a loss in this random seed construction (Suen + (H2)). The
  true sigma_d may be larger.
- Suggestion: add why the alternative would be factor 1. The product factor prod(1-i/n0) alone forces
  n0 >> d^2. Without (H2), n0 = d^{2+o(1)} would give mu ~ d log d, hence pi/2. That makes "comes from (H2)"
  a checked claim rather than an assertion.

### Theorem thm:flats(c) and its proof: CORRECT, modulo definitions not in the excerpt
- Upper bound:
  - For Omega = B^d, R_{d-1}(B^d) = 1 (take o = 0), so the result reduces to the Construction Theorem.
    Consistent.
  - The gap pi/N of -sum theta_k is right.
  - "Take the infimum over o, E" is valid because lambda <= R_{o,E}(Omega) sin(...) holds for every o, E.
  - p_d(n)/C(n,d) -> sigma_d > 0: the citation to (c) is right.
- GAP (FIXABLE, minor): "lambda <= lim_{s->0} rho(Psi(P_s)) = r0 lim ..." presupposes that the limit exists.
  Either cite the part of lem:B-lemma2-flats(iv) that gives existence, or write limsup throughout (the
  inequality chain still works).
- Unverifiable here: o, E, r0, V, Psi, Omega' and the identities r0 R_{E0}(Omega') = R_{o,E}(Omega) and
  B^d ⊆ Omega' are "as above" (proof of (b) is not included), as is Lemma lem:B-lemma2-flats(iii),(iv).
  The proof also needs Psi to be injective so that |Psi(P_s)| = n. Presumably Psi is a similarity; this
  should be stated or visible in the definition.
- Lower bound:
  - Each x in Omega is within rho of some spanned hyperplane, so slabs of width 2 rho cover Omega.
  - Bang gives W <= sum of widths = 2 rho |H_P| <= 2 rho C(n,d).
  - Hypotheses: Omega is a convex body, covered by planks. These match how the theorem is used.
  - "rho > 0" is not needed but is harmless.
  - The n = d case is fine.
- Sentence after the proof of (b): NOT PRESENT in the excerpt (it starts at the proof of (c)). Not checked.

### sigma_d consistency across the excerpt: CONSISTENT
- Places checked:
  - l.57-58, l.72-74, l.93-95
  - prop:B-blowup(b) (which keeps the un-normalised liminf p_d/n^d, and is used correctly with d! in (c))
  - lem:B-seed
  - prop:B-random statement and Step 3
  - Main Theorem (b) proof bullets
  - Remark
  - thm:flats(c) statement and proof
- The TODO comment (l.76-78) "liminf n^d lambda >= d!(1+q_d)" is also consistent, since n^d ~ d! C(n,d).
- No leftover factor of d! from the old normalisation remains anywhere.

## 3. Minor issues
1. COSMETIC: thmK and thmM are used (l.62, l.82) but macros.tex defines only thmA and thmB. Check the main
   preamble defines them, or the file will not compile.
2. COSMETIC: in prop:B-blowup(b), n0 >= d is allowed, but a seed with n0 = d forces N0 = 1. Harmless, but
   (c) and l.74 use n0 > d. Stating (b) with n0 > d would be uniform.
3. COSMETIC: l.74 "If n0 > d, then p_d(n0) >= N0, so sigma_d >= d! N0/n0^d". Add "by Prop. (c)" at that point
   for the forward reference.
4. MINOR: cite key Bang50 vs [Bang]. Confirm the year and venue of Bang's plank paper(s) (TODO verify ref;
   not checked from memory).
5. MINOR: the "Construction Theorem" and "Main Theorem" names depend on the thmK/thmM definitions (see 1).

## 4. What I checked and how
- Read the whole excerpt (l.1-302) and macros.tex.
- Exact integer script (python3 -I -B) for the full seed table: membership, a < b, residues, the counts
  20 + 36, distinctness, disjointness and coverage. Fraction arithmetic for 7/9 and for d!(d+1)^{1-d},
  d = 2..7.
- Brute force of p_2(n), n = 3..7, and p_3(4), p_3(5), to sanity-check (a), the figures and the
  p_d(d+1) = d+1 bullet.
- FLOATING-POINT exploration of the prop:B-random parameters for d in {55, 1e2, 1e3, 1e4, 1e5, 1e6, 1e8,
  1e12, 1e30}: largest N by fixed-point iteration in logs, (H2) ratio, (H3), mu/(d log d), and the resulting
  sigma lower bound.
- Hand verification of each inequality in Steps 1-3: C(n,k) >= (n/k)^k, d! >= (d/e)^d, the Weierstrass
  product inequality, and the bookkeeping of each o(1) term.
- Hand verification of the logic in prop:B-blowup(c), in Main Theorem (b) and its bullets, and in the
  thm:flats(c) lower and upper bounds, including the infimum, the limit and the hypotheses of Bang's theorem.
- Not checked: prop:B-blowup(b) (appendix), lem:B-random (appendix, taken as given), lem:B-moment,
  lem:B-lemma2-flats, the objects "as above" in thm:flats, conj:asymp, and all external references.
