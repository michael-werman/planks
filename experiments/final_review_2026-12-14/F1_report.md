# Referee report: "Planks through points: covering by spanned hyperplanes"

Submitted to Discrete & Computational Geometry. Reviewed from the PDF text and the rendered PDF only (36 pp.).
Page numbers refer to the rendered PDF.

## 1. Summary

For n points in B^d, rho(P) is the least epsilon such that the epsilon-slabs around the hyperplanes spanned
by d of the points cover B^d, and lambda_d(n) = inf rho(P). With K = C(n,d), Bang's plank theorem gives
K lambda_d(n) >= 1. The paper proves K lambda_d(n) >= 46/45 for all n > d by a stability argument: Bang's
sign vector, second moments of the point heights, and Bang applied to two small balls. For upper bounds,
point clusters collapsing onto a (d-2)-flat are placed on a moment curve, which makes each limiting
hyperplane direction a sum of d angles. Restricted additive bases of Z_N then give K lambda_d(n) <=
(pi/2) K/p_d(n), hence limsup <= pi/(2 sigma_d), with sigma_d >= (1+o(1))/(2 d log d) from random seeds and
a blow-up lemma. The paper conjectures that spanned hyperplanes do no better than a regular central pencil
(the zone-theorem value), both as n -> infinity (pi/2) and for simplices (sin(pi/(2(d+1)))). It proves the
simplex case for d = 2 (by hand) and d = 3 (computer-assisted), near the pencil for all d, and for
configurations whose hyperplanes approach the centre (via Glazyrin-Karasev-Polyanskii). A side section
gives the order n^{-(j+1)/(d-j)} for spanned j-flats.

The story comes through. The reader learns the problem, both conjectures, the 46/45 bound, the
additive-basis construction and the barrier from pages 1-5. The intro is dense, though: twelve
definitions come before the Main Theorem, which appears only on p. 3.

## 2. Recommendation: minor revision

- **Significance (moderate).** The problem is natural and new, and the paper sets it up well: it gives
  two well-motivated conjectures, matching exact values for d = 2, 3, and a clean reduction of the upper
  bound to additive bases. The quantitative progress on the main asymptotic question is small, though.
  The lower bound improves Bang only from 1 to 46/45 (about 1.028-1.043 asymptotically). The upper bound
  is 9pi/14, about 2.02, for d = 2 and grows like (pi + o(1)) d log d. The conjectured pi/2 is far from
  both. The barrier result is, as the paper itself says, a short consequence of [13]. The paper is
  publishable in DCG, but not as a strong result paper. Its value lies in framing the problem and in
  the exact small cases.
- **Correctness (no errors found).** Of the proofs done by hand, I checked Lemmas 2.1, 2.2, 4.1-4.6,
  4.9, 5.1, 5.2, 5.5-5.7, Propositions 3.1, 3.4, 4.7, 4.10, 5.3 and 5.8, Corollaries 2.3 and 4.8,
  Remark 4.13, Appendices A, B and D, and the Barrier Theorem, all line by line. I found no errors.
  I did not verify the external results used: [13, Cor. 1.15] and [1, Thm 8.2] (Section 4). I did not
  rerun the Theorem 5.9 computation. I checked only the logic of its five tests.
- **Clarity (adequate, but longer than needed).** The paper is careful and complete, but it carries
  many side results: Corollary 4.11, Remark 5.4, Section 6 with Appendix D, Remark 6.3, and Remark
  3.5. It also reuses symbols heavily. A shorter paper is quite feasible (Section 6).

## 3. Claims vs evidence

