# Readability review of `paper1/main_short.tex` at d298d2a: merged list

There were seven fresh-context reviewers. Each report is in `R*_report.md`:

| Report | Scope |
|---|---|
| R1 | Section 1 |
| R2 | Sections 2–3 |
| R3 | Section 4 |
| R4 | Section 5 |
| R5 | Sections 6–7 and the appendices |
| R6 | First-time reader of the whole PDF |
| R7 | Notation and English, whole source |

A pointer such as `R1.4` means issue 4 of R1. `R6.n` means R6's recommendation n. `[k]` is the number of reports that raised the point.

**Verdict.** No reviewer found a mathematical error. All seven say the presentation is the weak point. R6 recommends "major revision for presentation", aiming at about 25 pages, mainly by cutting and by moving routine verifications to the appendices. The recurring complaints are:

- the introduction is too long and full of forward pointers;
- three normalisations are used for one quantity;
- the computer proof, the near-central barrier and the cluster picture are each told several times;
- statements are overloaded (Main Theorem (b), Barrier Theorem (b), Lemmas 2.1, 2.2 and 4.2);
- sentences are long chains of causal "As …" and nested parentheses;
- symbols are reused (s, δ, μ, w, τ, γ, T, G).

Priorities:

- **A:** wrong or missing pointers, undefined terms, and statements that are literally ambiguous. Fix in any case.
- **B:** structural and clarity changes, where most of the gain is.
- **C:** local clarity, notation and English.
- **D:** decisions for the author, new figures, and protected text.

---

## A. Errors, wrong pointers and missing definitions

- **A1 [3]** The road map in §1 ("We ask three questions…") has wrong section pointers.
  - It sends the Barrier Theorem to Section `sec:simplices`, but the theorem is in §4.3.
  - For Main Theorem (b)–(d) it lists `sec:flats`, which belongs to Theorem 6.1, and it omits §5.
  - Fix: correct the pointers, or (B2) replace the paragraph by a roadmap at the end of §1. (R1.1, R6.2, R7.1)
- **A2 [2]** The left panel of Figure 2 labels the points "s=0,1,2,4", but the caption calls them b. The letter s is also the cluster scale. Relabel as "b=…" in `figures_src/make_figures.py` (fig3_sums) and regenerate the figure. (R1.5, R6.9)
- **A3 [2]** Figure 2 puts the points on a circle about the centre. §1.2 says that for d=2 the points of Lemma 2.2 lie on a circle through the centre. Add to the caption: "a simpler variant of Lemma 2.2; there the circle passes through the centre". (R1.26, R6.9)
- **A4 [3]** "Direction" has two meanings.
  - §1.2 speaks of the "normal direction π/2−Σθ".
  - Section 2 (Lemma 2.2) uses the direction −Σθ of w_F.
  - The relation between them is never stated. Say which one is meant, once, and use it consistently. (R1.26, R2.11, R7.20)
- **A5 [3]** δ_F and s_F are used (§4.2 opening, l. 655–659) before they are defined, and one remark appears twice. Define s_H, τ_H, δ_H and their F-versions first, then give the roadmap once. (R7.6, R3.3, R6.7)
- **A6 [1]** Theorem 6.1 has no hypotheses in its statement; Ω, j and n come from the preceding prose. Put "Let Ω be a compact convex body, 1≤j≤d−1 …" into the theorem. (R7.2)
- **A7 [2]** The term "spanned hyperplanes" in the title is never defined (only 𝓗_P is). Also "hyperplane through d of them" should read "spanned by d of them". (R7.7, R1.13)
- **A8 [1]** The Construction Theorem uses "largest gap" without defining it. Define it as the largest gap, mod π, between consecutive values of the d-sums. (R7.19)
- **A9 [1]** In l. 177–178, "respectively" does not match the order of the items. (R7.9)
- **A10 [1]** The constant s = sin(π/(2K)) is used outside the subsection where it is declared (l. 1070 onwards, Appendix C). Fix with C1 (s_K) or by declaring it again. (R7.12)
- **A11 [3]** Some symbols appear without introduction:
  - u at the start of the proof of Lemma 5.1 (R4.22);
  - R in the proof of Lemma 2.1(ii) (R2.32);
  - q in the proof of Lemma 4.4 (R3.29).
