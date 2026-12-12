# E1: changes to chunk c1 (preamble, abstract, Section 1)

File: `rd/E1/override_c1_intro.tex`. Outside the folder, only `/home/user/planks/paper1/figures/make_fig3_sums.py` was changed, and `fig3_sums.pdf` and `fig3_sums.png` were regenerated from it (A2).

## New structure of Section 1

1. §1 (unnumbered part): the problem, then **Notation** (spanned hyperplanes, independent/dependent, covering radius, ρ, λ_d, K).
2. §1.1 "Bang's bound, pencils and two conjectures" (no label): Bang's bound Kλ_d(n) ≥ 1; pencils and the zone theorem; the gap "1 versus π/2"; Conjectures 1 and 2; "Why only n→∞ and n=d+1?".
3. §1.2 "Upper bounds: clusters and additive bases" `sec:intro-upper`, in this order:
   - clusters, traces and the largest gap;
   - the moment-curve directions and the chord rule (Figures 1 and 2);
   - p_d(n) and restricted additive bases;
   - Construction Theorem;
   - the open question and the one-sentence λ₂(5) pointer;
   - the renormalised σ_d, seeds, and σ_d ≥ d!(d+1)^{1-d}, σ_2 ≥ 7/9.
4. §1.3 "Results" `sec:intro-results`:
   - Main Theorem;
   - one sentence on the σ_d bounds, and one line of pointers;
   - "The near-central barrier": the definition, the Barrier Theorem, the consequences in prose, and the sentence with Remark `rem:barrier-contra`;
   - "Status";
   - Table 1.
5. §1.4 "Related work and contributions" `sec:related`:
   - the hedge sentence;
   - the paragraphs Frankl and Maehara, Planks and directions, and Additive bases and covering codes;
   - Contributions, as the numbered inline list (i)–(vi);
   - Organisation (the roadmap).

The intro now runs from p. 1 (about a quarter of the page) to the top of p. 7. This is about 5.3 pages, including the two figures and the table (about 0.8 page). In the original, §2 started 40% of the way down p. 7. Most of the space saved was used for text that the items require: the roadmap, the Barrier consequences, the σ_d sentence, the near-central row moved into the text, and the A4 sentence. See "Length" below.

## Items

- **A1** done. Deleted the "We ask three questions" paragraph. Added the "Organisation" paragraph at the end of §1, with the pointers §2 constructions (Construction Theorem, Main Theorem (c)), §3 additive bases and Main Theorem (b), §4 lower bounds and Main Theorem (a), Barrier Theorem in §4.3, §5 simplices and Main Theorem (d), §6 flats and other bodies, §7 open problems and computations, and the appendices.
- **A2** done. Changed the label `r'$s=%d$'` to `r'$b=%d$'` and the docstring of `make_fig3_sums.py`. Regenerated `fig3_sums.pdf` and `fig3_sums.png` with `python3 -I -B make_fig3_sums.py` in `paper1/figures`. It printed "pair sums mod 6: [0..5], distance 0.258819 = sin(pi/12)". I checked the PNG visually. The diff is below.
- **A3** done. Added "(a simpler variant of Lemma 2.2; there the circle passes through the centre)" to the Figure 2 caption, and "the points labelled b and b′" (R1.5).
- **A4** done. See "A4 convention" below.
- **A7** done. "Spanned hyperplanes" is defined in Notation, and the opening says "spanned by d of them".
- **A8** done. The largest gap is defined in §1.2, just before the Construction Theorem: "the length of the longest arc into which their distinct values cut ℝ/πℤ (G=π if all agree)".
- **A9** done. The "respectively" sentence now names Conjecture 2 for n=d+1 by (a), and Conjecture 1 as n→∞.
- **A15** done. "A sequence (P_i) of point sets in B^d is near-central if all spanned hyperplanes of P_i pass within δ_i of the centre, for some δ_i→0."
- **R7.21** done. "the least ε such that the closed slabs of half-width ε".
- **B1** (§1 side) done.
  - Bang's bound is written Kλ_d(n) ≥ 1, and "we normalise by n^d" is deleted.
  - Conjecture 1, Main Theorem (a)/(b), Barrier (b) and Table 1 all use binom(n,d) or K.
  - σ_d is renormalised: σ_d = lim p_d(n)/binom(n,d) = sup d!p_d(n)/n^d ≤ 1.
  - The bounds are π/(2σ_d) ≤ π(d+1)^{d-1}/(2d!), 9π/14 ≈ 2.02 and (π+o(1)) d log d.
  - The text says: "if σ_d=1 and Conjecture 1 holds, then lim Kλ=π/2".
