# Referee report: P3_sec43.txt (Section 4.3, near-central barrier, plus Section 1 excerpts)

## 1. Verdict

**ACCEPT WITH (COSMETIC) FIXES.** I found no FATAL error and no real gap in the mathematics. Every
statement in Section 4.3 follows from the earlier steps, given [GKP, Cor. 1.15] as instructed. The
numerical claims in rem:square are right. One of them is in fact tight: see M6. The items below are
wording, LaTeX and cross-reference points.

## 2. Per-item verdicts

| Item | Verdict | Notes |
|---|---|---|
| Lemma c3:width (i) | CORRECT | see 3.1 |
| Lemma c3:width (ii), mean value form | CORRECT | see 3.1 |
| Prop. prop:nearcentral | CORRECT (given GKP Cor. 1.15) | see 3.2 |
| Barrier Theorem (a) | CORRECT | see 3.3 |
| Barrier Theorem (b), Steps 1-4 | CORRECT | M1 (ε_i>0 used implicitly) |
| Consequence 1 (o(√n_i) far points) | CORRECT | |
| Consequence 2 (limsup δ_i ≤ δ) | CORRECT | |
| Cor. cor:barrier | CORRECT | see 3.5 |
| Rem. rem:barrier-contra (statement and proof) | CORRECT | M2, M3 |
| Rem. rem:square | CORRECT | M6 (tight for the Proposition) |
| Section 1 excerpt (lines 13-74) | CORRECT as far as checkable | M4, M5, M7 |

## 3. What I checked, and how

### 3.1 Lemma c3:width
- For μ ≥ 0 and ε < 1 we have μ-ε ≥ -ε > -1, so w_ε is well defined on [0,∞).
- On [0,1-ε], min(1, μ±ε) = μ±ε. On [0,1-ε) the derivative
  (1-(μ+ε)²)^{-1/2} - (1-(μ-ε)²)^{-1/2} exists, since |μ-ε| ≤ μ+ε < 1. It is ≥ 0. With continuity
  on the closed interval, w_ε is nondecreasing there.
- On [1-ε,∞), min(1, μ+ε) = 1, so w_ε = arccos(min(1, μ-ε)), which is nonincreasing. The two pieces
  agree at μ = 1-ε.
- The endpoint values hold: w(0) = π - 2arccos ε = 2arcsin ε, and w(1-ε) = arccos(1-2ε) = 2arcsin √ε.
- (ii): [μ-ε, μ+ε] ⊂ (-1,1) holds because μ < 1-ε. The MVT gives y in the open interval, so |y-μ| < ε.
- The case ε = 0 is harmless: w_0 ≡ 0.
- Numerical check (mpmath, 40 digits, floating point):
  - monotonicity on a grid of μ ∈ [0,2] for ε ∈ {0, 1e-3, 0.1, 0.5, 0.9, 0.999}: 0 violations;
  - the endpoint identities hold to 1e-40;
  - (ii) on 20000 random (ε, μ): 0 failures.

### 3.2 Prop. prop:nearcentral
- ε > 0 holds because finitely many hyperplanes meet S^{d-1} in a nowhere dense set (this needs
  d ≥ 2, which is assumed).
- A slab with m-ε ≥ 1 meets the sphere in at most {u}. The remaining slabs are finitely many closed
  sets covering a dense set, so they cover S^{d-1}.
- For each remaining slab, m-ε ∈ (-1,1) and {m-ε ≤ cos θ ≤ min(1, m+ε)} gives exactly φ_±. Also
  φ_- < φ_+, since ε > 0 and m-ε < 1.
- The geodesic-neighbourhood identification is right because 0 ≤ φ_- = φ_0 - r and
  φ_0 + r = φ_+ < π.
- The d = 2 argument is right: total arc length ≥ 2π means total width ≥ π. A cap (φ_- = 0) is two
  abutting arcs. φ_+ = π cannot occur.
- The discarded slabs only add nonnegative terms.
- Floating-point random test (d = 2 and d = 3, random hyperplanes at mixed distances, ε taken as the
  sampled covering radius of the sphere): no violations. The smallest value of sum - π was +0.077 for d = 2 (3000 trials) and +0.188 for
  d = 3 (1500 trials).
- Sanity check: the regular pencil gives equality (2k arcsin sin(π/2k) = π). So does the square of
  rem:square (M6).

### 3.3 Barrier Theorem (a)
- Subsequence with ε_i → ε_* = liminf. If ε_* ≥ 1 (or = ∞), the claim is trivial.
- Once ε_i + δ_i < 1, each of the ≤ K terms is ≤ w_i(δ_i), by monotonicity on [0,1-ε_i].
- The bracket converges to 2arcsin ε_*, by continuity of arccos at -ε_* and at ε_*, both in (-1,1).
- arcsin is increasing and π/(2K) ≤ π/2, so ε_* ≥ sin(π/(2K)).
- The case "P_i has no spanned hyperplane" gives ρ = ∞ and is trivially fine.