- **A12 [1]** Commits are cited by three different hashes: 0fd60f3 (λ₂(5)), 2518222 (§7.1) and f9e4144 (Appendix C). Either cite one tagged commit, or say why each differs. (R5.4)
- **A13 [1]** The proof of Lemma 2.2 applies Lemma 2.1 before checking its hypothesis, and (2.1) is proved in two places. (R2.12)
- **A14 [1]** In l. 1415 the cross-reference "of Section sec:intro" should point to the display in §1.1 (l. 181). (R7.42)
- **A15 [2]** The definition of "near-central" is a non-restrictive clause and covers only sequences. Give it its own sentence: "A sequence (P_i) is near-central if …". (R1.23, R7.8)

## B. Structure and clarity (major)

### Whole paper

- **B1 [2]** Use one normalisation.
  - Write every bound on Kλ_d(n), with K = C(n,d), and define τ_d := d!σ_d ∈ (0,1].
  - Headline values: Bang gives 1, (a) gives 46/45, Corollary 4.7 gives κ_d, the conjecture is π/2, and the upper bound is π/(2τ_d).
  - This touches the abstract, the Main Theorem, Conjecture 1, the Barrier Theorem, Table 1, Corollary 4.7 and §7. (R6.1, R1.16, R1.19)
- **B2 [3]** Tell each thing once. Keep the computer proof of λ₃(4) in three places: the abstract, a 4-sentence §5.3 and Appendix C.
  - Near-central barrier: drop the repeats in §5.2 and §7.
  - The square for n=4: keep Remark 4.10 and §7.
  - λ₂(5): keep §7.1 only.
  - Grid for flats: keep Appendix D only.
  - Cluster picture: keep §1.2 and §2.2.
  - (R6.4, R1.9, R4.5, R5.1)
- **B3 [3]** Long sentences and causal chains.
  - Apply R7.29: the 15 worst sentences, with splits.
  - Use one reason per sentence, start with "Since", and split at each ";".
  - Take proofs out of parentheses.
  - (R7.29, R7.30, R6.10, R3.34)

### Section 1

- **B4 [2]** Cut the introduction to about 4 pages and reorder it: problem and notation → Bang and pencils → conjectures → cluster idea with the definitions of p_d and σ_d → Main Theorem → Barrier Theorem → related work → roadmap.
  - Delete the "three questions" paragraph and the duplicate cluster preview.
  - "Status, flats and other bodies" becomes two sentences; its remaining material goes to Remark 5.3 and §6.
  - (R6.2, R1.6, R1.7, R1.9)
- **B5 [2]** Unpack the Main Theorem.
  - (b) holds one limit, three bounds on σ_d and a parenthetical justification. Split it into a statement plus a sentence on σ_d.
  - Cut the "Part (a) is Proposition 4.6 …" paragraph to one line of pointers.
  - R6.3 has replacement text (in the Kλ normalisation). (R6.3, R1.8, R1.22)
- **B6 [4]** The Barrier Theorem (b) has three alternative hypotheses joined by "or". Replace them by one: "at most o(n_i^{d/2}) spanned hyperplanes are farther than δ from the centre". Then add: "This holds if at most o(√n_i) points are farther than δ."
  - Use the items (i)–(iii) if the three cases are kept.
  - (R6.5, R1.2, R7.4, R3.6)
- **B7 [2]** The "By contraposition, for every ε₀>0 there is η₀ …" paragraph is a 110-word sentence with an inequality chain.
  - In §1 replace it with one sentence.
  - Move the quantitative statement and its proof to a remark after Corollary 4.9.
  - (R1.3, R6.2, R1.38)
- **B8 [2]** Make Table 1 self-contained.
  - Define κ_d, or point to Corollary 4.7.
  - Use one normalisation (B1).
  - Fix the dangling "(π+o(1)) d log d".
  - Give Bang's bound its own column and add a source column.
  - Move the near-central row to the text.
  - Shorten the caption.
  - (R1.4, R6.9)