| Claim (location) | Where proved | Status |
|---|---|---|
| Abstract: K lambda_d(n) >= 1 + 1/45 for all n > d >= 2; "Bang's bound is never sharp" | Prop. 4.7 (Lemmas 4.2-4.6) | Proved; arithmetic checked exactly (91/2070 < 2/45). |
| Abstract: sin(pi/(2(d+1))) is an upper bound for simplices for all d | Cor. 2.3 via Lemma 2.2 | Proved. |
| Abstract / Main Thm (d): lambda_2(3) = 1/2 | Prop. 5.3 (Lemmas 5.1, 5.2) | Proved; also checked numerically (below). |
| Abstract / Main Thm (d): lambda_3(4) = sin(pi/8), computer-assisted | Thm 5.9, App. C | Test logic checked; computation not rerun. The Main Theorem statement itself does not say "computer-assisted" (M6). |
| Abstract: "By the zone theorem and ... [GKP], both conjectured bounds hold in the limit when all spanned hyperplanes approach the centre" | Barrier Thm (a); for Conjecture 1, the unnumbered "second consequence" proved in the last paragraph of the proof of the Barrier Theorem (p. 16) | Proved, but the Conjecture-1 case is not stated as a result anywhere (M5). Part (a) needs only the zone theorem, not GKP (O1). |
| Abstract: "a configuration beating either of them needs spanned hyperplanes bounded away from the centre" | Remark 4.12 | Proved, but inside a *Remark* (M5). |
| Abstract: random bases come within (2+o(1)) d log d "of the conjectured asymptotic value pi/2" | Prop. 3.4 + Main Thm (b) | Bound proved. **Overclaim in wording:** pi/2 is conjectured only as a lower bound for the liminf (Conjecture 1), not as the asymptotic value (M1). |
| Abstract: order of magnitude for spanned j-flats in any compact Omega with nonempty interior | Thm 6.1(a),(b), Prop. D.2 | Proved. |
| Main Thm (b): limsup K lambda <= pi/(2 sigma_d), plus the three bounds on pi/(2 sigma_d) | Section 3 (Prop. 3.1, Lemma 3.2, Prop. 3.4), proof on p. 11 | Proved; constants 9pi/14 and 7/9 checked; seed in Z_56 verified exactly. |
| Main Thm (c) | Cor. 2.3 | Proved. |
| Cor. 4.8: kappa_2 = (1+sqrt 1297)/36 ≈ 1.0282, kappa_d increases to (1+sqrt 577)/24 ≈ 1.0425 | p. 14-15 | Proved; values checked. |
| Barrier Thm (a), (b) | Prop. 4.10 (from [13, Cor. 1.15]), p. 16 | Proved modulo [13]. |
| Contribution (i) | Prop. 4.7, Cor. 4.8 | OK. |
| Contribution (ii) | Thm 5.9, Prop. 5.8 | OK. |
| Contribution (iii) | Thm 6.1 | OK. The lower bound is an elementary volume bound and the upper bound a grid construction; calling these "new" is plausible but modest. |
| Contribution (iv) "For d >= 3 ... new; for d = 2 may be contained in [12]" | Lemma 2.2 etc. | Honest hedging. [12] was read only through its zbMATH review. |
| Contribution (v): existence of sigma_d | Prop. 3.1(b),(c), App. A | Proved. |
| Contribution (vi): "the bound abs(A)^d/(d! N) <= (2+o(1)) d log d ... It holds only for N = p_d(n), for all large n, and as d -> infinity" | Lemma 3.3, Prop. 3.4, Prop. 3.1(c) | Proved, but the sentence is garbled: the order of quantifiers is unclear (M4). |
| Section 1.4: "Neither strictly improves Bang's plank theorem for complete covers; Main Theorem (a) does so for planks centred on spanned hyperplanes." | — | **Unclear novelty claim.** The zone theorem [23] and GKP [13], both cited in the paper, already improve Bang strictly for constrained (central) planks (M10). |
| Section 1.2 / Section 8: lambda_2(5) <= 0.1705 | certificate script only | Value is plausible: my floating-point check gives 0.17044. The certification method is not described (M7). |

## 4. Mathematical concerns (what I checked, and what remains)

Checked by hand, line by line, with no error found:

- Lemma 2.1, including the projector-convergence estimate in (ii) and the gap argument in (iv).
- Lemma 2.2: partial fractions, (2.1), and the d = 2 chord-rule identity
  sin(theta)e^{-i theta} = -i/2 + (1/2)e^{i(pi/2 - 2 theta)}.
