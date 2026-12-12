# E3: chunk c3 (§4, original lines 586–896)

File: `rd/E3/override_c3_lower.tex`.

## Items

- **A5**: done. s_H, τ_H, Δ_H, t̄ and the F-versions are defined once, in one display plus one paragraph at the start of §4.2. They are defined before any use, and the duplicate roadmap sentence is gone.
- **A11** (q in Lemma incidences, R3.29): done. Added "this choice makes the terms A_F cancel after summation".
- **B1** (§4 in the K normalisation): done.
  - Prop. alld no longer has "hence n^dλ ≥ 46/45 d!".
  - Cor. bang-large-n is stated only for Kλ.
  - Barrier (b) proof and Cor. barrier use K_i = C(n_i,d), with conclusions liminf K_iρ ≥ (π/2)√(1−δ²) and liminf K_iρ ≥ π/2.
  - Remark square: the last sentence ("on the scale of Conjecture 1 … 16h ≈ 4.044") is dropped. See Cross-chunk notes.
- **B3**: done throughout. Sentences are split, causal "As" became "Since", parenthetical proofs are removed, and the Lemma 4.1 reproof is taken out of parentheses.
- **B6**: done. The proof of the new (b) (one hypothesis, K normalisation) is in Steps 1–4. It ends with a paragraph "The two consequences stated after the theorem", which proves the o(√n_i)-points and limsup δ_i ≤ δ versions. The "in particular … every δ" clause is replaced by one sentence: near-central (δ=0) gives liminf K_iρ ≥ π/2, which Table 1 and Open problem 1 use.
- **B7**: done. New Remark `rem:barrier-contra` after Cor. barrier, in the G1/G2 form with δ_0, n_1 and c. It has a full proof: (a) for bounded n, (b) for n→∞, and K sin(π/(2K)) < π/2.
- **B18**: done.
  - The §4 roadmap is run-in (1)–(3), not an enumerate, to save space.
  - The master chain is displayed at the start of §4.2 as `\eqref{c3:chain}`, with which lemma gives which inequality.
  - §4.2 is retitled "Two second moments and the proof of the Main Theorem (a)", and Prop. alld has the title [Main Theorem (a)] (R3.33).
- **B19**: done.
  - The tilt γ is dropped: eq:tilt is now Σ_F cos ψ_F ≥ 1/ε. The chain is checked and the bound eq:sm-tilt is identical: K−1/(Kε²) = K(2z−z²) with z = 1−1/(Kε). γ, eq:tilt, eq:sm-tilt and lem:tilt are cited nowhere outside c3 (grep of ORIGINAL). The labels are kept on the corresponding displays and lemma.
  - Orientation, ψ_H and heights are defined in one paragraph before Lemma tilt. The orientation convention is removed altogether, because τ_H = m_H⟨u_H,v⟩ and s_H do not depend on the sign of (u_H,m_H).
  - The standing assumptions are merged into one paragraph, with n > d ≥ 2, K and θ_{n,d} defined once.
  - Lemmas localisation, incidences and two-caps are stated "for every unit vector v", and Lemma second-moment is fully self-contained.
- **B20**: done. New `\begin{lemma}[Localisation]\label{lem:localisation}` with parts (i) and (ii) and its own proof. The citations are now "Lemma localisation(i)/(ii)".
- **B21**: done.
  - w_ε is defined in the §4.3 intro, with the intuition sentence and the definition of width; "f_ε" is gone.
  - Its properties form the new `Lemma c3:width`. Part (ii), the mean-value form, was previously derived inline three times.
- **B22**: done.
  - (a) now has one proof (via Prop. nearcentral).
  - (b) is in steps.
  - The three classes in Cor. barrier are unpacked as (1)–(3).
  - Cor. barrier is now after the Barrier proof, with its own proof and a one-sentence motivation.
- **C1**: done. m_0 → \bar t, δ_H/δ_F → Δ_H/Δ_F, threshold w → a, and f_ε/f_i → w_ε/w_i. To keep a free in Lemma two-caps, the localisation proof no longer uses a = cos ψ_H; it writes ⟨u,v⟩.
- **C6**: done. The arithmetic is now decimal and checkable by hand:
  - ε < 46/135 < 0.342;
  - ε²+2ε³ < 0.117+0.081 < 0.2;
  - RHS > 0.8/18 = 2/45;
  - LHS < 91/2070;
  - 91·45 = 4095 < 4140 = 2·2070.

  Every bound was checked with Fractions, in `python3 -I -B` on the script /tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/e3/check_e3.py; all checks passed. The URL is removed, leaving one sentence: "This step is also checked in exact arithmetic (Section sec:comp)". "Fails for 1/44" is replaced by R3.24's wording, also checked exactly: 89/1980 > (1−r²−2r³)/18 with r = 15/44.
