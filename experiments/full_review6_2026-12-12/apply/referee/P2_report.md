# Referee report: Sections 4.1–4.2 (P2_sec41_42.txt)

## 1. Verdict: ACCEPT WITH FIXES (wording only)

I found no FATAL issue and no mathematical gap. Every lemma, the proposition and the corollary are correct as written.
The fixes below are wording, citations and two overstatements in the Section 1 summary.

## Per-item verdicts

| Item | Verdict | Notes |
|---|---|---|
| Lemma lem:bang | CORRECT | Flip identity checked exactly (Fractions, 200 random cases). Quantifiers and the limit ε'↓ε are fine. |
| Lemma lem:tilt | CORRECT | Bang is applied to the k ≥ 1 independent F, with repetition; dependent F give cos ψ_F = 0. ε > 0 follows. |
| Lemma lem:localisation | CORRECT | (i): y'−c_H ⊥ u, so CS against v−⟨u,v⟩u gives a bound of s_H; |t(y)−t(y')| ≤ dist. (ii): dependent case uses |t_p| ≤ |p| ≤ 1. |
| Lemma lem:incidences | CORRECT | The q-identity, 1/(1−q) = 1+θ, the binomial identities and q ∈ (0,1) are checked exactly for d ≤ 7 and n ≤ d+39. The proof uses only Localisation (ii), so it holds for every v. Dependent F are handled correctly. |
| Lemma lem:two-caps | CORRECT | Claim: R > (j−1)ε, R < 1, Q ⊂ B^d, max t on Q = 2R−1, the contradiction and the Bang count are all fine. The −v step is correct: s_H is unchanged; t, t̄, τ_H, Δ_H change sign; L_H ↔ U_H; and the claim holds for every v. Convexity, the pointwise bound and the integral tiling are correct. Ξ(1) > (1−ε²−2ε³)/(6ε) was checked exactly for all rational ε = a/b < 1 with b < 200. |
| Lemma lem:second-moment | CORRECT | The ε ≥ 1 case is fine (see minor issue m2). Cauchy–Schwarz runs over all K sets with cos ψ_F ≥ 0 and Σ cos ψ_F ≥ 1/ε > 0, so squaring is legitimate. Dependent F contribute s_F = 1 and cos ψ_F = 0, consistently. The injection H ↦ F_H plus nonnegative terms gives the second inequality. Dividing by (2+θ)/ε > 0 gives (eq:second-moment). |
| Prop prop:alld | CORRECT | All numbers were verified exactly (below). |
| Cor cor:bang-large-n | CORRECT | g, 1/g = 6(2+1/(d−1)), c_K, A_K ≥ 1/2 for K ≥ 4, x_K < 2 and the limit are all correct. κ_2 = (1+√1297)/36 and κ_∞ = (1+√577)/24 are correct. |

## 2. Issues

No FATAL issues.

**F1 (FIXABLE, Section 1, lines 168–188 excerpt, "Corollary ... improves it to a constant κ_d > 1 for large n").**
- The corollary proves only a liminf. Moreover x_K < κ_d for every K, since c_K < g, so "Kλ_d(n) ≥ κ_d for large n" is not proved.
- The phrase "κ_d > 1" also does not show that this is an improvement over 46/45. It is one: κ_d ≥ κ_2 ≈ 1.02816 > 46/45 ≈ 1.02222, but the paper never says so. The corollary only gives κ_2 > 1+1/36, which implies it.
- Fix: write "improves it asymptotically: liminf_n K λ_d(n) ≥ κ_d, where κ_d ≥ κ_2 > 1+1/36".

**F2 (FIXABLE, Section 1, "for n>d we know that λ_d(n) is attained only for (d,n)=(2,3)").**
- As written, this asserts that λ_d(n) is *not* attained in every other case. That is a strong claim, and nothing in this excerpt proves it. For example, for (3,4), where λ_3(4) = sin(π/8) is known, it would need proof.
- The intended meaning is presumably "(2,3) is the only case with n > d in which we know λ_d(n) to be attained".
- Fix: reword, or cite where non-attainment is proved.

**F3 (COSMETIC/process, Lemma lem:bang proof).**
- The citation `\cite[Lemma~2.5 of arXiv:2203.05540v2]{Verreault}` was not verified: I had no web access, as instructed. Per CLAUDE.md rule 3 it should be checked or marked `TODO verify ref`.
- The optional argument renders as "[Verreault, Lemma 2.5 of arXiv:...]", which reads oddly.

**F4 (COSMETIC, Prop prop:alld proof, last sentence).** "Also checked in exact arithmetic (Section sec:comp)" was not checkable from this excerpt. My own exact check is below.

## Minor issues