- Corollary 2.3 and Proposition 3.1(a),(c).
- Appendix A: Lemma A.1, coprimality of the M_k, integrality of Theta_J, and the counting.
- Appendix B: the Janson form, the bounds on Delta-bar and delta-bar, and (1+2delta)(1-0.825delta) >= 1.
- Proposition 3.4, all three steps.
- Lemma 4.1, the sign-flip computation.
- Lemma 4.3, and Lemma 4.4: the choice q = (n-d)/(d(n-1)), and the identity
  sum X-bar_F^2 = q sum A_F, which follows from C(n-1,d-1) - C(n-2,d-2) = C(n-2,d-1).
- Lemma 4.5: the claim, the convexity of Xi, and the integral tiling giving
  Xi(1) > (1 - eps^2 - 2eps^3)/(6 eps).
- Lemma 4.6, Proposition 4.7 and Corollary 4.8.
- Lemma 4.9 and Proposition 4.10, apart from the external [13].
- The Barrier Theorem, both parts and both consequences; Corollary 4.11; Remark 4.12, including its
  quantifier structure.
- Remark 4.13: the square, with h = 0.25272 < 0.2528 < sin(pi/12).
- Lemma 5.1: all six hexagon vertices give the product 1/4 or 1, plus the concavity argument.
- Lemma 5.2: all four pieces and the normalisation (reversal t_i -> t_{2-i}).
- Proposition 5.3: the interleaving and labelling argument, and the distance formulas F_k^1, F_k^2, F_k^3.
- Remark 5.4.
- Lemma 5.5: the max/average identity and periodicity of abs(delta_{j+1} - delta_j). Lemma 5.6.
- Lemma 5.7: in (b), t* = 0.41759 and W_4(3/5) = 0.0836 > 0.0717 > 0.07.
- Proposition 5.8: the bounds 1/6, (sqrt 2 - 1) sin(pi/8) and (5 - sqrt 5)/20, and g = 1 + 2cos(pi/K).
- Theorem 6.1, Lemma D.1 and Proposition D.2.

Numerical cross-checks I ran (floating point unless noted; my own scratch scripts, not certificates):

- Lemma 3.2, exact: the seed covers Z_56, and the 0+b and 1+b sums give 20 residues, with 44 the only
  duplicate.
- Proposition 4.7, exact: 18(46/45 - 45/46) = 0.7913 < 1 - r^2 - 2r^3 = 0.8048.
- Lemma 5.2: 2×10^5 random and boundary points of the simplex, no failure.
- Proposition 5.3: 10^5 random triangles. For each, the best arc midpoint is at least 0.524 from all
  three side lines.
- W_K >= 0 on [0, m-bar] for K = 3, 4, 5, 6, 10, 50.
- The five-point cluster of Section 8 has covering radius 0.17044 (limit value 0.170442), consistent
  with <= 0.1705.

Remaining concerns:

1. **Proposition 4.10 depends entirely on [13, Cor. 1.15] and [13, Def. 1.14] (p. 15-16).** I could not
   check that the "width" of a segment in [13] is exactly phi_+ - phi_- and that the result is stated
   for segments that are not centred. Please quote the statement of [13, Cor. 1.15] verbatim in a
   footnote or one line, so a reader can match definitions without opening [13].
2. **Theorem 5.9: margins away from the pencil (p. 25, App. C).** Section 5.3 explains why boxes near
   the extremal pencil terminate: WIN has slack sqrt(2) s_4. It does not say whether rho approaches s_4
   anywhere else. For d = 2, Remark 5.4 exhibits three equality types: equilateral, near-central, and
   tiny triangles at a boundary point. Does an analogue of the tiny-triangle limit occur for d = 3? Is
   the equilateral analogue (2/3 > s_4) the only other local minimum? The proof is unaffected, since
   the run terminated. Still, one sentence on where the certificate is tight, and which test handles
   those places, would make the termination claim credible to a reader. It would also support the
   floating-point simplex search reported in Section 8.