- **C7**: partly done. The parenthetical reproof is gone, and the sign-lemma argument is now the proof. "numbered as in arXiv:2203.05540v2" became the locator `\cite[Lemma~2.5 of arXiv:2203.05540v2]{Verreault}`, so the version is kept. The bib entry for Verreault, in the protected c6, gives no version, and dropping it would make the lemma number ambiguous.
- **C10**: done. R3.9 is applied as the intuition paragraph before Two balls plus the Claim/Proof-of-claim structure; R3.9's "Squaring and summing … ≈1/(6ε)" sentence was cut for length. R3.10, R3.16, R3.25, R3.22 (partly; see below), R3.23, R3.31/32 and R3.33 are applied.
- **C14**: done in the chunk: "in particular" without a comma, "jth", "nonnegative".
- **R3 1–35**: all done, except as follows.
  - R3.13 (symbol table): skipped. The definitions are now one display and one paragraph, and the paper must shrink.
  - R3.14 (figure): skipped, since figures are D5, an author decision.
  - R3.22: partly done. The triangle-inequality aside is shortened but keeps "with equality along a great circle", which the argument needs. The d=2 sentence is kept as a plain sentence, not a parenthetical: whether GKP Cor. 1.15 covers d=2 cannot be checked without the paper (CLAUDE.md rule 3).
  - R3.21: the "maximum exists" remark is moved into the proof.
- **R6.5**: done. The (b) statement is replaced, and one proof of (a) is kept: via Prop. nearcentral, which is shorter than the compactness/zone-theorem argument (about 4 lines against 7). R6 preferred the compactness proof, R3 the other; the shorter one was chosen. R6.5's "move Cor 4.9 to §7" is not done, since the task says to keep it in §4. The w_ε properties are now a lemma.
- **R6.7**: done (tilt paragraph, merged standing assumptions, θ once, Localisation numbered, decimal arithmetic, no URL, Lemma 4.1).
- **R7**: done.
  - 3 (self-contained lemmas), 5, 6, 14 (as a, per G4), 16 (K in the standing paragraph), 23, 44.
  - 29.8 and 29.14 (both rewritten), 30.3 and 30.4, 32 (the line 826 parenthetical), 43 (line 603).
  - 45: a_i, a point count, renamed k_i.

## Changed proofs and statements (for the referee)

- **lem:bang.** Wording only. The proof is the same flip argument, now the main text rather than a parenthetical. "The maximum exists by compactness" moved into the proof.
- **lem:tilt.**
  - The statement changed. Old: there is v with Σ_{F indep}|⟨u_{H(F)},v⟩| ≥ 1/ε, so Σγ_F ≤ K−1/ε, and −v has the same property. New: there is v with Σ_F cos ψ_F ≥ 1/ε, where cos ψ_F = |⟨u_{H(F)},v⟩| for independent F and 0 for dependent F. This is equivalent to the old (4.1).
  - The −v clause is dropped, because nothing uses it now.
  - Definitions changed: there is no orientation convention, and ψ_H is the angle between v and the normal line, with cos ψ_H = |⟨u_H,v⟩|.