- **B9 [2]** The Contributions paragraph is one 150-word sentence. Make it a numbered list (R6.2 has text). (R1.11, R6.2)
- **B10 [3]** "According to its zbMATH review" appears three times. Replace these by one sentence at the start of §1.3, then state each result plainly. Coordinate with the pending AI-note wording. (R1.30, R6.2, R7.26)
- **B11 [2]** Rewrite the Frankl–Maehara paragraph in plain words; R6.2 has replacement text. (R1.29, R6.2)
- **B12 [2]** Move the λ₂(5) example (coordinates and file path) from §1.2 to §7.1. Leave one sentence in §1.2. (R1.28, R6.2)

### Sections 2 and 3

- **B13 [2]** In §2.2, explain the mechanism before the formulas: points near E, chords and the chord rule, limiting directions as sums of angles. R2.1 has replacement text. (R2.1, R6.6)
- **B14 [2]** Lemma 2.1:
  - define base points, lifts and affine dependency inside the lemma;
  - display φ_* and R_{E₀};
  - split part (iii);
  - move the remark on scaling c to the proof.
  - Option (R6.6): state Lemma 2.1 for hyperplanes only (j=d−1) and move the general-j version to Appendix D.
  - (R2.2, R2.3, R2.6, R2.10, R6.6)
- **B15 [2]** Lemma 2.2: itemise (a)–(c), and state only the conclusion, without repeating the set-up paragraph. (R2.4, R6.4)
- **B16 [2]** Give §3 an opening paragraph that recalls p_d, σ_d and seeds and gives the role of each result.
  - Label the hypotheses of Lemma 3.3 as (H1)–(H3).
  - Say what n₀² ≤ N does.
  - (R2.5, R2.7, R7.27)
- **B17 [2]** Remark 3.5 uses Main Theorem (b) before its proof. Move it after the proof and shorten it to two or three sentences.
  - Itemise the proof of Main Theorem (b).
  - (R2.8, R2.9, R6.8)

### Section 4

- **B18 [2]** Give §4 a three-step roadmap: Bang's sign vector, two second moments, contradiction. Display the master inequality chain at the start of §4.2, not inside a proof. (R3.1, R3.3)
- **B19 [3]** Separate the definitions from the statements.
  - Put the orientation, ψ_H and the symmetry under −v into a paragraph before Lemma 4.2.
  - Drop the tilt γ: use Σcos ψ_F ≥ 1/ε directly (R3.2).
  - Merge the two standing-assumption paragraphs.
  - Make Lemmas 4.2–4.5 self-contained, without "as above".
  - Define θ_{n,d} once.
  - (R3.2, R3.18, R3.35, R6.7, R7.3)
- **B20 [2]** "Localisation" is an unnumbered paragraph cited three times. Make it a numbered lemma. (R3.4, R6.7)
- **B21 [2]** In §4.3, give the intuition for w_ε and define "width".
  - Use one name: w_ε, not also f_ε.
  - Move the properties of w_ε out of the statement of Proposition 4.8 into a lemma.
  - (R3.5, R3.17, R6.5)
- **B22 [2]** Barrier Theorem proofs:
  - keep one proof of (a) and drop the 7-line "(Alternatively, by compactness…)";
  - split the proof of (b) into steps;
  - unpack the three-class sentence in the proof of Corollary 4.9;
  - motivate Corollary 4.9, or move it next to Open Problem 4.
  - (R3.6, R3.7, R3.8, R3.19, R6.5)

### Section 5

- **B23 [2]** §5.1: put the reduction first (six arcs → sine products → linear conditions).
  - Say that (5.1) is (5.2) with c = τ/2.
  - Put the sine-product bound before Lemma 5.1.
  - State the rule for choosing k in Lemma 5.1's case split.
  - (R4.1, R4.2, R4.17, R4.24, R6.8)
- **B24 [2]** The labelling paragraph of the proof of Proposition 5.2 is overloaded. Shorten it to the interleaving statement and the labelling, and keep the degenerate endpoints in one sentence. (R4.6, R6.8)
- **B25 [1]** §5.2 order:
  - say what caps are and why before Δ, χ, W_K and admissibility;
  - define C(c,τ) early;
  - give the labelling a geometric meaning;
  - motivate Lemma 5.4(b) and Step 1 of Lemma 5.6;
  - consider placing Lemma W after the caps.
  - (R4.3, R4.4, R4.9, R4.10, R4.23)