3. **App. C, ORD test (p. 32).** The test certifies boxes violating (O1) strictly. Ties in (O1) are
   kept, as stated. Fine. But (O1) is the inequality abs(<u_i,u_j>) >= <u_1,u_2>, and it is
   asymmetric: <u_1,u_2> carries no absolute value. Confirm that step (ii) of the normalisation makes
   <u_1,u_2> >= 0 (it does: it is the third coordinate of u_2). One phrase in (O1) would say so.
4. **Remark 6.2 constants.** beta_{d,j} is taken from [1, Thm 8.2] and [9, Thm 3.1]; I did not verify
   them. The identity omega_d/(omega_j omega_{d-j}) = (j/d) beta_{d,j} is correct.
5. Nothing else. I found no step I doubt.

## 5. Must-fix before submission

**M1. Overclaim in the abstract (p. 1).**
Text: "random bases come within a factor (2 + o(1)) d log d of the conjectured asymptotic value pi/2 of
C(n,d) lambda_d(n) as d -> infinity."
Problem: Conjecture 1 conjectures only liminf >= pi/2. The paper does not conjecture the limit. Open
problem 4 asks whether the limit exists, and Open problem 6 asks whether sigma_d is even bounded away
from 0.
Fix: "... come within a factor (2 + o(1)) d log d of the conjectured lower bound pi/2 for C(n,d)
lambda_d(n) as d -> infinity."

**M2. Inconsistent account of sources (p. 5 vs p. 34).**
Section 1.4 says: "We know [12], [20] and [22] only from their zbMATH reviews". The AI note lists only
[12] as unobtained and does not mention [20] or [22].
Fix: add to the AI note: "[20] and [22] we know only from their zbMATH reviews."

**M3. Theorem number cited from an unseen source (p. 2).**
Text: "Tarski [37, Theorem A]". The AI note says "[37] was checked through secondary sources."
Fix: either drop "Theorem A" (write "Tarski [37]"), or cite the secondary source that states it, for
example "Tarski [37] (see [39, ...])".

**M4. Contribution (vi) is garbled (p. 6).**
Text: "It holds only for N = p_d(n), for all large n, and as d -> infinity, so it does not answer [2,
Problem B.16]."
Fix: state it precisely, for example: "Precisely: for every large d, every n >= n_0(d) has an n-element
restricted additive basis A of order d of Z_N, N = p_d(n), with abs(A)^d/(d! N) <= (2+o(1)) d log d.
It says nothing about general N or fixed d, so it does not answer [2, Problem B.16]."
The same wording, "for all large n", should then also hold in Section 1.4's "Additive bases"
paragraph.

**M5. Two abstract-level claims rest on unnumbered or "Remark" statements (p. 4-5, 16-17).**
(a) The Conjecture-1 half of "both conjectured bounds hold in the limit" is the sentence on p. 5: "If
all spanned hyperplanes of P_i pass within delta_i of the centre, with limsup delta_i <= delta, the
conclusion of (b) still holds." It is proved in the last paragraph of the proof of the Barrier Theorem
(p. 16).
Fix: make it Barrier Theorem (c): "If n_i -> infinity and all spanned hyperplanes of P_i pass within
delta_i of the centre, with limsup delta_i <= delta < 1, then liminf_i C(n_i,d) rho(P_i) >=
(pi/2) sqrt(1 - delta^2)."
Optionally also add the o(sqrt(n_i)) points version.
(b) Remark 4.12 has a theorem-type statement with a proof, and the abstract's "needs spanned
hyperplanes bounded away from the centre" relies on it.
Fix: rename it "Corollary 4.12 (Hyperplanes far from the centre)". Update the cross-references on p. 5
and in Open problem 5.

**M6. Computer assistance is not flagged in the Main Theorem (p. 4).**
Text: "(d) lambda_2(3) = 1/2 and lambda_3(4) = sin(pi/8); that is, Conjecture 2 holds for d = 2 and
d = 3."
Fix: "(d) lambda_2(3) = 1/2 and, with a computer-assisted proof in exact arithmetic (Theorem 5.9),
lambda_3(4) = sin(pi/8); ..."

