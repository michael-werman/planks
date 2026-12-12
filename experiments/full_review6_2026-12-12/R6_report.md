# Referee report R6: clarity and readability

**Paper:** "Planks through points: covering by spanned hyperplanes" (W1_main_short.pdf, 35 pp.)
**Scope:** how the paper reads, page by page, for a discrete geometer reading it cold. I read the whole PDF in order, using the text extraction for formulas the PDF render made hard to check. I spot-checked several computations (Lemma 3.2's sums cover Z_56; 1 − r² − 2r³ = 1980043/2460375 for r = 46/135; h = 0.25272 and 16h = 4.0436 in Remark 4.10; the constants after Proposition 5.7; the inscribed-simplex distances on p. 2; the inequality chain in the contraposition paragraph on p. 4). All of them are correct. I found no mathematical error. The only factual slip is the label mismatch in Figure 2 (item 9 below).

---

## Overall verdict

The mathematics seems sound and the proofs are complete. The reading experience is much worse than the content deserves. A reader who starts the paper cold meets:

- a 6.5-page introduction that states three named theorems, two conjectures and a five-row table, and points forward to most sections;
- three different normalisations of the same quantity;
- a first technical lemma (Lemma 2.1) stated for general j-flats, when the hyperplane case is all the first five sections need;
- proofs written as long "As …, …; as …, so …" chains with nested parentheses;
- the same material told three to five times: the computer proof, the near-central barrier, the square for n = 4, the λ₂(5) example and the grid construction.

The core story fits on one page, but the reader has to dig it out. **Recommendation: major revision for presentation.** The aim is about 25 pages including references and appendices, mainly by cutting and by moving routine verifications to appendices. No new material is needed.

---

## Top 10 recommendations (ordered by impact on the reader)

### 1. Use one normalisation throughout: Kλ_d(n), with K = C(n,d)

The paper currently uses three normalisations:

- C(n,d)λ_d(n) in Main Theorem (a) and the abstract;
- n^d λ_d(n) in Main Theorem (b), Conjecture 1, the Barrier Theorem and Section 7;
- n^d λ_d(n)/d! in Table 1 and Corollary 4.7.

Each comparison makes the reader convert between them. For example, p. 3 has "C(n,d)λ_d(n) ≥ 1 + 1/45; hence n^dλ_d(n) ≥ (46/45)d!", and Corollary 4.7 has "(equivalently, lim inf_n C(n,d)λ_d(n) ≥ κ_d)". Asymptotically Kλ_d(n) = n^dλ_d(n)/d!·(1+o(1)), so nothing is lost by switching.

**Fix.**

- Write every bound as a bound on Kλ_d(n). The headline numbers then become: Bang gives 1, Main Theorem (a) gives 46/45, the asymptotic lower bound gives κ_d, the conjecture is π/2, and the asymptotic upper bound is π/(2τ_d).
- Define τ_d := d!σ_d ∈ (0, 1] (the "efficiency" of restricted additive bases). This removes every "σ_d d!" and "π/(2σ_d d!)" in the paper.
- Conjecture 1 becomes "lim inf_n Kλ_d(n) ≥ π/2".
- In Table 1, rows 1–2 become one row in the unit "Kλ", with the d = 2 values in a column or a footnote.
- Delete the sentence on p. 2 "as K ∼ n^d/d! for fixed d, we normalise by n^d, and Bang's bound gives n^dλ_d(n) ≥ d!".

### 2. Cut the introduction to about 4 pages and fix its order

Currently §1 reads: notation → Bang/pencils → "three questions" (with forward pointers to theorems not yet stated) → conjectures → a construction preview split by Figure 1, which defines p_d and σ_d mid-paragraph → Main Theorem → Barrier Theorem → contraposition → "Status, flats and other bodies" → Table 1 → §1.2 (construction again, seeds, the Construction Theorem, λ₂(5)) → §1.3. There is no roadmap paragraph.

**Fix (order):** problem and notation → Bang's bound and pencils → the two conjectures → the cluster/moment-curve idea and the definition of p_d, τ_d (current §1.2, shortened) → Main Theorem → Barrier Theorem → related work → a 4-line roadmap. Specific changes:

- **p. 2, "We ask three questions … (Section 1.2)."** Delete this paragraph. Replace the section pointers with a roadmap at the end of §1: "Section 2 gives the cluster constructions, Section 3 the additive bases and Main Theorem (b), Section 4 the lower bounds and the Barrier Theorem, Section 5 the simplices, Section 6 the flats and other bodies, and Section 7 open problems and the computations."
- **pp. 2–3, "Our constructions put the points near a (d−2)-flat … (Proposition 3.1(c))."** Delete this paragraph and move the definitions of p_d(n) and σ_d (τ_d) into §1.2. §1.2 already explains clusters; the paragraph is a duplicate preview.
- **p. 4, "By contraposition, for every ε₀ > 0 there is η₀ … with c = c(d, ε₀) > 0."** This is a 110-word sentence with an inequality chain nested in parentheses. Replace it with: "So a configuration beating either conjectured bound must have spanned hyperplanes bounded away from the centre (Corollary 4.x)." Move the quantitative statement and its proof (sin x ≥ x − x³/6 etc.) to §4.3 as a numbered corollary.
- **p. 4, "Status, flats and other bodies."** Cut it to: "Conjecture 1 is open even for d = 2, and Conjecture 2 for d ≥ 4 (Table 1). For spanned j-flats in a compact body Ω the optimal covering radius has order n^{−(j+1)/(d−j)} (Theorem 6.1)." The remark about three kinds of extremal triangles belongs in Remark 5.3. The sentences on R_{d−1}(Ω), (6.1) and ellipsoids belong in §6.
- **p. 6, the λ₂(5) example.** The 10⁻¹² coordinates and the file path `certificates/lambda2_five/cert_lambda2_five.py` should not be in an introduction. Move both to §7.1. In §1.2 keep one sentence: "Clusters on a circle are not always best: a five-point cluster off a circle gives λ₂(5) ≤ 0.1705 < sin(π/18) (Section 7.1)."
- **p. 6, "(As these points are not on a circle, this does not answer the question above.)"** "The question above" is two paragraphs back. Write: "This does not settle whether angles with unequally spaced d-sums can beat π/p_d(n), since the five points are not of the form of Lemma 2.2."
- **p. 5, "For parallel chords and equal sums of angles on conics, see [32, Proposition 2.2]."** Delete; nothing uses it.
- **p. 6, Construction Theorem.** Drop it as a separate named theorem. Two named theorems plus the Main Theorem in four pages is too many. In §1.2 write: "Lemma 2.2 below shows that if the d-sums of distinct θ₁,…,θ_n ∈ (0,π) have largest gap G mod π, then λ_d(n) ≤ sin(G/2); with an additive basis, λ_d(n) ≤ sin(π/(2p_d(n))) for n > d." Update the later references ("Construction Theorem" on pp. 4, 9, 11, 25) to Lemma 2.2 / Corollary 2.4.
- **§1.3, the hedges.** The three "According to its zbMATH review" hedges (pp. 6–7) and "apart from what [12] may contain" (p. 7) should become one sentence at the start of §1.3: "We could not obtain [12], [20] or [22] and rely on their zbMATH reviews." Then state each result plainly.
- **§1.3, the Frankl–Maehara display (p. 6).** It needs three readings. Replace the display and the following sentence with: "Frankl and Maehara [12] study, for n-point sets X ⊂ ℝ^d, how well the directions of the lines spanned by X can approximate every direction. In our language this is the cluster version of our problem for lines (for d = 2, of λ₂(n)). Their review states ρ₂(3) = 1/2, ρ₂(4) = sin 15°, ρ₃(4) = 1/√2, and conjectures that the regular simplex is extremal."
- **Contributions (p. 7).** This is one 150-word sentence with five parentheticals. Turn it into a list:
  "New here: (i) Main Theorem (a) and Corollary 4.7; (ii) λ₃(4) = sin(π/8) (Theorem 5.8); (iii) the bound near the extremal pencil (Proposition 5.7); (iv) the moment-curve construction (Lemma 2.2) and Main Theorem (b), (c) for d ≥ 3; (v) existence and positivity of τ_d, and τ_d ≥ (1+o(1))/(2d log d) (Propositions 3.1, 3.4); (vi) the order of magnitude for flats (Theorem 6.1). The Barrier Theorem is a short consequence of [13, Corollary 1.15]."

### 3. Unpack the Main Theorem

Part (b) currently holds one limit, three bounds on its constant, and a parenthetical justification "(as p_d(d+1) = d+1)". Part (a) has a "hence" clause, and (c) and (d) both concern simplices. A reader also has to look back mid-paragraph for σ_d.

**Replacement text** (using recommendation 1):

> **Main Theorem.** Let d ≥ 2 and K = C(n,d).
> (a) Kλ_d(n) ≥ 46/45 for all n > d.
> (b) lim sup_{n→∞} Kλ_d(n) ≤ π/(2τ_d).
> (c) λ_d(d+1) ≤ sin(π/(2(d+1))), with equality for d = 2 and d = 3 (the latter computer-assisted).
>
> Here τ_d ∈ (0,1] is the density of restricted additive bases (Section 1.2). We show τ_d ≥ d!/(d+1)^{d−1}, τ₂ ≥ 7/9, and τ_d ≥ (1+o(1))/(2d log d) as d → ∞ (Section 3).

Then cut the "Part (a) is Proposition 4.6 …" paragraph to one line of pointers.

### 4. Tell each thing once: remove repetition across sections

| Topic | Where it currently appears | Keep |
|---|---|---|
| Computer proof of λ₃(4) | Abstract; p. 3 after the Main Theorem; Table 1; §5.3 (half a page, with test names DOM/ORD/INF/WIT/WIN and conditions (N), (O1)–(O3), (F) that are defined only in Appendix C); §7 item 2; §7.1 first bullet; Appendix C "Outline", "The computation", "The run"; AI note | Abstract; a 4-sentence §5.3; Appendix C. Merge §7.1's bullet on Theorem 5.8 into Appendix C "The run". |
| Near-central barrier | Abstract; Barrier Theorem + contraposition + Status (pp. 3–4); §4.3 intro; §5.2 first sentence; §7 items 1 and 4 | Abstract; Barrier Theorem; §4.3. In §7 item 1 drop the parenthetical "(…true for near-central configurations by the Barrier Theorem, in particular for the clusters of Section 2 at fixed n as s → 0, by part (a) and the inequality … of Section 1)". |
| Square for n = 4 | p. 2; p. 3 "for (2,4) we do not even know λ₂(4)"; Remark 4.10; §7 item 3 | Remark 4.10 and §7 item 3. On p. 2 keep only "(Remark 4.10)". |
| λ₂(5) ≤ 0.1705 | §1.2; §7.1 | §7.1 only (see 2). |
| Grid construction for flats | §6, "The grid construction" (p. 25, about 15 lines); Appendix D | Appendix D. In §6 keep: "The upper bound (b) uses clusters whose limiting directions form a grid in each of m charts (Appendix D, Proposition D.2)." |
| Cluster picture | p. 2 last paragraph; §1.2; §2 opening; §2.2 opening; the Lemma 2.2 statement | §1.2 and §2.2. Lemma 2.2's statement repeats the paragraph before it ("with weights c^F_k, base points …, lifts a_k = 1/(i − x_k) …"). State only the conclusion. |

**§5.3 replacement text** (pp. 23–24, from "The proof (Appendix C) is computer-assisted." to "No region needs a separate argument."):

> The proof (Appendix C) is computer-assisted. Up to rotation and relabelling, a tetrahedron is a point of a box D ⊂ ℝ⁹ (four offsets and five stereographic coordinates of facet normals). We bisect D and certify each sub-box in exact rational arithmetic: either the box contains no normalised tetrahedron, or ρ ≥ sin(π/8) on the whole box, shown by a common witness point or by Lemma 5.6. At the extremal pencil ρ = sin(π/8) exactly, so a witness point has no margin there. Lemma 5.6 does have margin there, because its condition (5.3) holds at the pencil with slack √2 sin(π/8), so it certifies every small enough box near the pencil.

### 5. Simplify the Barrier Theorem and its proof

- **Part (b) (pp. 3–4).** It offers three alternative hypotheses joined by "or". The proof (p. 16) shows that the second and third reduce to the first. **Replacement:**
  > (b) Let n_i → ∞, 0 ≤ δ < 1, and let P_i ⊂ B^d be n_i-point sets of which at most o(n_i^{d/2}) spanned hyperplanes are farther than δ from the centre. Then lim inf_i K_iρ(P_i) ≥ (π/2)√(1−δ²).

  After it: "The hypothesis holds if at most o(√n_i) points of P_i are farther than δ from the centre." Delete the "in particular … for every δ ∈ (0,1)" clause; it is one line in the proof.
- **Proof of part (a) (p. 16).** It gives two proofs: one via Proposition 4.8, then a 7-line parenthetical "(Alternatively, by compactness: …)". Keep one. The compactness proof via the zone theorem is the one §1 advertises ("Part (a) follows from the zone theorem by compactness").
- **Corollary 4.9.** Its only role is Open Problem 4(i). Move it to §7 as a remark after Problem 4, with "proved as Barrier Theorem (b)". Alternatively, drop it and state the conditional in Problem 4 directly.
- **Proposition 4.8 (p. 15).** The last sentence of the statement ("Here 0 ≤ w_ε ≤ 2 arcsin√ε, and on [0, 1−ε] … is nondecreasing") is a lemma about w_ε, not part of the covering statement. Make it a separate one-line Lemma 4.9.

### 6. Section 2: start with the hyperplane case

Lemma 2.1 (p. 7) is the first technical statement. It is stated for general j: m = d − j + 1, ℝ^{j−1} × ℝ^m, affine dependencies "form a line, spanned by some c", and a 3-line parenthetical about the scaling of c. Its part (iii) carries a second family of data t^F_i, c^F, a^F_i "with the same j and splitting". Sections 2–5 need only j = d − 1, where ϕ* = G/2 is a gap on a circle. The general case is used only in §6/Appendix D.

**Fix.** State and prove Lemma 2.1 for j = d − 1 (m = 2, Ω = B^d), ending with "the covering radius tends to sin(G/2)". Move the general-j, general-Ω version to Appendix D as Lemma D.0, with "the proof of Lemma 2.1 applies verbatim". Also delete the bridging paragraph before Lemma 2.1 ("Lemma 2.1 below, with j = d − 1 and E₀ = …, is the cluster picture …"). It explains a statement the reader has not yet seen.

If the authors keep the general lemma, at least add one sentence before it: "For j = d − 1 (the case used until Section 6) the flats are hyperplanes containing E₀ and w is a vector in the plane E₀^⊥."

**Small clarity point (p. 5).** "the chord rule gives these directions directly". The reader has to work out that the point with parameter θ_k sits at angle π/2 − 2θ_k on the small circle. Either add those words or delete the sentence.

### 7. Section 4: separate definitions from statements and number the tools

- **Lemma 4.2 (p. 12)** defines orientation, ψ_H, the tilt γ_H, γ_F, and the symmetry under −v inside its statement. **Fix:** put a "Tilts" paragraph before the lemma with those definitions. The lemma then reads: "There is a unit vector v with Σ_F γ_F ≤ K − 1/ε (4.1); the same holds for −v."
- **Standing assumptions** are split between p. 12 ("From now on, up to the end of Section 4.2, …") and p. 13 ("Up to the end of Section 4.2, also fix v …"). Merge them into one paragraph.
- **§4.2's first paragraph (p. 13)** defines s_H, τ_H, δ_H, defines them again in words ("Thus s_H is the sine …"), gives a roadmap, then defines s_F, τ_F, δ_F. Keep the verbal definitions and the F-versions. Delete the duplicate roadmap sentence: "Lemma 4.4 below bounds … so for small ε the s_H and δ_H cannot all be small" already appears on p. 12.
- **"Localisation." (p. 13)** is an unnumbered claim used in Lemmas 4.3 and 4.4. Make it "Lemma 4.3 (Localisation)" and renumber.
- **θ_{n,d}** is defined in both Lemma 4.4 and Lemma 4.5. Define it once, before Lemma 4.4.
- **Proposition 4.6 (p. 14)** uses 1980043/2460375, 44286750 and "91 · 44286750 < 1980043 · 2070". **Replacement:** "and 1 − r² − 2r³ > 0.80, Lemma 4.5 gives 91/2070 = 46/45 − 45/46 > Kε − 1/(Kε) > 0.80/18 > 0.0444, which is false, as 91/2070 < 0.0440." Delete "The arithmetic is confirmed exactly by check_one_case.py in certificates/second_moment/ (Section 7.1)." A two-line hand computation does not need a script citation in the proof; §7.1 already lists it.
- **Lemma 4.1 (p. 12)** cites "[39, Lemma 2.5], numbered as in arXiv:2203.05540v2" and then reproves the sign lemma in a parenthesis. Keep the short proof, drop the version-numbering clause, and take the proof out of parentheses.

### 8. Move routine verifications to appendices; cut side remarks

- **Lemma 3.2 table (p. 10).** Nine lines of "15↦27, 22↦34, …" that no reader will check by hand. Replace with: "Direct check (also [18, Table 4]; confirmed in exact arithmetic, Section 7.1)". Put the table in the repository or Appendix B.
- **Proof of Proposition 3.4 (p. 11).** Routine parameter optimisation, about two-thirds of a page of asymptotics. Move it to Appendix B, next to Lemma 3.3.
- **Remark 3.5 (p. 11).** Speculative, with heuristics such as "n₀ = d^{2+o(1)} with n₀/d² → ∞". Cut to one sentence: "The factor 2 comes from the second hypothesis of Lemma 3.3, which forces n₀ ≥ d^{3+o(1)}; any bound τ_d ≥ c > 0 gives lim sup Kλ_d(n) ≤ π/(2c)."
- **§5.1 order.** The reader meets Lemma 5.1, about six numbers, before knowing why. The opening paragraph of §5.1 tries to explain. **Fix:** state Proposition 5.2 first, give the reduction (six arcs → sine products → linear condition), and then state Lemma 5.1 as the last step. Alternatively, move Lemma 5.1's case analysis (pieces I–IV, pp. 17–18) to an appendix.
- **Proof of Proposition 5.2, "Six arcs" (p. 18).** The 14-line labelling argument can be cut to: "Three pairwise intersecting chords have interleaved endpoints. Label them P₀,…,P₅ in weak counter-clockwise order so that the chords are [P_k, P_{k+3}]; coincident endpoints are allowed (Figure 3)." Keep the degenerate-endpoint discussion only if the referee asks for it.
- **Remark 5.3 (p. 20).** Almost a page of explicit verification for the tiny triangles T_ℓ. Keep the three equality configurations in two sentences. Move the T_ℓ computation to the repository, or shorten it to "one checks that the three limit lines have covering radius 1/2".
- **Remark 6.2 (p. 26).** Delete the aside "For j = 1 the Gamma expression exceeds 1, so it cannot be a lower bound: one line through the centre … for j = d−1, d ≥ 4, it is below Bang's constant 1." The definition of β_{d,j} already handles these cases.
- **Remark 6.3 (ellipsoids, p. 26).** Replace with one sentence after Theorem 6.1: "By affine invariance, for an ellipsoid C = Φ(B^d) the same λ_d(n) is the least relative width of planks centred on spanned hyperplanes that cover C."
- **"The ball." (p. 26).** An unlabelled paragraph with a proof that R_j(B^d) = 1. Make it a one-line remark: "R_j(B^d) = 1 (take o = 0; conversely some unit x ⊥ E has ⟨x,o⟩ ≤ 0)."
- **Open Problem 4 (p. 27).** 17 lines that mix a question, a heuristic about the zone theorem, an interpretation of Lemma 4.5, and a d = 2 averaging argument. Keep (i) and (ii) as questions. Cut the rest to one sentence: "For d = 2, equidistribution of the spanned directions would give the bound π of Conjecture 1 via Lemma 4.1."
- **AI note (pp. 32–33).** The reference-by-reference verification provenance ("[21] was checked in Janson's preprint, [25] and [34] in the authors' preprints …") is unusual in a journal article and duplicates the §1.3 hedges. Keep the disclosure in its first three sentences and move the provenance list to the repository.

### 9. Fix notation clashes, the figures and Table 1

**Figure 2 (p. 4).** The vertex labels read "s = 0, s = 1, s = 2, s = 4", but the caption calls these b (b₁,…,b₄) = (0,1,2,4). The letter s is also the cluster scale of Lemma 2.2. Relabel the vertices "b = 0", "b = 1", "b = 2", "b = 4". This is the only factual inconsistency I found.

**Figure 2 versus Lemma 2.2.** Figure 2 puts the points on a circle about the centre, but §1.2 says that "for d = 2 the points of Lemma 2.2 lie on a circle through the centre". A reader who compares them is confused. Add to the caption: "(a simpler variant of Lemma 2.2; there the circle passes through the centre)".

**Figure 1 caption (p. 3).** It is not readable at p. 3: it uses "Lemma 2.2 with θ_k = (k − ½)π/4 and η = ¼", "lim ρ(P_s)" and "ρ(P_{0.3}) ≈ 0.49, in floating point". **Replacement:**
> Figure 1: Four points in B³ near a line E through the centre (left) and the limits of their four facet planes as the points approach E (right, seen along E): four planes through E at angles π/4, a regular pencil. The marked point is at distance sin(π/8) from the two nearest planes. This is the construction of Corollary 2.3 for d = 3.

Move the parameter values to the proof of Corollary 2.3. Figure 1's left panel is cluttered: four overlapping translucent ellipses in which p₂, p₃ are hard to see. The right panel carries the message. Consider dropping the left panel, or showing only the four points and E.

**Figure 3** is clear and useful.

**Table 1 (p. 5).**
- The Bang values in parentheses on separate lines ("(1)" floating under κ_d; "(1/(d+1))" under the simplex row) read like equation numbers. Give Bang's bound its own column.
- With recommendation 1, rows 1–2 merge.
- The caption is 6 lines and mostly says where each entry comes from. Put the sources in a "Source" column and cut the caption to one sentence.
- The "near-central P_n" row is a statement about sequences, not about λ_d(n), so it mixes kinds of entry. Move it to the text after the Barrier Theorem.

**Symbol clashes.** Each of these symbols carries two to five meanings:

- **s:** the cluster scale (Lemmas 2.1–2.2, Figure 1); s_H = sin ψ_H (§4.2); s = sin(π/(2K)) (§5.2, Appendix C); a summation index (Appendix A); the vertex labels of Figure 2. Proposition 5.7 and its discussion refer to Corollary 2.3, where s is the scale, while s denotes the sine.
- **δ:** the Barrier distances δ_i and δ; δ_H (§4.2, same section as the Barrier Theorem); the Suen parameter δ (Lemma 3.3); δ_k (Lemma 5.5); δ(s) (Corollary 2.3).
- **μ:** a scaling in the proof of Lemma 2.1; the expected count (Lemma 3.3); the admissible bound (§5.2); the argument of w_ε (Proposition 4.8).
- **w:** the vector Σc_i a_i; the threshold in Lemma 4.3; w_ε; the blocks w_i; the variable in (5.2).
- **τ:** the levels τ_H; τ = t_k (Lemma 5.1); τ_k (Lemma 5.6).
- **γ:** the tilt γ_H; the coefficients γ, γ′ in (5.3).
- **T:** a right inverse (Lemma 2.1); the simplex 𝒯 (Proposition 5.2); T (Appendix A); a transversal (Appendix D); triangles T_ℓ.
- **G:** the largest gap, and the grid {0,…,M−1}^{m−1} (Appendix D).

**Minimal fix:**
- write s_K for sin(π/(2K)) in §5.2 and Appendix C;
- rename δ_H to e_H ("offset") in §4.2;
- rename the threshold w in Lemma 4.3 to a;
- rename the grid G in Appendix D to Γ_M;
- rename μ in the proof of Lemma 2.1 to κ′.

### 10. Recurring prose habits

- **"As …, …; as …, so …" chains.** Sentence-initial causal "As" appears dozens of times and often stacks two or three to a sentence. Examples:
  - p. 2: "As at most K hyperplanes are spanned, Kλ_d(n) ≥ 1 (Bang's bound); as K ∼ n^d/d! for fixed d, we normalise by n^d, and Bang's bound gives …"
  - p. 14: "As K = C(n,d) ≥ d + 1 ≥ 3, ε < r := 46/135; and θ_{n,d} < 1/(d−1) ≤ 1, so 6(2 + θ_{n,d}) < 18. As x ↦ x − 1/x is increasing and 1 − x² − 2x³ is decreasing for x > 0, and …, Lemma 4.5 gives"
  - p. 15: "As c_K < g < 1/12 < 3/2 = 2 − 1/2, x_K < 2."
  - p. 25: "As Ψ(P_s) ⊂ Ω, Lemma 2.1(iii) for Ω′ gives …"

  **Fix:** one reason per sentence. Use "Since" for the first and split at each ";".
- **Nested and long parentheses.** Examples:
  - p. 1: "This is a plank problem (a plank, or slab, is the closed region between two parallel hyperplanes; its half-width is half their distance) with each plank centred on …". Replace with: "This is a plank problem in which each plank is centred on a hyperplane through d of the points. (A *plank*, or *slab*, is the closed region between two parallel hyperplanes; its *half-width* is half their distance.)"
  - p. 2: "Planks covering a disc have total width at least its diameter (Tarski [37, Theorem A], with Moese's proof [26]), and planks covering a convex body at least its minimal width, the least distance between two parallel supporting hyperplanes, 2 for B^d (Bang [6, 7]); see [5] for …". Replace with: "Tarski [37] showed that planks covering a disc have total width at least its diameter, and Bang [6, 7] that planks covering a convex body have total width at least its minimal width, which is 2 for B^d; see the survey [39]."
  - p. 7, the Lemma 2.1 statement: "(c, and so w, is determined up to a nonzero factor, which affects neither L_w nor ϕ* below; for j = 1, c is a multiple of (1, −1))". Move this to the proof.
  - p. 16, the 7-line "(Alternatively, …)". Delete it (see 5).
  - p. 18: "(they may equal A or A′, which lie on both closed arcs; such an endpoint is taken on the arc that does not contain the other endpoint of its chord, which is not A or A′, as distinct side lines share at most one point)". Delete it (see 8).
- **Dense constants in running text.**
  - p. 4: the sin x ≥ x − x³/6 chain;
  - p. 6: the five-point coordinates, and Jia's |A| ≤ d(1 + 2^{−1/d})^{1/d}N^{1/d} (one clause suffices: "exponential in d");
  - p. 14: seven-digit fractions;
  - p. 22: "0.1585 …", "(5 − √5)/20 = 0.1381 …".

  Keep exact constants in statements and proofs. In prose, give one decimal or none.
- **Hedging stacks.** "To our knowledge", "that we know of", "apart from what [12] may contain", "appear to be in it, and possibly", and three "According to its zbMATH review". Consolidate them (see 2).
- **"from above" (p. 2).** "The constructions answer the second question from above" can be misread as "the question stated above". Write: "Our constructions bound this from above."
- **Premature naming.** "We call the regular pencil of d + 1 hyperplanes the extremal pencil (extremal, as a limit of simplices, for d = 2, 3, and conjecturally for all d)" (p. 2). Name it "the regular (d+1)-pencil" and drop the parenthesis. For d = 2 it is not the only extremal configuration (Remark 5.3).

---

## The story (as I understood it after reading)

1. Cover B^d by equal slabs centred on the K = C(n,d) hyperplanes spanned by n points. Bang's theorem gives Kλ_d(n) ≥ 1, but spanned hyperplanes cannot all be parallel, so Bang is never sharp: Kλ_d(n) ≥ 46/45 for all n > d.
2. The natural competitor is a regular pencil through the centre. The zone theorem gives it the value Kλ ≈ π/2. The paper conjectures that spanned hyperplanes cannot beat it, as n → ∞ and for simplices.
3. Points clustered near a (d−2)-flat on a moment curve make the limiting hyperplane directions sums of d chosen angles. This turns upper bounds into restricted additive bases of Z_N, which give the pencil value for simplices and within (2+o(1)) d log d of it as n → ∞.
4. The simplex conjecture holds for d = 2 (by hand) and d = 3 (exact computer proof). Both conjectures hold for near-central configurations and near the pencil, so a counterexample needs hyperplanes far from the centre.
5. Side results: the density σ_d of restricted additive bases exists and is positive, and spanned j-flats in any body have covering radius of order n^{−(j+1)/(d−j)}.

**Did the abstract and introduction prepare me?** Partly.

- The abstract has every ingredient, but in a hard order. It is 10 sentences. Its sixth ("By the zone theorem and a theorem of Glazyrin, Karasev and Polyanskii, both conjectured bounds hold in the limit when all spanned hyperplanes approach the centre, so a configuration beating either of them needs spanned hyperplanes bounded away from the centre") is too technical for an abstract.
- It never says plainly that the gap at stake is between 1 (Bang) and π/2 (pencil). That is the one sentence that makes the paper's three parts (lower bound, construction, conjectures) cohere.
- The introduction states all the results, but they are interleaved with forward pointers, a contraposition paragraph and a status paragraph. As a result, the main message (points 1–3) only became clear to me around p. 6, and the role of Section 4.3 only became clear at p. 16.

**Suggested abstract (about 170 words):**

> Given n points in the unit ball B^d, cover B^d by equal slabs centred on the K = C(n,d) hyperplanes through d of the points, and let λ_d(n) be the least half-width needed. Bang's plank theorem gives Kλ_d(n) ≥ 1. Spanned hyperplanes cannot all be parallel, and we prove Kλ_d(n) ≥ 46/45 for all n > d ≥ 2. A regular pencil of K hyperplanes through the centre achieves only Kλ ≈ π/2. We conjecture that spanned hyperplanes do no better as n → ∞, and that λ_d(d+1) = sin(π/(2(d+1))) for simplices. We prove the simplex conjecture for d = 2 and, with an exact computer-assisted proof, for d = 3. We also prove both conjectured bounds when all spanned hyperplanes approach the centre. For upper bounds, points on a moment curve make the limiting hyperplane directions sums of d prescribed angles. This reduces the problem to restricted additive bases of cyclic groups, and random bases come within a factor (2 + o(1)) d log d of π/2. We also determine the order of magnitude for spanned lower-dimensional flats and for other bodies.

---

## Structure

**Order of sections.** The parts of the Main Theorem are proved in the order (a) §4, (b) §3, (c) §2, (d) §5. The reader enters the technical part through Lemma 2.1, the hardest statement in the paper. There are two options:

- **(i) Preferred.** Put Lower bounds (current §4) first, so the paper opens with Bang's sign argument, the most familiar tool. Then Constructions (§2), Additive bases (§3), Simplices (§5) and Flats (§6). §4 depends on §§2–3 only through remarks.
- **(ii)** Keep the order, reorder the Main Theorem to match it, and add the roadmap.

**Balance between main text and appendices.** The appendices (A–D, about 4.5 pp.) hold two proofs of main results (C, D) and two technical lemmas (A, B). The main text keeps much that is routine: the Lemma 3.2 table, the proof of Proposition 3.4, the Lemma 5.1 case analysis, the Remark 5.3 computations, and the grid outline duplicated from Appendix D. Move these as in recommendation 8. Appendix C is well organised, apart from repeating §5.3 and §7.1.

**What could move or be cut** (rough page savings):

| Item | Saving |
|---|---|
| Contraposition paragraph (p. 4) | −0.3 |
| Status paragraph (p. 4) | −0.3 |
| λ₂(5) coordinates in §1.2 | −0.2 |
| Construction Theorem as a separate statement | −0.1 |
| §1.3 hedges and the Frankl–Maehara display | −0.3 |
| Contributions, as a list | −0.2 |
| Lemma 3.2 table | −0.3 |
| Remark 3.5 | −0.3 |
| Proof of Proposition 3.4 (to Appendix B) | moves 0.6 |
| Alternative proof of Barrier (a) | −0.2 |
| Barrier (b) hypotheses | −0.2 |
| Corollary 4.9 (to §7) | −0.4 |
| "Six arcs" labelling | −0.2 |
| Remark 5.3 | −0.4 |
| §5.3 outline | −0.3 |
| §6 grid outline | −0.3 |
| Remarks 6.2 aside and 6.3 | −0.3 |
| Open Problem 4 | −0.3 |
| §7.1 versus Appendix C | −0.3 |
| AI-note provenance list | −0.2 |

That is about 5 pages, leaving about 23 pages of main text plus appendices, which suits the content.

**Repetition: Section 1 versus Sections 5.3, 7 and Appendix C.** See the table in recommendation 4. The worst case is the computer proof, which is described in six places. §5.3 refers to conditions (N), (O1)–(O3), (F) and tests DOM/ORD/INF that are defined only in Appendix C, so on first reading §5.3 is a preview the reader cannot follow. §7 item 2 and §7.1 then repeat the "9-dimensional", "exact branch and bound" and "independent second implementation" facts already given in §5.3 and Appendix C.

**Is the paper too long for its content?** Yes. The results justify about 22–25 pages. The excess comes from repeated statements, a results-catalogue introduction, side remarks inside proofs, and routine verifications in the main text, not from the arguments themselves.

---

## Displays

- **Main Theorem.** Too packed: see recommendation 3. Also, (c) and (d) both concern λ_d(d+1) and should be one item.
- **Barrier Theorem.** Part (b) has three "or"-joined hypotheses and a two-part conclusion, and it is split across p. 3/p. 4 by Figure 2. Simplify it (recommendation 5) and place Figure 2 so it does not split the statement, for example with `[t]` on p. 5.
- **Construction Theorem.** Redundant as a named display (recommendation 2).
- **Conjectures 1–2.** Clear. After recommendation 1, Conjecture 1 reads "lim inf Kλ_d(n) ≥ π/2", which is more memorable.
- **Table 1.** Useful in principle; fix it as in recommendation 9.
- **Figures 1–3.** Figure 3 is good. Figure 2 is good apart from the s/b labels and the circle mismatch. Figure 1's caption is unreadable at its position, and its left panel is cluttered.
- **Lemma statements carrying definitions:** Lemma 2.1 (pp. 7–8), Lemma 4.2, Lemma 5.5 (the labelling, Φ_j) and Lemma 5.6 (c_k, τ_k). Move the definitions out. Φ_j is defined in Lemma 5.5 and again in the proof of Lemma 5.6 (p. 22). Define it once.
- **Theorem 6.1.** Part (c) mixes an upper bound for all Ω with a lower bound for convex Ω. Split them into (c) upper and (d) lower. The sentence "Hence, for fixed d, j and Ω, λ = Θ(…)" belongs inside the theorem as its headline, not after it.

---

## Reading log (page by page)

**p. 1, Abstract.** Ten sentences. I lost the thread at "By the zone theorem and a theorem of Glazyrin, Karasev and Polyanskii, both conjectured bounds hold in the limit …", because I could not yet tell which two bounds were meant. "random bases come within a factor (2 + o(1)) d log d of the conjectured asymptotic value": of which quantity? → Use the abstract above.

**p. 1, Notation.** "The covering radius in a compact Ω of affine subspaces …" is introduced on p. 1 but not used until Lemma 2.1(iii) and §6. → Move it to §6.

**p. 2, "Bang's bound and pencils."** The first sentence is 60 words with three parentheticals (recommendation 10). "we normalise by n^d": I had to stop and ask why not by K (recommendation 1). The pencil and zone material is clear and well motivated.

**p. 2, §1.1 "We ask three questions."** Pointers to "the Main Theorem (a), Section 4", "(the conjectures below, the Barrier Theorem, Section 5)", and "(b)–(d), Sections 2, 3 and 6" before any theorem is stated. I jumped forward to p. 3 to see what (a) was. "the Barrier Theorem, Section 5" reads as "the Barrier Theorem is in Section 5", but it is in §4.3. Write "(the conjectures below, the Barrier Theorem (Section 4.3) and Section 5)", or delete the paragraph (recommendation 2).

**p. 2, "Why only n → ∞ and n = d + 1?"** Useful. The chain "ρ ≥ 2/d > π/(2(d+1)) > sin(π/(2(d+1))) ≥ λ_d(d+1) (Corollary 2.3)" sends me forward again. I checked the distances 1 − 1/d and 2/d; they are correct.

**pp. 2–3, "Our constructions put the points near …"** This paragraph is cut by Figure 1 mid-phrase ("(Figures 1 … and 2)"), and its second half defines p_d(n) and σ_d. I missed these definitions on the first pass and had to hunt for σ_d when reading Main Theorem (b). → Move them to §1.2 (recommendation 2).

**p. 3, Figure 1.** The caption assumes Lemma 2.2 (θ_k, η, P_s). Recommendation 9.

**p. 3, Main Theorem.** (b) is overloaded; see recommendation 3. "Even Kλ_d(n) > 1 is not automatic: points may merge in the limit" took a moment. It is a good point, but it would read better right after (a) as "(the inequality is strict because …)".

**pp. 3–4, Barrier Theorem.** Split by Figure 2. Three hypotheses in (b). Recommendation 5.

**p. 4, the contraposition paragraph.** This is where I was overwhelmed: a 110-word sentence containing "(by sin x ≥ x − x³/6, C(n,d) ≥ n and n^d ≥ (n/(n−1)) d! C(n,d), with nπ² ≤ 24n² ≤ 24 C(n,d)²)". I verified it, at the cost of five minutes in the introduction. → Cut it (recommendation 2).

**p. 4, "Status, flats and other bodies."** Three unrelated topics in one paragraph, continued across Table 1 onto p. 5. "only in the weaker form of Table 1": say "(46/45)/(d+1)".

**p. 5, Table 1.** I misread the floating "(1)" under κ_d as an equation tag. Recommendation 9.

**p. 5, §1.2.** The cluster explanation is the clearest passage of the introduction. "normal direction π/2 − Σθ_k" here, against "the direction of w_F is −Σθ_k" in Lemma 2.2: I paused to reconcile normal and in-plane directions. Add "(w_F lies in the limiting hyperplane, so its normal is w_F rotated by π/2)". "the chord rule gives these directions directly": I needed paper and pencil (recommendation 6).

**p. 6.** Seeds, Haanpää. The Construction Theorem restates Lemma 2.2. The λ₂(5) example with 12-digit coordinates and a file path is jarring in an introduction. "(As these points are not on a circle, this does not answer the question above.)": I had to scroll back to find "the question". §1.3: the Frankl–Maehara display required three readings, and the hedging is heavy.

**p. 7, Contributions.** One very long sentence; recommendation 2.

**p. 7, §2 opening and Lemma 2.1.** The paragraph before Lemma 2.1 explains a lemma I had not read. Lemma 2.1 in general j is the steepest point of the paper (recommendation 6). In (iii), "let t^F_i, c^F, a^F_i (independent of s) be as above, with the same j and splitting, the t^F_i affinely spanning ℝ^{j−1}, and w^F = …": I had to reread to see that this is "the same data, once per F".

**p. 8, proof of Lemma 2.1.** Clean. §2.2's intro paragraph and identity (2.1) are the best moment of the paper. The idea is crisp. → Consider showing (2.1) in §1.2.

**p. 9, Lemma 2.2.** The statement repeats the paragraph before it. The final paragraph of the proof of Corollary 2.3 ("For small s, P_s does not lie in a hyperplane …") is a detour. It could be one sentence: "P_s is not contained in a hyperplane, since then ρ(P_s) ≥ 1."

**p. 10, Lemma 3.2.** The table of sums: I skipped it, as any reader will. Lemma 3.3's hypotheses are clear, and "Idea of the proof" is helpful.

**p. 11, Proposition 3.4 proof.** Overwhelming detail for a routine optimisation (log(en₀/d) ≤ 1 + 2 log d + 3 log log d + log(1 + d^{−3}(log d)^{−3})). → Move it to Appendix B. Remark 3.5: I lost the thread at "Removing it with random seeds would need n₀ = d^{2+o(1)} with n₀/d² → ∞". → Cut it to one sentence.

**p. 12, §4 overview.** Good intent, but dense. Lemma 4.1: the citation "numbered as in arXiv:2203.05540v2" plus a parenthetical reproof. Lemma 4.2 carries definitions in its statement.

**p. 13, §4.2.** Definitions given twice. "Localisation" unnumbered; later I searched for "localisation" to find what Lemma 4.3 used. Lemma 4.3's proof (two balls, Ξ) is hard but well paced.

**p. 14, Lemmas 4.4–4.5.** θ_{n,d} defined twice. Proposition 4.6: the seven-digit arithmetic and the script reference (recommendation 7). "This comparison … fails for 1/44 in place of 1/45" is useful.

**p. 15, Corollary 4.7.** Fine. Proposition 4.8: the statement ends with an unrelated monotonicity claim (recommendation 5).

**p. 16, Barrier proofs.** I lost the thread between "Barrier Theorem (a)", the parenthetical second proof of (a), "Barrier Theorem (b)" with three hypotheses, and "Corollary 4.9", all in one run of text. Each part opens with "Recall: …", which shows the statements are too far away. → Simplify (recommendation 5).

**p. 17, Remark 4.10.** Clear and convincing. It is the fourth mention of the square. §5.1 opening: a sentence-level summary of a proof the reader has not seen ("an inequality for a product of two sines, valid on a hexagon in the plane with coordinates the smaller argument and the sum of the two arguments"). I did not understand it until p. 19. → Reorder (recommendation 8).

**pp. 17–18, Lemma 5.1.** Case analysis I could follow but would not check; "Normalisation" is careful. Proof of Proposition 5.2, "Six arcs": a 14-line labelling argument with nested parentheses, the low point of §5.1.

**p. 19.** Figure 3 makes everything clear in hindsight. Put a forward reference to Figure 3 in the first sentence of §5.1.

**p. 20, Remark 5.3.** Long verification inside a remark. The §5.2 intro ("The idea is as follows. …") is excellent and should be the model for other sections.

**pp. 21–22, Lemmas 5.4–5.6.** Lemma 5.5 is pure inequality, stated before the caps that motivate it, so I had to read Lemma 5.6 first and come back. → State Lemma 5.6 first, then prove its Step 1 with Lemma 5.5. Φ_j is defined twice.

**pp. 22–23, Proposition 5.7.** The statement and the "That is, …" gloss are good. The proof's "m̄ is admissible" paragraph is a chain of five inequalities with a derivative check. Fine, but dense.

**pp. 23–24, §5.3.** Not followable at this point: tests and conditions are named before they are defined (recommendation 4).

**p. 24, §6.** R_j(Ω), the infimum over o and E, the "Rescaling" paragraph and then Theorem 6.1 with U_{d,j}: a lot of set-up before the statement. Theorem 6.1(b)'s constant U_{d,j} is crude, as the text itself says on p. 25 ("much stronger than (b)"). → State (b) as "≤ C_{d,j} R_j(Ω)" and give U_{d,j} in the proof.

**p. 25, "The grid construction."** A 15-line outline of Appendix D, with "base-M digits make these sums run over the full grid". It is too compressed to understand and too long to skim. → Cut it (recommendation 4).

**p. 26.** "The ball." is an unlabelled proof paragraph. In Remark 6.2 I lost the thread at "For j = 1 the Gamma expression exceeds 1, so it cannot be a lower bound". Remark 6.3 is a reformulation that nothing uses.

**pp. 26–27, §7.** Problems 1, 2 and 4 restate earlier material. Problem 4 is a mini-section. Problem 7 is clear.

**pp. 27–28, §7.1.** Clear classification (computer-dependent / confirmation / evidence). "paper1/COMPUTATIONS.md" is a repository-internal path that a journal reader cannot resolve. → "the file COMPUTATIONS.md in the repository (Data availability)".

**pp. 28–29, Appendix A.** "Idea of the proof" helps. Lemma A.1 is clean.

**p. 29, Appendix B.** Fine. One line runs together "n₀ ≥ 2d (so that d/(n₀−d+1) ≤ 1 below and Bernoulli's inequality applies), since µ ≥ … and hence …". Split it.

**pp. 30–31, Appendix C.** Well organised. "Outline" duplicates §5.3. "The run" duplicates §7.1.

**p. 32, Appendix D.** Clear once read, which is further reason to delete the §6 outline.

**pp. 32–33, AI note.** Long reference-provenance list (recommendation 8).

---

## Mathematical remarks

- No errors found in the parts I checked; the checks are listed at the top of this report.
- **Ambiguous pointer (p. 2):** "(the conjectures below, the Barrier Theorem, Section 5)" reads as if the Barrier Theorem were in Section 5. It is in §4.3.
- **Figure 2:** the labels "s = …" should be "b = …".
- **Consistency (p. 5 versus Lemma 2.2):** the normal direction π/2 − Σθ_k versus the direction −Σθ_k of w_F. Both are correct, but the paper never says that one is the other rotated by π/2.