- **B26 [3]** Rewrite §5.3 as a short list of tests, each with a one-line meaning. Mention degenerate sets, and why D is a box. R6.4 has replacement text. (R4.5, R5.1, R6.4)
- **B27 [2]** Remark 5.3 "Equality cases" is overloaded and its title overclaims. Keep the three equality configurations in two sentences, and shorten or move the T_ℓ verification. (R4.13, R6.8)

### Sections 6–7 and the appendices

- **B28 [3]** §6:
  - open with one sentence saying the section is self-contained and determines only the exponent;
  - state the setup cleanly;
  - put the hypotheses into Theorem 6.1 (A6);
  - move the grid paragraph to Appendix D.
  - (R5.5, R5.6, R5.7, R6.4)
- **B29 [2]** §7: make each open problem a single question with at most one sentence of context.
  - Move the commentary of Problems 1 and 4 out of the list, and cut Problem 4 to (i), (ii) and one sentence.
  - Move Problem 5.
  - Give the §7.1 computations their own section, or merge them with Appendix C.
  - (R5.8, R5.9, R5.17, R5.24, R6.8)
- **B30 [1]** Appendix C:
  - add a test table (name, meaning, conclusion) in the Outline;
  - gather (F), (N) and (O1)–(O3) in one list;
  - number the normalisation steps;
  - state the rounding rule exactly.
  - (R5.1, R5.2, R5.3, R5.10, R5.13)

## C. Local clarity, notation and English

- **C1 Renames.**
  - m₀ → \bar t (R3.12, R7.5) [2]
  - δ_H, δ_F → Δ_H or e_H, against the Barrier δ (R3.11, R6.9, R7.44) [3]
  - η₀ → δ₀, against the moment-curve η (R7.10)
  - n₀(d,ε₀) → n₁, against the seed size n₀ (R7.11)
  - τ := t_k in Lemma 5.1 → α, against the cap levels τ_k and τ_H (R7.13, R4.18) [2]
  - the threshold w in Lemma 4.3 → a (R6.9, R7.14) [2]
  - sin(π/(2K)) → s_K in §5.2 and Appendix C (R6.9, R7.12) [2]
  - P_k → Q_k in §5.1 and Figure 3, against the point sets P (R7.15). This needs a figure change.
  - the grid G → Γ_M in Appendix D (R6.9)
  - μ in the proof of Lemma 2.1 → κ′ (R6.9)
  - c has three names, and two index conventions clash (R2.25)
  - Appendix C letter clashes (R5.39)
- **C2 [3]** Remove duplicate definitions:
  - β_k, Φ_j and ℓ_j (R4.11, R7.17);
  - "level", which is also used in a second sense (R7.23);
  - "window", which is defined and then dropped (R4.28).
  - Check β_k for definedness before it is used (R4.36).
- **C3** Abstract wording (R1.12).
- **C4 [2]** Split the plank-definition sentence and the Tarski/Bang sentence (R1.13, R1.15, R6.10). "Width" is used but only "half-width" is defined (R7.34).
- **C5 [2]** Figure 1 caption: say what is seen, and move the parameters to Corollary 2.3. R6.9 has text. (R1.21, R6.9)
- **C6 [2]** Proposition 4.6:
  - give a decimal version of the arithmetic;
  - move the certificate URL out of the proof;
  - in l. 769 replace "fails" with a precise phrase.
  - (R3.15, R3.24, R3.26, R6.7)
- **C7 [2]** Lemma 4.1: drop "numbered as in arXiv:2203.05540v2" and take the short proof out of parentheses. (R3.20, R6.7)
- **C8 [2]** §6 remarks:
  - delete the Gamma aside in Remark 6.2;
  - cut the ellipsoids Remark 6.3 to one sentence;
  - make "The ball." a one-line remark.
  - (R5.21, R5.33, R5.34, R6.8)
- **C9** §2–3 local fixes:
  - Proposition 3.1 title and unused seed elements (R2.15);
  - Lemma 3.2 attribution and first sentence (R2.17, R2.18);
  - the statement and the proof order of Corollary 2.3 (R2.13, R2.14);
  - "closer to 1" (R2.21);
  - Step 3 chain of Proposition 3.4 (R2.20, R2.22);
  - "(repetitions do not affect ρ)" (R2.31);
  - "the j-flat of the y_i" (R2.28).