**M7. The lambda_2(5) certificate is not described (p. 28-29).**
Section 8 lists "the bound lambda_2(5) <= 0.1705" as a computer-dependent result. It then says only
that the set "has covering radius at most 0.1705 (certificates/lambda2_five/cert_lambda2_five.py)".
Fix: add one sentence giving the method, for example: "the script bounds max_{x in B^2} min of the 10
line distances in exact rational arithmetic by [method: e.g. enumerating the vertices of the
arrangement of bisectors inside the disc and the arcs of the circle]". Also give the runtime.

**M8. Permanence of the code for a computer-assisted theorem (p. 28, 34).**
Text: "All links point to commit 2518222 of the repository github.com/michael-werman/planks." A 7-digit
hash on a mutable host is not a permanent record for the proof of Theorem 5.9.
Fix: archive the tagged release on Zenodo, or Software Heritage, with a DOI. Cite it in Section 8 and
in "Data and code availability", and give the full 40-character commit hash.

**M9. Citation format (p. 12, Lemma 4.1).**
Text: "see also [39, Lemma 2.5 of arXiv:2203.05540v2]".
Fix: "see also [39, Lemma 2.5]". In the bibliography entry [39], add "arXiv:2203.05540v2 (the numbering
cited)", as is already done for [13].

**M10. Misleading novelty contrast (p. 5-6).**
Text: "Neither strictly improves Bang's plank theorem for complete covers; Main Theorem (a) does so for
planks centred on spanned hyperplanes."
The zone theorem [23], cited on p. 2, is a strict improvement of Bang for central planks (pi/2 vs 1).
Fix: "Neither concerns constrained planks; for central planks the zone theorem [23] improves Bang's
bound by the factor pi/2, and Main Theorem (a) gives a (smaller) improvement for planks centred on
spanned hyperplanes."

**M11. Abstract length.** About 250 words, at the DCG limit; the formulas inflate the count further.
Trimming also helps readability. The sentence "A moment-curve construction makes the limiting
directions of the spanned hyperplanes prescribed sums of angles." can be dropped. The next sentence
then reads "Clusters on a moment curve reduce the asymptotic upper bounds to restricted additive bases
of cyclic groups ...".

## 6. Optional improvements (ranked by value/cost)

**O1 (high value, low cost). Prove Barrier Theorem (a) from the zone theorem alone, and state it
non-asymptotically.**
A slab {abs(<x,u> - m) <= eps} with abs(m) <= delta lies in the central slab {abs(<x,u>) <= eps + delta}.
So if all spanned hyperplanes of P are within delta of the centre, the K central slabs of half-width
rho(P) + delta cover B^d. The zone theorem (p. 2) then gives:

> rho(P) >= sin(pi/(2K)) - max_{H in H_P} dist(0, H) for every P.

This replaces the "Part (a)" paragraph on p. 16. It makes (a) quantitative, and it gives Remark 4.12's
first conclusion for fixed n with an explicit delta_0 = eps_0 sin(pi/(2K)). Prop. 4.10 (GKP) is then
needed only for part (b), where the n_i -> infinity regime really requires it. Adjust the abstract and
the first sentence of Section 4.3 to match: "(a) follows from the zone theorem; (b) from [13]".

**O2 (high value, medium cost). Specialise Lemma 2.1 to hyperplanes.**
Lemma 2.1 is stated for general j-flats (R^{j-1} x R^m, m = d-j+1), yet the paper says only Section 6
needs j < d-1 ("the case used until Section 6"). State Lemma 2.1 in Section 2 for j = d-1 only:
R^{d-2} x C, base points in R^{d-2}, lifts in C, and phi_* = G/2. Move the general-j version to
Appendix D, next to its only use. Section 2, which every reader must get through, becomes noticeably
lighter.