- **m1 (Section 4.2 preamble, "All rest on the following lemma").** This is inaccurate. The second inequality of (c3:chain) (the injection) and the last one (eq:sm-tilt) do not use Localisation. Suggest "The first and third rest on ...".
- **m2 (Lemma lem:second-moment proof, ε ≥ 1 case, "since Kε ≥ 1").** No source is cited. It follows from Lemma lem:tilt, since 1/ε ≤ Σ_F cos ψ_F ≤ K, or from Lemma lem:bang with k ≤ K. Add the reference.
- **m3 (Lemma lem:two-caps, claim, "R<1 since t̄ ≤ 1 and a,ε>0").** ε > 0 is a property of P from Lemma lem:tilt and should be cited there. The lemma itself is stated "for every v", not for the tilt v, so the reader may not see where ε > 0 comes from. The same applies to dividing by ε in "N_a ≥ R/ε".
- **m4 (Lemma lem:bang statement).** "in particular ε ≥ 1/k" implicitly uses that ε·max ≥ 1 forces ε > 0. Harmless.
- **m5 (Cor proof).** The strict step "(1−ε²−2ε³)/(6(2+θ)) > c_K" uses both A_K := 1−4K⁻²−16K⁻³ > 0 and 1/(6(2+θ)) > g. The text says only "≥ 1/2". One more clause would make it explicit that A_K ≥ 1/2 is what makes the product comparison valid.
- **m6 (Lemma lem:second-moment).** The statement repeats the standing hypotheses and the definitions of K and θ. This is redundant but harmless.
- **m7 (Prop prop:alld).** The margin is thin but genuine: 91/2070 against 92/2070. The cruder bound used is correct. The exact infimum of the right side over ε ≤ 46/135 and θ < 1 is ≥ 1980043/44286750 ≈ 0.04471, against 91/2070 ≈ 0.04396.

## Sign conventions (checked)

- **Sign of (u_H, m_H).** cos ψ_H, s_H, τ_H = m_H⟨u_H, v⟩, c_H = m_H u_H, L_H and U_H are all invariant under (u_H, m_H) → (−u_H, −m_H). The floating-point test randomised these signs.
- **v → −v.** The following are invariant: ψ_H, s_H, cos ψ_F and (eq:tilt). The following change sign: t, t̄, τ_H, τ_F, Δ_H and Δ_F. So L_H ↔ U_H, and Q moves from the bottom cap to the top cap.
- **Where the −v step is used.** Lemma lem:two-caps applies its claim to −v. This is legitimate because the claim and Localisation hold for every unit v, and P and ε do not depend on v.

## Exact arithmetic (python3 -I -B, fractions.Fraction; script p2chk/exact.py)

- 46/(45·3) = 46/135 < 0.342.
- 0.342² = 29241/250000 < 0.117, and 2·0.342³ = 5000211/62500000 < 0.081. Their sum is < 0.2.
- 0.8/18 = 2/45.
- 46/45 − 45/46 = 91/2070 < 2/45, since 91·45 = 4095 < 4140.
- θ < 1/(d−1) ≤ 1.
- g(2) = 1/18, and 6(2 + 1/(d−1)) = 1/g. Also g < 1/12.
- A_4 = 1/2, and A_K ≥ 1/2 for K ≥ 4.
- κ_2 = 1.0281635…, with 1297 > 36², and κ_∞ = 1.0425343…, with 577 > 24². The residuals of x − 1/x = g are ~1e−30.
- So the Section 1 table values κ_2 ≈ 1.028 and κ_d ↑ 1.043 (c1_intro.tex line 244) are correct.

## 3. What was checked and how

- **Bang's lemma.** Algebra of f under a flip, done by hand and exactly in p2chk/flip.py. The logic that x lies outside the slabs, so |x| > 1, and the bound by the maximum.
- **Tilt lemma.** Its use of Bang, and that coverage by H_P is the definition of ρ.
- **Localisation.** Every line, by hand. In floating point, random y, v, P in d = 2, 3, including dependent F (forced collinear triples). The maximum violation was ≤ 0.
- **Incidences.** Every identity, exactly. The inequality in floating point for random v, including dependent F. Worst slack was −0.036, which is a pass.
- **Two balls.**
  - Every inequality of the claim, by hand.
  - The claim and the lemma in floating point in d = 2, with v, −v and random v, and ε estimated by a grid plus local search. All passed.
  - The integral identity, the J bounds and the final inequality, by hand and exactly over a grid of rational ε.
  - Midpoint convexity of Ξ, exactly.
- **Second moments.**
  - Cauchy–Schwarz and the treatment of dependent F, by hand.
  - The full chain and (eq:second-moment) in floating point in d = 2, with the tilt v found by an angular sweep. All passed.
- **Proposition and corollary.** All arithmetic exactly. Monotonicity of x − 1/x and of κ in g, by hand.
- **Floating point.** All floating-point results (p2chk/num.py) are exploratory sanity checks only, not certificates. Random sets are far from extremal, so these tests are weak evidence. The hand and exact checks are what the verdict rests on.

Scripts are in /tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/p2chk/ (exact.py, flip.py and xi.py are exact; num.py is floating point).