- **C10** §4 local fixes:
  - the claim buried in the Lemma 4.3 proof, and L_H, U_H (R3.9, R3.30);
  - the order of Lemmas 4.3/4.4 against the roadmap (R3.10);
  - the Corollary 4.7 proof (R3.16) and its κ_d phrase (R3.25);
  - Proposition 4.8 parentheses (R3.22);
  - "at most X ≥ 0" (R3.23);
  - Remark 4.10, first and last sentences (R3.31, R3.32);
  - the §4.2 title, which hides Main Theorem (a) (R3.33).
- **C11** §5 local fixes:
  - Lemma 5.5 is titled "caps" but has none in its statement (R4.12);
  - say what (5.3) means (R4.8);
  - the off-by-one in the hyperplane indices (R4.15);
  - the wording of Proposition 5.2 (R4.16);
  - a, b, c inside a proof that uses c_k (R4.19);
  - "exactly in an explicit neighbourhood" (R4.20);
  - dist(X,YZ) (R4.34), W versus W₄ (R4.32), μ (R4.33);
  - K = d+1 (=C(d+1,d)) (R4.30);
  - "Three points of 𝒯" (R7.39);
  - other parentheticals (R4.26, R4.27, R4.35).
- **C12** §6–7 and appendix local fixes: R5.11–16, R5.18–20, R5.22–23, R5.25–32, R5.35–38, R5.40.
- **C13 [2]** Delete "For parallel chords … see Pilatte"; nothing uses it. (R1.33, R6.2)
- **C14** English details:
  - hyphenation: nonnegative, noncollinear (R7.36, R1.37);
  - ordinals: kth or k-th, used consistently (R7.37);
  - "d-sets" → "d-subsets" (R7.35);
  - the single "i.e." → "that is" (R7.38);
  - the comma after "in particular" (R7.43);
  - box "half-widths" → "half-sides" (R7.40);
  - "in Lemma" → "as the data of Lemma" (R7.31);
  - "from above" is ambiguous (R7.28);
  - the "which" antecedent in Appendix C (R7.25);
  - dangling modifiers (R7.33);
  - stacked parentheticals (R7.32).
- **C15** In §1:
  - the subsection title (R1.10);
  - the covering-radius sentence (R1.14);
  - parallel spanned hyperplanes (R1.17);
  - pencils and central hyperplanes (R1.18);
  - "extremal pencil" (R1.20);
  - "It is proved in Section …" (R1.27);
  - the additive-bases paragraph (R1.31, R1.32);
  - "the Main Theorem (a)" style (R1.36).
  - Remind the reader what K is in §4 (R7.16).
  - Rename the half-width t (l. 57) to ε (R7.21), and do not use m in §6 before it is defined (R7.22).

## D. Author decisions, figures and protected text

- **D1** Lemma 3.3 assumes d≥3, but the proof does not seem to use it (R2.19). This needs a mathematical check before it is removed.
- **D2** Construction Theorem: R6 would drop it as a named theorem, while R1 would put it first in §1.2.
- **D3** Section order: R6 asks whether the lower bounds (§4) should come before the constructions.
- **D4** Move routine verifications out of the text (R6.8):
  - the Lemma 3.2 table to Appendix B or the repository;
  - the proof of Proposition 3.4 to Appendix B;
  - the case analysis of Lemma 5.1 to an appendix;
  - the T_ℓ check of Remark 5.3 to the repository.
- **D5** Figures:
  - regenerate Figure 2 (A2);
  - Figure 3 if P_k→Q_k;
  - simplify the left panel of Figure 1 (R6.9);
  - possible new pictures for §4.1–4.2 (R3.14) and §5.2 (R4.24).
- **D6** Protected text, not to be edited without the author:
  - The TODO next to the AI note (around l. 1761) lists stale labels ("uniform", "farpoints", "heights").
  - R6.8 suggests moving the per-reference provenance in the AI note to the repository; this goes with the pending AI-note wording.
  - The author TODO comments in §1.3 must go before submission (R1.34).
  - macros.tex l. 15–17 (R1.35) is not to be edited.
- **D7** Renumbering: B20, B21 and D2 change the theorem numbers, so the cross-references in §7, the appendices and the certificates' READMEs need checking.