**O3 (medium-high value, low cost). Cut side material no main result depends on.**
- Corollary 4.11 (p. 17): used only in Open problem 5. Drop it, and rephrase Open problem 5(i) as a
  question.
- Remark 5.4 (p. 21): the tiny-triangle analysis takes half a page and is not used. One sentence with
  the three arc vectors is enough.
- Remark 6.3 (Ellipsoids, p. 27): one sentence, or delete.
- Lemma 2.2(b), last clause "and has normal direction pi/2 - sum theta_k mod pi in E_0^perp" (p. 8):
  unused.
- Section 1.2, the sentence "It is not sup_{n>d} p_d(n)/C(n,d), which is 1, attained at n = d+1."
  (p. 3): can go.
- Remark 3.5 (p. 11): can shrink to one sentence.

Together these save about 1.5 pages.

**O4 (medium value, medium cost). Reach the Main Theorem sooner.**
Readers meet clusters, traces, gaps, d-sums, p_d, restricted additive bases, sigma_d, seeds and the
Construction Theorem before the Main Theorem on p. 3. Suggestion: define p_d(n) and sigma_d in two
sentences and state the Main Theorem right after Section 1.1. Then put the cluster and moment-curve
explanation (the current Section 1.2, with Figures 1-2) after it, as "Idea of the upper bounds". Seeds
can be defined in Section 3 only, since the intro uses them only for "sigma_d >= d! N_0/n_0^d".

**O5 (medium value, high cost to the content). Consider moving Section 6 and Appendix D to a separate
note.**
Section 6 is self-contained ("no other section depends on it"), and its j < d-1 constants are crude
(6.1). Removing it shortens the paper by about 4 pages. It also removes Open problem 7 and the
general-j machinery (see O2), and it focuses the paper on hyperplanes. This is the largest
simplification available; whether it sacrifices "too much" is the author's call. If kept, O2 still
applies.

**O6 (medium value, low cost). Reduce symbol reuse.** Examples:
- theta_{n,d} (Section 4) vs the angles theta_k (Sections 1-2). Write r_{n,d} = 1 + theta_{n,d} =
  d(n-1)/(n(d-1)) and use r_{n,d} < d/(d-1).
- delta: parameter in Lemma 3.3; distances delta_i and delta in the Barrier Theorem; delta_k in
  Lemma 5.5; delta(s) in Cor. 2.3. Rename Lemma 5.5's delta_k to D_k.
- nu: blow-up size (App. A), error vector (Prop. 5.8), half-integer (App. D). Rename Prop. 5.8's nu
  to e.
- M: modulus (App. A), grid size (App. D), flats M_s, arc midpoints M_k. Rename App. D's M to L.
- eta: scale in Lemma 2.2 vs threshold in Cor. 4.11 (moot if O3 drops Cor. 4.11).
- s: scale parameter, s_H (Section 4), s_K (Section 5).

**O7 (low-medium value, low cost). Merge Proposition 4.7 and Corollary 4.8.**
Both are "the positive root of x - 1/x = c". State a single proposition: "K lambda_d(n) >= x_{n,d},
the positive root of x - 1/x = (1 - 4K^{-2} - 16K^{-3}) / (6(1 + r_{n,d}))", followed by the two
consequences 46/45 and kappa_d. This removes one proof, and the numbers in Prop. 4.7 become a check.

**O8 (low value, low cost). Rephrase a puzzling sentence (p. 4).**
Text: "Even K lambda_d(n) > 1 is not automatic, since points may merge in the limit".
Suggested: "Since minimising sequences may degenerate (points may merge), even the strict inequality
K lambda_d(n) > 1 needs proof; (d, n) = (2, 3) is the only case with n > d in which we know that
lambda_d(n) is attained (Proposition 5.3)."

**O9 (low value, low cost). Shorten the AI note (p. 34).**
The sentence "Every proof was also checked line by line by separate AI referee sessions ..." gives a
reader no verifiable assurance. Consider keeping only the authorship and responsibility statement and
the source-provenance list, which is useful and should be complete (M2).