- **B2** (§1 side) done.
  - The computer proof appears only in Main Theorem (d), one pointer to Theorem 5.8 and App. C, the abstract and "computer-assisted" in Table 1.
  - The square appears only as "(Remark 4.10)"; the clause "for (2,4) we do not even know λ₂(4)" is deleted.
  - λ₂(5) is one sentence.
  - The cluster preview paragraph ("Our constructions put the points near …") is deleted; the cluster picture is now only in §1.2.
- **B3** done throughout. Causal "As" became "Since" or was split. Parenthetical proofs were removed. "i.e." became "that is". "non-negative" became "nonnegative".
- **B4** done. The order is as in the task. "Status, flats and other bodies" is now "Status" with three sentences:
  - Conjecture 1 is open even for d=2;
  - Conjecture 2 is open for d≥4, and is known only for near-central simplices and near the extremal pencil;
  - Table 1 is cited, and the order n^{-(j+1)/(d-j)} for flats (Theorem 6.1) is given.

  The R_{d-1}(Ω), (6.1), ellipsoid and three-triangles sentences are deleted (G2).
- **B5** done. Main Theorem (b) is now just the limsup. The σ_d bounds are in a sentence after the theorem. The "Part (a) is …" paragraph is cut to pointers, plus the R1.22 remark on attainment.
- **B6** done. The statement uses the G2 text. The two other hypotheses follow in prose, and the "in particular … for every δ" clause is dropped.
- **B7** done. The contraposition paragraph is deleted and replaced by the G2 sentence citing `rem:barrier-contra`.
- **B8** done. Table 1:
  - uses one normalisation (binom(n,d)λ);
  - has separate Bang and Source columns;
  - points to Cor. 4.7 for κ_d;
  - gives the d=2 values in the top row: κ_2≈1.028 and π/(2σ_2) ≤ 9π/14 ≈ 2.02;
  - says "(d→∞)" explicitly on the (π+o(1)) d log d line;
  - has a three-line caption.

  The near-central row moved to the text after the Barrier Theorem ("The clusters behind Main Theorem (b) … give limsup ≤ π/(2σ_d)"; the lower bound is the Barrier consequence). All numbers were rechecked; see "Problems found / checks".
- **B9** done. Contributions is the inline numbered list (i)–(vi), followed by the two disclaimers (GKP, Sándor).
- **B10** done. §1.4 opens with "We know [FM], [Hunter] and [Jia] only from their zbMATH reviews, and report them as the reviews do." The three "according to its zbMATH review" phrases are removed. "Apart from what [FM] may contain" stays in Contributions item (iv), because it is a novelty hedge, not a source hedge.
- **B11** done. The Frankl–Maehara paragraph is in plain words. The display defining ρ^FM is replaced by its covering-radius meaning, which the original already stated, with "defined through orthogonal projections onto hyperplanes". It has a heading. The repeated "states" is gone. The values from the review and the credit given to [FM] are unchanged.
- **B12** done. The paragraph is replaced by the G2 sentence. The question "We do not know whether angles whose d-sums are not equally spaced can give a largest gap below π/p_d(n)" stays, just before it.
- **C3** done. Abstract:
  - "λ_d(n) is the infimum, over all n-point sets, of the half-width";
  - the repeated "n>d" is removed;
  - "zone theorem of Jiang and Polyanskii";
  - "the conjectured asymptotic value π/2 of binom(n,d)λ_d(n)";
  - the flats sentence is made precise.

  "Limiting directions" is kept, not changed to "normal directions" (R1.12), because §1.2 now uses the trace direction (see A4). Every statement remains accurate under G1.