### 3.4 Barrier Theorem (b) and the two consequences
- Step 1:
  - K_i ≥ (n_i/d)^d holds for n ≥ d. I checked it exactly for d ≤ 8, n < 200.
  - It gives ε_i ≤ (C_*+1)/K_i → 0, so eventually ε_i < 1-δ and the sum (c3:barrier-sum) applies.
- Step 2: near hyperplanes number ≤ K_i, and each is ≤ w_i(δ) since δ ≤ 1-ε_i. Far hyperplanes are
  each ≤ 2arcsin √ε_i by Lemma (i).
- Step 3: 2arcsin y ≤ πy holds by convexity (checked on a grid). Also
  √ε_i ≤ √(C_*+1)·d^{d/2}·n_i^{-d/2}, so the far term is O(h_i n_i^{-d/2}) → 0.
- Step 4:
  - Lemma (ii) needs ε_i > 0. That is true (ρ > 0 always) but it is not said here; see M1.
  - y_i → δ, so the lower bound → (π/2)√(1-δ²).
  - C_* is the limit along the subsequence, so the conclusion is about the liminf of the full sequence.
- Consequence 1: a hyperplane at distance > δ contains only points of norm > δ. Choosing one spanning
  d-subset per hyperplane is injective, so the count is ≤ C(k_i, d) ≤ k_i^d/d! = o(n_i^{d/2}).
- Consequence 2: for δ' ∈ (δ,1), eventually there are 0 hyperplanes farther than δ', so (b) applies
  with δ'. Then let δ' ↓ δ; continuity of √(1-x²) finishes it. This needs δ < 1, which is part of
  (b)'s standing assumptions.

### 3.5 Cor. cor:barrier
- η ∈ (0, 1-c_0) is nonempty because c_0 < 1.
- ε_i < c_0/2 gives both ε_i < 1-η and 1-c_0 < 1-ε_i, so Lemma (i) applies at η and at 1-c_0, and
  Lemma (ii) applies at 1-c_0.
- The bounds 1-3c_0/2 < y_i < 1-c_0/2 and -(1-c_0/2) < 1-3c_0/2 (⇔ c_0 < 1) are right. So
  1-y_i² > 1-(1-c_0/2)² > 0.
- The middle term is ≤ const·h_i'/K_i ≤ const·d^d·h_i'/n_i^d → 0, and the last term → 0 as in Step 3.
- The Step 4 argument with η, then η ↓ 0, gives π/2.

### 3.6 Rem. rem:barrier-contra
Quantifiers:
- δ_0, c and n_1 depend only on (d, ε_0).
- The negation of "δ_0 = 1/j works" is: there is an n_j > d and a P_j satisfying (c3:contra-hyp)
  with all spanned hyperplanes within 1/j. This is right.
- The negation of "(c, n_1) = (1/j, j) works" gives n_j ≥ j, n_j > d, and fewer than n_j^{d/2}/j far
  hyperplanes. That is o(n_j^{d/2}) along a sequence with n_j → ∞. This is right.

Use of the Barrier Theorem:
- Dichotomy: either some value n recurs infinitely often, and (a) applies along that subsequence
  (fixed n > d, δ_j = 1/j → 0), or n_j → ∞.
- In the case n_j → ∞, the proof uses (b) with δ = 0 *in its Consequence-2 form*. Plain (b) with
  δ = 0 would need o(n^{d/2}) non-central hyperplanes, which is not available. The proof correctly
  invokes the consequence ("in its form for spanned hyperplanes within δ_j = 1/j").
- The "many" part uses (b) with δ = δ_0. Here δ_0 ∈ (0,1) holds because √(1-δ_0²) > 1-ε_0 > 0.
- The choice of δ_0 is legitimate because any smaller δ_0 still works for the "one hyperplane" claim.

The inequality K sin(π/(2K)) < π/2:
- It is used in the right direction: hypothesis ⇒ Kρ < (1-ε_0)π/2, which contradicts the liminf lower
  bounds of (b).
- In case (a) the contradiction is instead with ρ(P_j) ≤ (1-ε_0) sin(π/2K) < sin(π/2K). That is
  correct and needs only ε_0 > 0.
- I checked that K sin(π/2K) is increasing and < π/2 for K = 1..499.

The "at least c n^{d/2}" part is proved.

The final sentence is correct: (1-2ε_0)/(1-ε_0) < 1 and K sin(π/2K) ↑ π/2, so the threshold for
"large n" depends on (d, ε_0). See M3.