- **lem:localisation (new label; was the paragraph "Localisation").** Same claims, now (i) and (ii). The proof uses the signed ⟨u,v⟩ in place of a = cos ψ_H under the orientation. It needs |v−⟨u,v⟩u|² = 1−⟨u,v⟩² = s_H², t(c_H) = m_H⟨u,v⟩ = τ_H, and |t(y)−t(y')| = |⟨u,v⟩|·|⟨y,u⟩−m_H| ≤ ε. For dependent F the proof says τ_F = 0 and s_F = 1.
- **Definitions in §4.2.** τ_H := m_H⟨u_H,v⟩, which equals the old m_H cos ψ_H under the old orientation and is sign-independent; s_H = sin ψ_H. Δ_H, Δ_F and t̄ are renames.
- **lem:incidences.** Stated "for every unit vector v", which was true and used before but implicit. It is now placed before Lemma two-caps, so the numbering changes. The proof is the same, plus the remark on q.
- **lem:two-caps.**
  - Stated "for every unit vector v".
  - The U_H half is now "the claim applied to −v". Under −v, s_H is unchanged, and the heights, t̄, τ_H and Δ_H change sign, so L_H and U_H swap; no orientation or Lemma tilt is needed.
  - Otherwise the proof is the same: w→a, m_0→t̄, δ→Δ.
- **lem:second-moment.**
  - The statement is self-contained: n > d ≥ 2, P, ε, K and θ are restated.
  - Proof, "Tilts" step: s_F² = 1−cos²ψ_F for every F (dependent F: s_F = 1, cos ψ_F = 0), and by Cauchy–Schwarz Σcos²ψ_F ≥ (Σcos ψ_F)²/K ≥ 1/(Kε²). So Σs_F² ≤ K−1/(Kε²) = (1/ε)(Kε−1/(Kε)), which is exactly the old eq:sm-tilt.
  - The conclusion is now stated as the chain eq:c3:chain.
- **prop:alld.** The statement drops "hence n^dλ_d(n) ≥ (46/45)d!" (G1). The proof's arithmetic is now decimal bounds; see C6. The logic is unchanged.
- **cor:bang-large-n.**
  - The statement drops the n^d/d! form (G1), and κ_d is now "the positive root of x−1/x = …".
  - The proof has the same argument, reorganised. It now states explicitly that 1−4K⁻²−16K⁻³ ≥ 1/2 for K ≥ 4.
- **c3:width (new lemma).**
  - (i) w_ε is nondecreasing on [0,1−ε], nonincreasing after, and 0 ≤ w_ε ≤ 2 arcsin√ε. This is the old last sentence of Prop. nearcentral and the last paragraph of its proof.
  - (ii) is new as a statement: for ε > 0 and 0 ≤ μ < 1−ε, w_ε(μ) = 2ε/√(1−y²) with |y−μ| < ε, by the mean value theorem on [μ−ε,μ+ε] ⊂ (−1,1). It was used inline before, in (b) and Cor. barrier.
- **prop:nearcentral.**
  - The statement keeps only the covering inequality; the w_ε properties moved to c3:width, and the parenthetical "(in particular, if the hyperplanes have covering radius at most ε)" was dropped.
  - The proof is the same.
- **Barrier Theorem proof.**
  - (a) has only the proof via Prop. nearcentral; the "Alternatively, by compactness" proof is deleted.
  - (b) proves the new G2 statement: one hypothesis, K_i normalisation, conclusion liminf K_iρ ≥ (π/2)√(1−δ²).
    - Step 3 uses K_i ≥ (n_i/d)^d to get h_i√ε_i → 0; before, n_i^dε_i was bounded directly.
    - Then come the proofs of the two consequences (points; limsup δ_i ≤ δ) and the near-central π/2 sentence.
- **cor:barrier.** The conclusion changed from liminf n_i^dρ ≥ (π/2)d! to liminf C(n_i,d)ρ ≥ π/2. These are equivalent, since n^d/(d!C(n,d)) → 1. It has its own proof (the same argument), which bounds h_i'w_i(1−c_0) by (const)·h_i'/K_i.
- **rem:barrier-contra (new).** Statement: for ε_0∈(0,1) there are δ_0, c > 0 and n_1 such that every n-point P (n > d) with ρ(P) ≤ (1−ε_0)sin(π/(2K)) has a spanned hyperplane farther than δ_0 from the centre, and at least cn^{d/2} of them if n ≥ n_1. Also: since K sin(π/(2K)) → π/2, the hypothesis holds for large n when Kρ(P) ≤ (1−2ε_0)π/2.
  - The proof is by contradiction along sequences.
  - Step 1: for bounded n, a constant subsequence and Barrier (a); for n_j → ∞, Barrier (b) in the "within δ_j" form with δ = 0, against Kρ ≤ (1−ε_0)K sin(π/(2K)) < (1−ε_0)π/2.
  - δ_0 is then decreased so that √(1−δ_0²) > 1−ε_0.
  - Step 2 uses Barrier (b) with δ = δ_0.
  - Compared with the deleted §1 paragraph, the hypothesis is now multiplicative ((1−ε_0) sin(π/(2K))) and in the K normalisation, as GLOBAL G2 suggests. The old version had ρ ≤ sin(π/(2(d+1)))−ε_0, or n^dρ ≤ (π/2)d!−ε_0. For fixed d and n = d+1 the two are equivalent up to renaming ε_0. For large n the new form is the K-normalised analogue, not literally the old statement.
- **rem:square.** The proof is unchanged (wording, split sentences). The last sentence is deleted; see Cross-chunk notes.

## New labels and removed environments

- New:
  - `lem:localisation` (lemma);
  - `rem:barrier-contra` (remark with proof);
  - `c3:width` (lemma on w_ε);
  - equations `c3:chain`, `c3:loc`, `c3:weps`, `c3:barrier-sum`, `c3:split` and `c3:contra-hyp`.
- All old labels are kept: sec:lower, sec:bang, lem:bang, lem:tilt, eq:tilt, sec:alld, lem:two-caps, lem:incidences, lem:second-moment, eq:second-moment, eq:sm-tilt, prop:alld, cor:bang-large-n, sec:barrier, prop:nearcentral, cor:barrier and rem:square.
- Removed:
  - no labelled environment;
  - the "Alternatively, by compactness" proof of (a);
  - the proof environment titled "Proof of the Barrier Theorem and Corollary", now two proofs.
- Theorem numbers change. Lemma incidences now precedes Lemma two-caps, and three new numbered items (Localisation, Lemma c3:width, Remark barrier-contra) were added. Other chunks cite by `\ref`, so nothing breaks.

## Cross-chunk notes

- **E1, §1 "Part (a) follows from the zone theorem by compactness" (l. 175).** §4 no longer contains the compactness proof; (a) is proved via Prop. nearcentral, that is, GKP. E1 should write "we derive both parts from …[GKP] via Proposition nearcentral", or keep the zone-theorem remark as an unproved aside.
- **E1, Barrier Theorem statement.** My proof uses n_i-point sets with n_i → ∞; K_i = C(n_i,d) is defined in the proof. The proof refers to "the two consequences stated after the theorem": the points version, and the limsup δ_i ≤ δ version. Please state them in that order.
- **E1, Main Theorem (a).** Drop "hence n^dλ_d(n) ≥ 46/45 d!" (G1). Prop. alld no longer states it.
- **E1, contraposition paragraph.** It is deleted per G2. Remark rem:barrier-contra uses δ_0, n_1 and c. It does not contain the inequality n^d sin(π/(2K)) ≥ (π/2)d!, because under G1 the relevant fact is K sin(π/(2K)) < π/2.
- **E5, Open problem op:dim (l. 1413–1416).** It says Conjecture 1 is "true … for the clusters of Section 2 at fixed n as s→0, by part (a) and the inequality n^d sin(π/(2C(n,d))) ≥ (π/2)d! of Section 1". That inequality lived in the deleted contraposition paragraph. Under G1 it is no longer the right comparison: K sin(π/(2K)) < π/2 for every K. So the fixed-n cluster remark does not support Conjecture 1 in the K normalisation. R6.4 already asks to drop this parenthetical; please drop it.
- **E5, Open problem op:stability.** The hypothesis "n^dρ(P_n) − n^dλ_d(n) → 0" should become K-normalised. "Corollary cor:barrier gives the lower bound of Conjecture 1" still holds.
- **E5, §7.1.** List `certificates/second_moment/` (check_one_case.py) there. That script checks the exact fractions (1980043/2460375 etc.), which the paper no longer prints. It still confirms the step, so the paper says only "This step is also checked in exact arithmetic (Section sec:comp)".
- **E5 and the author, the Verreault bib entry in c6 (protected).** Consider adding "arXiv:2203.05540v2 (the numbering cited)", as the GKP entry does. The cite in §4 now carries "Lemma 2.5 of arXiv:2203.05540v2" as its locator.
- **E1, Table 1.** The near-central lower bound π/2 (K normalisation) is now stated at the end of the Barrier (b) proof ("For near-central sequences (δ=0) …").
- **E1, Remark square.** The duplicate square text in §1 can point to Remark rem:square. In the K normalisation, the deleted sentence would read Kρ = 6h ≈ 1.516 against 6 sin(π/12) ≈ 1.553 (floating point). Both are below π/2, since K sin(π/(2K)) < π/2 for every K, so the old comparison "beats six central lines but not π" no longer makes sense. Nobody should reintroduce it in §1.

## Problems found

- No mathematical error was found.
- One point for the referee: the Prop. nearcentral proof relies on [GKP, Def. 1.14 and Cor. 1.15]. The original kept a separate elementary argument for d = 2, and so does the new text. I could not check whether GKP's corollary covers d = 2, and R3 claims it does without a source.
- None of the changed proofs has been refereed yet (CLAUDE.md rule 6). The new Remark rem:barrier-contra and the restated Barrier (b) proof especially need the referee.

## Build

`assemble.sh E3`: exit=0, overfull=0, pages=36. There are no undefined references; the new labels are defined in this chunk.

The baseline with all original chunks is 35 pages; in it §5 starts on p. 17, and with this override on p. 18. The net growth of about ⅓ page comes mostly from the new Remark rem:barrier-contra and its proof, which replaces about 8 lines that E1 deletes from §1, and from the itemised barrier steps.