- **C4** done. The plank definition and the Tarski/Bang sentence are split. "Width" and "half-width" are both defined (R7.34).
- **C5** partly. The Figure 1 caption is rewritten as R6.9 suggests: what is seen, and "This is the construction of Corollary 2.3 for d=3". I kept one compact clause with the drawing parameters (θ_k, η=1/4, s=0.3; ρ≈0.49 in floating point) instead of moving them into E2's proof of Corollary 2.3. The left panel's title shows s=0.3, so the caption should explain it. I did not simplify the left panel (D5).
- **C13** modified. I moved the Pilatte sentence to the "Planks and directions" paragraph (R1.33) instead of deleting it. [Pilatte] is cited nowhere else, and G5 says to keep every existing \cite. The protected bibliography would otherwise contain an uncited entry.
- **C14** (in §1) done: nonnegative; "that is"; no "in particular,"; "d-subsets"; no "As" chains.
- **C15** done.
  - R1.10: the subsection titles are new.
  - R1.14: the covering radius in Ω is defined as R1 suggests. It is kept because the Status flats sentence uses it.
  - R1.17: "Unless the points lie in a hyperplane, some two spanned hyperplanes meet".
  - R1.18: "central" is defined before "pencil"; "(for d=2, lines through the centre)"; "angular width".
  - R1.20: "extremal pencil" is defined in Status; "One might guess …"; "(Main Theorem (c) below)".
  - R1.27: "The following is proved in Section 2.2" now comes before the theorem.
  - R1.31: [0,m]; the motivated |A|^d/(d!N) sentence, in the G1 normalisation ("tends to 1/σ_d").
  - R1.32: "an elementary volume bound of this kind".
  - R1.36: "Main Theorem (a)", without "the", in my chunk.
  - R7.16 (§4) and R7.22 (§6) are not in my chunk.
- **R1 issues 10, 12–25, 27, 31–38:** all done as above, except the following.
  - 21 is partly done (see C5).
  - 26: the A4 convention replaces R1's wording; "Our construction (Lemma 2.2)" is done.
  - 28: moved to E5 (G2).
  - 33 (see C13).
  - 34: author TODOs kept and moved with their text (D6).
  - 35: macros.tex is not ours.
  - 37 and 38: done or no longer applicable, since the contraposition paragraph is gone.
- **R1.11, last bullet** skipped: "Add one clause on whether Proposition 5.2 (λ₂(3)=1/2) is new." This needs the author's knowledge.
- **R6 rec. 2, 3, 9, 10 (§1 parts)** done as above. Exceptions:
  - The Construction Theorem is kept, as the task requires. It sits after the definition of p_d, so §1.2 reads clusters → p_d → theorem → σ_d (R1.6).
  - R6's suggested abstract was not adopted wholesale; only the C3 fixes were made.
  - The covering radius in Ω stays in §1 (see C15).
  - "Extremal pencil" keeps its name, because §5.2 and Proposition 5.7 use it.
- **R7 issues in lines 1–327:**
  - 1 (roadmap), 4 (G2), 7, 8, 9, 19, 20, 21, 26, 28, 29.2, 29.12, 29.13, 30.1, 34, 36, 38, 43: done.
  - 10, 11, 29.1: the text moved to E3's remark (G2); the renames δ_0 and n_1 are E3's.

## A4 convention (to be matched by E2)

From Lemma 2.1(ii): the limiting j-flat is L_w = E_0 ⊕ ℝ(0,w). So, for j = d−1, the limiting hyperplane of a d-subset F meets the plane E_0^⊥ = {0}×ℝ² in the line ℝw_F. In other words, **w_F spans the trace line**; it is not the normal. Lemma 2.2 says that arg w_F = −Σ_{k∈F}θ_k (mod π). So:

- the **trace** of the limiting hyperplane in E^⊥ has direction −Σ_{k∈F}θ_k mod π (this is the direction of w_F);
- its **normal** within E^⊥ has direction π/2 − Σ_{k∈F}θ_k mod π.

Both are correct, and they differ by a rotation through π/2, which leaves the gaps unchanged. **§1.2 now uses the trace direction**, the same angle as Lemma 2.2's w_F. It defines the "trace" of a hyperplane containing E as its intersection with E^⊥, defines the largest gap for the trace directions, and says: "the hyperplane spanned by a d-subset F tends to the hyperplane containing E whose trace has direction −Σθ_k mod π. (In Lemma 2.2 this trace is spanned by a vector w_F; the normal of the hyperplane in E^⊥ has direction π/2−Σθ_k.)"