### 3.7 Rem. rem:square (python3 -I -B, mpmath 40 digits)
- h = 0.2527247325622117810...: h < 0.2528 holds.
- sin(π/12) = (√6-√2)/4 = 0.2588190451025...: 0.2588 < sin(π/12) holds.
- (4 + (2+√2)²)h² = (10+4√2)h² = 1 exactly.
- The D4 reduction to 0 ≤ x2 ≤ x1 is right. "Farther than h from both" ⇒ x2 > 2h and
  x1 > x2 + √2 h ⇒ |x|² > 1. Right.
- Distances from (0,1): h, h, 1-h, 1+h, 1/√2, 1/√2. Their minimum is h. Right.
- A floating-point grid over the disc (3001² points plus 4e5 boundary points) gives a covering radius
  of 0.25272473256221 = h.
- 23/135 = 0.17037... > 0.170. Also > 1/6 (Bang), which is consistent. I cannot verify the Main
  Theorem (a) value itself.

## 4. Minor issues

- **M1 (COSMETIC), Barrier proof Step 4 and Cor. proof:**
  - Problem: Lemma c3:width (ii) requires ε_i > 0. This holds, since ρ(P) > 0 always (or by the first
    line of the proof of prop:nearcentral), but it is not stated.
  - Fix: add "(note ε_i > 0, as finitely many hyperplanes do not cover B^d)" in Step 1.
- **M2 (COSMETIC), rem:barrier-contra proof, "If n_j = n for infinitely many j":**
  - Problem: n is already bound in the statement of the remark.
  - Fix: write "If some value m > d occurs as n_j for infinitely many j ... with K = binom(m,d)", and
    "Otherwise every value occurs finitely often, so n_j → ∞".
- **M3 (COSMETIC), rem:barrier-contra, last sentence:**
  - Problem: for ε_0 ≥ 1/2 the condition Kρ ≤ (1-2ε_0)π/2 can never hold, so the sentence is
    vacuous.
  - Fix: say "for ε_0 < 1/2", or phrase it as "K ρ(P) ≤ (1-ε_1)π/2 implies (c3:contra-hyp) with
    ε_0 = ε_1/2 for n ≥ n_2(d, ε_1)".
- **M4 (COSMETIC), Section 1, lines 70-71:**
  - Problem: "near-central sequences cannot beat the bound" holds only in the liminf sense (a single
    member of a near-central sequence can be below the bound). Also, "near-central" does not say
    whether n is fixed (for (a)) or n_i → ∞ (for (b)).
  - Fix: add "in the limit", and say "with n_i = d+1" or "with n_i → ∞" respectively.
- **M5 (NOT CHECKABLE HERE), Section 1, line 73:**
  - Problem: the claim that the near-central clusters give limsup ≤ π/(2σ_d) is consistent with the
    Barrier Theorem only if σ_d ≤ 1. Main Theorem (b) and σ_d are not in this excerpt.
  - Fix: cross-check against that section.
  - The same applies to "≥ λ_d(d+1), the last by Main Theorem (c)" (line 50) and "Main Theorem (a)
    gives λ_2(4) ≥ 23/135" (rem:square).
  - The simplex distances themselves (1-1/d and 2/d, with 1-1/d ≥ 2/d for d ≥ 3, equality at d = 3,
    and 2/d > π/(2(d+1)) > sin) are correct.
- **M6 (OPTIONAL remark), rem:square:**
  - Observation: the square is an equality case of prop:nearcentral. With ε = h and distances
    {0,0,h,h,h,h}, the sum is 4w_h(h) + 2w_h(0) = π. Equivalently, arcsin 2h + arcsin h = π/4 exactly
    (checked to 1e-40).
  - Consequence: ρ = h is attained not only at (0,1) but also at ((2+√2)h, 2h), the corner of the
    proof's region, which lies on the unit circle.
  - This is consistent with the proof ("with equality at (0,1)" is not claimed to be unique). It may
    be worth stating, since it shows the Proposition is sharp for a non-near-central configuration.
- **M7 (COSMETIC/LaTeX):**
  - Problem: the environments `thmNC` and `conjecture` are not defined in macros.tex.
  - Fix: make sure main.tex defines them.
- **M8 (REFERENCES):** I did not verify the cited numbering ([GKP, Def. 1.14 and Cor. 1.15],
  [JP, Theorem 1], [Tarski, Theorem A]); I was told not to web-search. Per the project rules these
  should be checked against the sources or marked `TODO verify ref`.
- **M9 (COSMETIC), Lemma (i) proof:** the derivative at the endpoint μ = 0 is one-sided. The argument
  only needs continuity on [0,1-ε] and a derivative ≥ 0 on (0,1-ε). Fine as written.

## 5. Scripts

All in /tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/p3chk/ (floating
point or mpmath; nothing here is a certificate):
- chk1.py: Lemma, inequalities, square, simplex.
- chk2.py: random tests of the Proposition.
- The grid check of the square was run inline.