The chord rule (line direction (α+β)/2+π/2) and the Figure 2 caption (chord direction π(b+b′)/6+π/2) are line directions, consistent with this. For d=2 I added: in Lemma 2.2, the point with parameter θ_k is s·sinθ_k e^{−iθ_k} = s(−i/2 + ½e^{i(π/2−2θ_k)}). It lies on the circle of radius s/2 about −is/2, which passes through the centre, at angle π/2−2θ_k about that circle's centre. The chord rule then gives (α+β)/2+π/2 = π−(θ_k+θ_l) ≡ −(θ_k+θ_l). This was checked by hand.

E2 should say in §2 that "direction of w_F" means the direction of the trace line ℝw_F = (limiting hyperplane) ∩ E_0^⊥, so that it is the same angle as in §1.2 with no π/2 shift.

## Changed proofs and statements

- **Conjecture `conj:asymp`.** Now liminf binom(n,d)λ_d(n) ≥ π/2. It was liminf n^dλ_d(n) ≥ (π/2)d!. These are equivalent, since n^d/(d!·binom(n,d)) → 1 (G1).
- **Main Theorem (unlabelled `thmM`).**
  - (a) Dropped the consequence "hence n^dλ_d(n) ≥ (46/45)d!". The statement binom(n,d)λ_d(n) ≥ 1+1/45 is unchanged. Note that c3 l. 166 (Prop. `prop:alld`) still has the n^d form; that is E3's.
  - (b) Now limsup binom(n,d)λ_d(n) ≤ π/(2σ_d), with the renormalised σ_d. It was limsup n^dλ ≤ π/(2σ_d^old), with σ_d = d!·σ_d^old. This is equivalent, since (old LHS)/d! and the new LHS have the same limsup.
  - The three bounds moved to a sentence after the theorem, and their values changed by the factor d! (G1): π/(2σ_d) ≤ π(d+1)^{d-1}/(2d!), π/(2σ_2) ≤ 9π/14 ≈ 2.02, π/(2σ_d) ≤ (π+o(1)) d log d. E2 proves them.
  - (c) and (d): wording only.
- **Barrier Theorem (unlabelled `thmNC`).**
  - (a): wording only.
  - (b): the hypothesis is now only "at most o(n_i^{d/2}) spanned hyperplanes farther than δ"; the conclusion is liminf binom(n_i,d)ρ(P_i) ≥ (π/2)√(1−δ²), which is equivalent (G2).
  - The hypotheses "o(√n_i) points" and "δ_i with limsup δ_i ≤ δ" are now stated in prose as consequences: "the hypothesis of (b) holds if …" and "the conclusion still holds if …". The "in particular … for every δ∈(0,1)" clause is dropped (G2). E3 must prove both consequences.
- **Construction Theorem (`thmK`).** Wording only: the comma after "In particular" is removed. It moved after the p_d definition.
- **Definition of σ_d.** Renormalised (G1). Prose claims:
  - the limit exists and equals sup d!p_d(n)/n^d ≤ 1 (Prop. 3.1(c), E2);
  - a seed (n_0,N_0) with n_0>d gives σ_d ≥ d!N_0/n_0^d;
  - σ_d ≥ d!(d+1)^{1−d} > 0 from p_d(d+1)=d+1;
  - σ_2 ≥ 7/9.
- **New or more explicit prose claims, for the referee.** No theorem changes.
  1. "Unless the points lie in a hyperplane, some two spanned hyperplanes meet." This restates the original "all parallel only if …" positively, with the same justification.
  2. The trace/normal convention, and "in Lemma 2.2 with d=2 the point θ_k lies on a circle through the centre at angle π/2−2θ_k" (verified above).
  3. "If {b_k} is a restricted basis with N=p_d(n), 0≤b_k<N, then θ_k=πb_k/N+θ_0 (0<θ_0<π/N) have d-sums in all N equally spaced directions, so G=π/p_d(n)." This is the proof of the Construction Theorem's second part (c2, l. 444–451), stated in one sentence.
  4. "The clusters behind Main Theorem (b), with scale tending to 0 fast enough, are near-central and give limsup binom(n_i,d)ρ(P_i) ≤ π/(2σ_d)." This was in the original Table 1 caption ("the upper bound for suitable ones (the clusters of Lemma 2.2 with s=s_n→0 fast enough)"). It is not proved explicitly anywhere. It follows from Lemma 2.2 (ρ(P_s)→sin(π/(2p_d(n)))) and, as in the proof of Corollary 2.3, dist(0,𝓜^F_s)→0, by a diagonal choice of s_n.
  5. "Since σ_d ≤ 1, π/(2σ_d) ≥ π/2." This is immediate.

## New labels and removed environments

- No new labels. Kept: `sec:intro`, `sec:intro-results` (§1.3 Results: Main Theorem, Barrier Theorem, Status), `sec:intro-upper` (§1.2: largest gap, p_d, seeds, σ_d), `sec:related`, `conj:asymp`, `conj:simplex`, `fig:d3`, `fig:sums`, `tab:bounds`.
- §1.1 ("Bang's bound, pencils and two conjectures") is a new unlabelled subsection.
- Removed: no environments. The λ₂(5) paragraph, the contraposition paragraph and the "three questions" paragraph are deleted as prose. The `\href` to the λ₂(5) certificate (commit 0fd60f3…) is gone from §1, and E5 re-inserts it with commit 25182226… (A12).

## Cross-chunk notes

- **E2.**
  - See the A4 convention: say in §2.2 that the direction of w_F is the direction of the trace line (limiting hyperplane ∩ E_0^⊥).
  - "Proof of the Main Theorem (b)" must prove the three bounds exactly as §1 now states them, in the new σ_d.
  - Prop. 3.1(c), Remark 3.5 ("σ_d=1/d!" → "σ_d=1", "n^dλ" → binom), and Step 3 of Prop. 3.4 ("σ_d d!" → "σ_d") need the G1 updates.
  - Figure 1's drawing parameters are still in its caption; nothing is needed in Cor. 2.3.
  - "Largest gap" is still defined in §1.2 (`sec:intro-upper`), as Lemmas 2.1 and 2.2 cite.
- **E3.**
  - `rem:barrier-contra` must exist. It is the only undefined reference from c1.
  - The proof of Barrier (b) must contain the two consequences.
  - §1 still says "part (a) also follows from the zone theorem by compactness". If E3 drops the alternative compactness proof (B22), this becomes an unproved one-line remark. Keep one sentence of it in §4.3 or tell E1.
  - The inequality n^d sin(π/(2binom(n,d))) ≥ (π/2)d! and its sin x ≥ x−x³/6 proof are no longer in §1. They belong in the new remark, as K sin(π/(2K)) < π/2 or whatever form E3 uses.
- **E4.** The three-triangles sentence ("ρ=1/2 is reached by near-central, tiny boundary and inscribed triangles") is removed from §1 and should be in Remark 5.3 (G2). "Extremal pencil" is now defined in §1.3 Status ("the regular pencil of d+1 hyperplanes").
- **E5.**
  - (1) The λ₂(5) example is gone from §1. §7.1 (orig. l. 1468: "The bound λ₂(5) ≤ 0.1705 (Section `sec:intro-upper`)") must contain it and drop that pointer.
  - (2) Open problem `op:dim` (orig. l. 1413–1415) cites "the inequality n^d sin(π/(2binom nd)) ≥ (π/2)d! of Section `sec:intro`". That inequality is no longer in §1, so A14's fix cannot point to §1.1. Drop the parenthetical (R6 rec. 4), or point to `rem:barrier-contra`.
  - (3) σ_d is renormalised. c5 l. 40 (Theorem 6.1(c): "limsup n^dλ ≤ πR/(2σ_d)") is false with the new σ_d unless it is rewritten as "limsup binom(n,d)λ ≤ πR/(2σ_d)" or given a factor d!. The same applies to l. 81 ("π/(2σ_d) ≤ (π/2)(d+1)^{d−1}", which is now π(d+1)^{d−1}/(2d!)), l. 93 ("p_d(n)/n^d → σ_d", which is now d!p_d(n)/n^d → σ_d, or p_d/binom → σ_d) and Open problem `op:sigma` (l. 177–180: "σ_d d!" → "σ_d").
  - (4) The R_{d−1}(Ω), (6.1) and ellipsoid sentences are deleted from §1 (G2); §6 should carry them.
  - (5) `op:simplex` still finds the d≥4 status in `sec:intro-results` (the Status paragraph).

## Problems found / checks

- No mathematical problems found in c1.
- **Exact checks.**
  - 2·56/144 = 7/9, and π/(2·7/9) = 9π/14.
  - d!·p_d(d+1)/(d+1)^d = d!(d+1)^{1−d}.
  - From σ_d ≥ (1+o(1))/(2d log d) we get π/(2σ_d) ≤ (π+o(1)) d log d = (π/2)·(2+o(1)) d log d. This matches the abstract.
  - Regular simplex: the distances 1−1/d and 2/d, and 2/d > π/(2(d+1)).
  - θ_k=πb_k/N+θ_0 gives G=π/N.
  - The trace-direction computation above.
- **Floating-point checks.** 9π/14 ≈ 2.0196; κ_2 = (1+√1297)/36 ≈ 1.0282; (1+√577)/24 ≈ 1.0425; sin(π/18) ≈ 0.17365 > 0.1705; π(d+1)^{d−1}/(2d!) = 2.356 for d=2, which 9π/14 improves.
- **Author decisions left open.**
  - Contributions item (iv): I read the original's "for d≥3" as qualifying only Main Theorem (b),(c). The construction "in all dimensions" and the Construction Theorem stay hedged by "apart from what [FM] may contain". The author should confirm this reading.
  - R1.11: is Prop. 5.2 (λ₂(3)=1/2 over all triangles) new?
  - The author TODOs are kept: the long-version TODO at the end of §1.2, the [FM] TODO after the FM paragraph, and the CHLL TODO in place.

## Length

The intro is about 5.3 pages including floats, against about 5.7 by the same measure before (§2 used to start 40% down p. 7; it now starts near the top of p. 7). The source word count of §1 fell from 2704 to about 2600. The deleted material is: the three-questions paragraph, the contraposition, the status paragraph, the λ₂(5) example, the duplicate cluster preview, the "normalise by n^d" sentence, the Table's near-central row and long caption, and the hedge repetitions. Most of that saving went into text the items require: the roadmap, the Barrier consequences, the σ_d sentence, the near-central row in the text, A4/A15, the Contributions list and the hedge sentence. Reaching 4.5 pages would mean cutting content: related-work citations, or the "Why only n→∞" paragraph. I did not do that.

## Figure script diff (A2)

```
--- make_fig3_sums.py (orig)
+++ make_fig3_sums.py
@@ -1,7 +1,7 @@
 #!/usr/bin/env python3
 """Figure fig:sums of the short version (Section 1.2): chord directions are sums of angles.
-Left: points at angles 2*pi*s/6, s in {0,1,2,4}, on a circle about the centre; the chord through s and t has
-direction pi(s+t)/6 + pi/2 mod pi, and the six pair sums are all residues mod 6.
+Left: points at angles 2*pi*b/6, b in {0,1,2,4}, on a circle about the centre; the chord through b and b' has
+direction pi(b+b')/6 + pi/2 mod pi, and the six pair sums are all residues mod 6.
@@ -32,7 +32,7 @@
 for s, p in pts.items():
     ax.plot(*p, 'ko', ms=5, zorder=5)
-    ax.text(*(p * 1.2), r'$s=%d$' % s, ha='center', va='center', fontsize=12)
+    ax.text(*(p * 1.2), r'$b=%d$' % s, ha='center', va='center', fontsize=12)
```

Regenerated with `cd /home/user/planks/paper1/figures && python3 -I -B make_fig3_sums.py`, which writes both `fig3_sums.pdf` and `fig3_sums.png`. The original script is saved as `rd/E1/make_fig3_sums.py.orig`.

## Build

`rd/assemble.sh rd/E1`: exit=0, overfull=0, pages=35. The only undefined reference is `rem:barrier-contra`, which E3 will create.
