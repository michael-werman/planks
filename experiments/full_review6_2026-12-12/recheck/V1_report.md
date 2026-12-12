# Referee report on clarity and readability (V1)

"Planks through points: covering by spanned hyperplanes". I read only V1_full_pdf.txt, from start to end, as a newcomer. I could not see the figures, only their captions. Page numbers are the printed ones. The text extraction garbles displayed fractions and binomials. In quotes below I write C(n,d) for the binomial coefficient and give fractions as a/b.

## 1. Overall verdict

**Minor revision (presentation).**

- The mathematics is carefully signposted, and almost every proof says where each inequality comes from. Each local argument can be checked line by line.
- Newcomers are slowed by three global problems:
  - **Front-loaded introduction.** Clusters, traces, the chord rule, restricted additive bases, σ_d and seeds all come before the Main Theorem, which first appears on p. 4.
  - **Notation overload.** s, m, µ, δ, ε, θ, τ, Δ, η, ν, c/C, w, h, g and j each have two to four unrelated meanings.
  - **Results stated outside the theorem environments that cite them.** Examples are the unnumbered consequences of the Barrier Theorem and Remark 4.12.
- There are a few ambiguous or wrong sentences: the "attained only for (2,3)" sentence, the Organisation paragraph's section numbers, and "κ_d > 1".
- None of this needs new mathematics. Fixing it requires reordering and rewording, not rewriting.

## 2. Top 10 obstacles (most important first)

### 1. The Main Theorem is buried behind construction machinery (pp. 2–4, §§1.2–1.3)

**Text.** §1.2 runs from "Let E be a (d − 2)-flat through the centre. A cluster near E is ..." through the chord rule, p_d(n), the Construction Theorem, σ_d and seeds. Only then comes §1.3 "Results".

**Problem.** A newcomer has to absorb about 1.5 pages of construction detail before learning what is proved. Some of it reappears almost verbatim in §2.2: the chord rule is explained three times (§1.2, the Figure 2 caption, and §2.2 after (2.1)). Because the Main Theorem's constants need p_d and σ_d, the reader cannot skip §1.2.

**Fix.**
- Put §1.3 ("Results", the Main Theorem and Table 1) directly after §1.1. In part (b), define σ_d in one line: "σ_d ∈ (0,1] is the asymptotic density of restricted additive bases of order d of cyclic groups, defined in §1.2".
- Shorten §1.2 to the cluster picture, the definition of p_d(n) and the Construction Theorem.
- Delete the chord-rule paragraph from §1.2 (p. 3, "For d = 2 this is the chord rule: ... gives the directions −(θ_k + θ_l) directly"). Keep it only in §2.2.
- Delete the premature parenthesis "(In Lemma 2.2 this trace is spanned by a vector w_F; the normal of the hyperplane in E⊥ has direction π/2 − Σθ_k.)".

### 2. Ambiguous claim about attainment (p. 4, after the Main Theorem)

**Text.** "Even Kλ_d(n) > 1 is not automatic, since points may merge in the limit: for n > d we know that λ_d(n) is attained only for (d, n) = (2, 3)."

**Problem.** The sentence reads as a theorem: "λ_d(n) is attained if and only if (d,n) = (2,3)". It presumably means "(2,3) is the only case in which we know that the infimum is attained". The link to "points may merge" is also left implicit. The point is that ρ jumps at degenerate configurations, so ρ(P) > 1/K for every P does not imply λ_d(n) > 1/K.

**Fix.** "Even Kλ_d(n) > 1 does not follow from Kρ(P) > 1 for each P. The infimum is over a noncompact family, since points may merge or become affinely dependent in the limit. The only case n > d in which we know that the infimum is attained is (d, n) = (2, 3), by the equilateral triangle (Proposition 5.3). For (3, 4) it is approached only by near-central simplices (Corollary 2.3)."

### 3. Notation overload across sections (whole paper)

**Problem.** Many letters are reused with unrelated meanings, often within a few pages of each other:

| Letter | Meanings |
|---|---|
| s | scale parameter (§2); sine of tilt s_H (§4); s_K = sin(π/(2K)) (§5) |
| m | d − j + 1 (Lemma 2.1, §6, App. D); offsets m_H, m_i (§§4, 5, App. C) |
| µ | Janson mean (Lemma 3.3, App. B); distance to centre (§4.3); admissible offset (§5.2) |
| δ | δ_i distances (Barrier Thm); δ in Lemma 3.3; δ_k (Lemma 5.5); δ̄ (App. B); δ_0 (Remark 4.12) |
| ε | ρ(P) (§4); ε_0 (Remark 4.12); triangle size (Remark 5.4, "0 < ε ≤ 2") |
| θ | angles θ_k (§2); constant θ_{n,d} (§4) |
| τ | level τ_H (§4); cap level τ_k (§5) |
| Δ | Δ_H (§4); Δ(t) (§5.2); Δ̄ (App. B) |
| η | scale in Lemma 2.2; distance threshold in Corollary 4.11 |
| ν | blow-up size (App. A); half-integer (App. D) |
| C | C(u) (Lemma 2.1 proof); C_* (Barrier proof); cap C(c,τ) (§5); C_0 (App. A) |
| w | w_F (§2); w_ε(µ) (§4.3); blocks w_i (Lemma 5.2) |
| h | h_i (§4.3); square side h (Remark 4.13); h in Lemma 5.2; half-sides (App. C) |
| j | flat dimension; index in the Claim of Lemma 4.5; sequence index in Remark 4.12 |

**Fix.** At minimum, rename the following:
- θ_{n,d} → ϑ_{n,d} (ϑ is free in the main text);
- s_H → σ_H, or write sin ψ_H throughout. σ_d is taken, so σ_H is a mild clash; sin ψ_H is safest;
- the triangle size in Remark 5.4 → t or λ;
- η in Corollary 4.11 → η′;
- µ in §4.3 → r, the distance to the centre;
- µ in §5.2 → m̄, consistent with Proposition 5.8.

Add a short notation table at the start of §4 and §5, listing the symbols local to that section.

### 4. The key construction lemma is stated for general j (p. 7, Lemma 2.1)

**Text.** "Let 1 ≤ j ≤ d − 1 and m = d − j + 1; write R^d = R^{j−1} × R^m, where R^0 is a point, and E_0 = R^{j−1} × {0}."

**Problem.** Until §6 only j = d − 1 is used. A reader of the core construction must still parse R^{j−1} × R^m, "R^0 is a point", base points in R^{j−1}, lifts in R^m and S^{m−1}. The case j = 1, which only Appendix D needs, adds further noise. The one-sentence guide before the lemma is easy to miss.

**Fix.** Either state Lemma 2.1 for hyperplanes only (j = d − 1: base points in R^{d−2}, lifts in R² = C, v ∈ S¹) and move the general-j version to Appendix D, or add after the statement: "On first reading take j = d − 1. Then m = 2, E_0 = R^{d−2} × {0} is the flat E of §1.2, the base points lie in R^{d−2}, the lifts lie in R² = C, and part (iv) applies."

### 5. Informal cluster definition, degenerate for d = 2 (pp. 2–3, §1.2)

**Text.** "A cluster near E is a point set whose orthogonal projections onto E are in general position in E, and whose distances from E are small compared with the spacing of these projections ... For d = 2, E is the centre and a cluster is simply a set of points near the centre."

**Problem.** For d = 2, E is a point, so "projections in general position in E" and "spacing of these projections" are meaningless. "General position" in a (d−2)-flat is not defined (any d − 1 projections affinely independent?). What actually matters is a fixed base configuration with lifts scaled by s → 0.

Figure 2 adds to the confusion. It uses "a simpler variant of Lemma 2.2" (points on a circle about the centre), while the text says the Lemma 2.2 points lie on a circle through the centre. The reader has to reconcile two circles in the first pages.

**Fix.** "A cluster near E is a family of point sets P_s = {(t_k, s a_k)}, s → 0, with fixed base points t_k ∈ E ≅ R^{d−2} (any d − 1 of them affinely independent) and fixed lifts a_k ∈ E⊥ ≅ R². For d = 2 there are no base points, and P_s = sP_1 is a shrinking copy of a fixed set." In the Figure 2 caption, either draw the actual Lemma 2.2 configuration or say explicitly that the picture differs from Lemma 2.2 only by a common shift and sign of the θ_k.

### 6. Barrier Theorem: consequences in prose and an unexplained exponent (p. 5, §1.3; proof p. 17)

**Text.** "The hypothesis of (b) holds if at most o(√n_i) points of P_i are farther than δ from the centre. If all spanned hyperplanes of P_i pass within δ_i of the centre, with lim sup_i δ_i ≤ δ, the conclusion of (b) still holds." Also "at most o(n_i^{d/2}) spanned hyperplanes are farther than δ".

**Problem.**
- The two prose consequences are proved ("The two consequences stated after the theorem") and used later. Remark 4.12 says "the Barrier Theorem (b) with δ = 0, in its form for spanned hyperplanes within δ_j = 1/j". Yet they have no label.
- The exponent d/2 comes out of nowhere.
- The term "near-central", defined just above, is not used in part (a), which repeats the definition.

**Fix.**
- Make the prose consequences parts (c) and (d) of the theorem.
- State (a) as "If n > d and (P_i) is a near-central sequence of n-point sets, then lim inf_i ρ(P_i) ≥ sin(π/(2C(n,d))).", without repeating the definition.
- After (b), add: "The exponent d/2 arises because a slab of half-width ε far from the centre can cover an arc of angular width up to 2 arcsin √ε ≈ 2√ε, and ε is of order n^{−d}."

### 7. A result cited in the abstract and introduction is filed as a Remark (pp. 5, 18, Remark 4.12)

**Text.** In §1.3: "So a configuration beating either conjectured bound must have spanned hyperplanes bounded away from the centre (Remark 4.12)." Remark 4.12 then has a statement with constants δ_0, c, n_1, display (4.9), and a two-part proof by contradiction.

**Problem.** The abstract's "a configuration beating either of them needs spanned hyperplanes bounded away from the centre" rests on this remark. A reader looking for the precise statement among the theorems will not find it. The statement also mixes the n = d + 1 case and the n → ∞ case, with a second condition ("(4.9) holds for large n whenever Kρ(P) ≤ (1 − 2ε_0)π/2") tacked on after the statement.

**Fix.** Rename it "Corollary 4.12 (Hyperplanes far from the centre)". Split it into:
- (a) n fixed: ρ(P) ≤ (1−ε_0) sin(π/(2K)) implies some spanned hyperplane is farther than δ_0 from the centre;
- (b) n ≥ n_1 and Kρ(P) ≤ (1 − 2ε_0)π/2 imply at least c·n^{d/2} such hyperplanes.

Also rename the threshold n_1, which collides with the sequence n_i.

### 8. The roadmap of §4.2 is hard to follow (pp. 12–13, (4.2) and θ_{n,d})

**Text.** "K = C(n,d) and θ_{n,d} = (n − d)/(n(d − 1))". Then "For ε < 1 we shall prove the chain (4.2) ... The first inequality is Lemma 4.5 (step (3) above), the third is Lemma 4.4 (step (2)), and the last ... is the tilt budget ... in the form (4.5)."

**Problem.**
- θ_{n,d} appears with no motivation. It only makes sense inside the proof of Lemma 4.4, where 1/(1 − q) = 1 + θ_{n,d}.
- The second inequality of (4.2) is not explained until the "Conclusion" of Lemma 4.6's proof.
- The sentence "v is any unit vector, except in the last step of the proof of Lemma 4.6" forces the reader to track which statements depend on v.
- (4.2) mixes sums over H ∈ H_P and over d-subsets F (which include dependent ones) without saying why both are needed.

**Fix.**
- Define θ_{n,d} at Lemma 4.4, with the remark: "θ_{n,d} → 1/(d−1) as n → ∞; it measures the loss from the incidences between points and d-subsets."
- Before (4.2), add: "the second inequality holds because each H ∈ H_P is H(F) for at least one independent F, and all terms are nonnegative."
- Add one sentence: "Sums over H count each hyperplane once (needed for the covering argument of Lemma 4.5); sums over F count each d-subset once (needed for the incidence count of Lemma 4.4)."

### 9. §5.1 overview and the proof of Lemma 5.2 (pp. 19–20)

**Text.** "First, the distance from the midpoint to a side line is 2ς(c)ς(w − c), where ς(u) = sin(πu), 2πc ≤ 2π(w − c) are the angles of the arcs from the midpoint to the two endpoints of that line's chord, and 2πw is the total angle of three consecutive arcs, one of them the arc of the midpoint." Later come the four pieces I–IV and the bulleted checks.

**Problem.**
- The overview uses arcs, midpoints and blocks before any of them is defined. The labelling Q_0, …, Q_5 appears only inside the proof of Proposition 5.3, two pages later.
- Lemma 5.2's proof has a normalisation, four pieces, a "rule behind this choice" and four bullet lists, and the reader must keep (p, q, r, x, y, z), h, α, k, v and u in mind at once.
- The step "the conditions (5.1) persist when c increases" appears twice, before Lemma 5.2 and again in the proof of Proposition 5.3.

**Fix.**
- Open §5.1 with Figure 3 and the labelling: "Let the side lines meet the circle at Q_0, …, Q_5 in counter-clockwise order, with chords [Q_k, Q_{k+3}], and let 2πt_k be the arc from Q_k to Q_{k+1}."
- In Lemma 5.2's proof, replace the "rule" paragraph and the bullets with a table. Columns: piece; k; α; blocks with w ≥ 1/2 (automatic); remaining blocks; inequality used for v ≤ 2α + min(α, u).
- State the monotonicity in c once, in Lemma 5.1, as part (b): "(5.1) is preserved when c increases with w fixed and c ≤ w/2."

### 10. Table 1 cannot be read without the text (p. 5)

**Text.** Caption: "Top row: bounds on lim inf_n (lower bound, conjecture) and lim sup_n (upper bound) of C(n,d)λ_d(n) ... Bottom row: simplices".

**Problem.**
- The top row mixes lim inf and lim sup in one row.
- The "Bang" column gives 1 for the top row and 1/(d+1) for the bottom row. One is a bound on Kλ and the other a bound on λ, so the rows use different normalisations. This undermines the sentence "We state all bounds on λ_d(n) for Kλ_d(n)."
- The table sits before the Barrier Theorem but is first referred to in the later Status paragraph.
- The bottom-row lower bound for d ≥ 4 ((46/45)·1/(d+1)) is not visibly tied to Main Theorem (a) in the Source column.

**Fix.** Use three labelled rows:
- "lim inf_n C(n,d)λ_d(n)": Bang 1; proved κ_d; conjectured π/2;
- "lim sup_n C(n,d)λ_d(n)": proved π/(2σ_d) ≤ …;
- "λ_d(d+1)": Bang 1/(d+1); proved lower bound; proved upper bound sin(π/(2(d+1))); conjectured.

In the Source column, give the source of each entry separately. For example, "(46/45)/(d+1): Main Thm (a)".

## 3. Further issues (minor)

1. **p. 6–7, Organisation (an error).** The text says "Section 6 treats lower-dimensional flats and other bodies, and Section 7 gives open problems and the computations." Open problems are §7 and Computations are §8. Fix: "... Section 7 lists open problems, and Section 8 describes the computations."
2. **p. 4.** "Corollary 4.8 improves it to a constant κ_d > 1 for large n". This undersells it: the point is κ_d > 1 + 1/45. Fix: "... to a constant κ_d > 1 + 1/45 as n → ∞ (κ_2 ≈ 1.028, κ_d ↑ 1.043)."
3. **p. 2.** "We state all bounds on λ_d(n) for Kλ_d(n)." This is ungrammatical, and Conjecture 2, Main Theorem (c), (d) and Table 1's bottom row do not follow it. Fix: "For n → ∞ we state bounds in terms of Kλ_d(n)."
4. **p. 2.** "One might guess that the inscribed regular simplex is extremal. This holds for d = 2". Add "(Proposition 5.3)". Also note that this differs from the regular-simplex conjecture of Frankl and Maehara for lines (§1.4), to avoid confusion.
5. **p. 3.** "a five-point cluster off a circle gives λ_2(5) ≤ 0.1705 < sin(π/18)". sin(π/18) has not been explained yet. Add "(the Construction Theorem gives sin(π/18), since p_2(5) = 9)". Also, "clusters on a circle" is meaningful only for d = 2. Say "the planar clusters of Lemma 2.2".
6. **p. 5, Status paragraph.** The sentence on j-flats (Theorem 6.1) does not concern the status of the conjectures. Move it to its own paragraph, "Flats."
7. **p. 5, §1.4.** "We know [12], [20] and [22] only from their zbMATH reviews". The AI note (p. 36) says this only of [12], and does not mention [20] or [22] at all. Make the two consistent.
8. **p. 6, Contributions.**
   - (v) is redundant: "for restricted additive bases (distinct summands) ... no analogue for Z_N with distinct summands". Fix: "(v) the existence of σ_d via the blow-up of seeds (Proposition 3.1(b)); we found no analogue in the literature for distinct summands".
   - "[2, Problem B.16]" is opaque. Say what the problem asks.
   - The status of λ_2(3) = 1/2 for general (non-cluster) triangles, Proposition 5.3, is never stated. Is it new?
9. **p. 12, Lemma 4.1.** The citation "[39, Lemma 2.5 of arXiv:2203.05540v2]" is awkward. Fix: "[39, Lemma 2.5] (numbering of arXiv:2203.05540v2)".
10. **p. 15, after Proposition 4.7.** "With only K ≥ 3 and θ_{n,d} < 1, this argument does not give 1/44 in place of 1/45." This is a non-result that invites the question "why mention it?". Delete it, or rephrase as "the constant 1/45 is the best this crude estimate yields; for 1/44 one needs ...".
11. **p. 9, before Corollary 2.3.** "Since p_d(d + 1) = d + 1 (Proposition 3.1(a))". The one-line argument (d+1 ≤ p_d(d+1) ≤ C(d+1,d)) appears only on p. 12. Insert it here.
12. **p. 8, Lemma 2.2 proof.** The proof shows (b), then (a), then (c). Either reorder the statement or say at the start of the proof: "We first prove (b); (a) then follows from Lemma 2.1(i)."
13. **p. 8, §2.2 motivation.** This paragraph repeats the proof of Lemma 2.2 (partial fractions, the divided-difference weights, (2.1)). Shorten it to the idea ("identify R² with C; partial fractions make w_F a product") and let the lemma carry the details.
14. **p. 10, Proposition 3.1(b) vs (c).** (b) is normalised by n^d, while (c) and σ_d use C(n,d) or d!/n^d. Use one normalisation, or add "(equivalently, lim inf d! p_d(n)/n^d ≥ d! N_0/n_0^d)".
15. **p. 11, Lemma 3.3.** The hypothesis "d ≥ 3" is never used visibly, neither in the sketch nor in Appendix B. Either explain where it is needed or drop it.
16. **p. 11, Proposition 3.4 Step 2(ii).** The chain "n_0² ≤ d^{2d}/µ ≤ (n_0/d)^d/µ ≤ C(n_0,d)/µ = N" is hard to parse after extraction. Write each step on its own line, with its reason.
17. **p. 12, Remark 3.5.** "(H1) needs µ ≳ log N ≈ d log(n_0/d); so (H2) forces n_0 ≥ d^{3+o(1)}". Add the middle step: "(H2) needs n_0 ≳ µd²/δ ≳ d³ log d".
18. **p. 14, Lemma 4.5 Claim.** The index j clashes with the flat dimension. Use i or r.
19. **pp. 16–17, Proposition 4.10 / Barrier proof.** In (4.7), all hyperplanes of H_{P_i} are summed, but Proposition 4.10 is stated for a family H covering S^{d−1}. Say once that H_{P_i} covers B^d ⊃ S^{d−1}. This is done, but only inline.
20. **p. 18, Remark 4.13.** This counterexample to the natural extension of Conjecture 2 is cited from §1.1 and Open problem 3, but it sits in the near-central subsection. Consider moving it to §5 or §7, or at least add a pointer in §4.3's opening.
21. **pp. 21–22, Remark 5.4.** This is a full proof of a claim that no other result uses, and it reuses ε for the triangle size. Shorten it to the three equality examples and their arc vectors, or move the computation to an appendix.
22. **p. 22, §5.2.** "K = d + 1 = C(d+1, d)" and "For an integer K ≥ 3 write s_K". Here K is a free integer in Lemmas 5.5–5.7 but equals d + 1 elsewhere. Say explicitly: "In Lemmas 5.5–5.7, K ≥ 3 is any integer; from Proposition 5.8 on, K = d + 1."
23. **p. 26, §5.3.** "condition (5.4) holds with slack √2 sin(π/8)". Say that this is (g_i − 1)s_4 from the proof of Proposition 5.8 with g_1 = g_2 = 1 + √2.
24. **pp. 27–28, §6.** The "Rescaling" and "Constructions" paragraphs sit between the proof of 6.1(a) and the proof of 6.1(b), with no heading. A reader cannot tell whether they belong to the proof of (a). Make them a numbered Lemma 6.2 ("rescaling"), or put them before the proofs.
25. **p. 28, Remark 6.2.** The constant β_{d,j} is defined piecewise, but the Gamma formula at j = 1 does not give 1. Say so, and say that the j = 1 value comes from [9], not from the formula.
26. **p. 30, §8.** The repository URL and commit hash are given, but there is no archival DOI. For a journal, add a persistent archive (Zenodo or Software Heritage) of commit 2518222.
27. **App. B.** Janson's µ, Δ̄ and δ̄ sit next to the lemma's δ. Write Janson's quantities as µ_J, Δ_J and δ_J, or say "Janson's δ̄ (not the δ of the lemma)".
28. **App. D.** ν is reused, and it is a half-integer here, while in App. A it is an integer. Rename it (for example, κ is free in App. D).
29. **Abstract.** At about 20 lines it is too long. The sentence "A moment-curve construction makes the limiting directions of the spanned hyperplanes prescribed sums of angles" and the clause about j-flats could be shortened or cut.

## 4. Reading log

- **p. 1 (abstract).** Dense. I had to reread "both conjectured bounds hold in the limit when all spanned hyperplanes approach the centre" to see that it refers to the two conjectures named two sentences earlier.
- **p. 2.** Definitions are clear. "We state all bounds on λ_d(n) for Kλ_d(n)" stopped me. In the regular-simplex paragraph, "this holds for d = 2" has no reference, so I had to take it on faith until p. 20.
- **p. 3.** I got lost in the cluster definition for d = 2 (E is a point). The chord-rule paragraph, with "measured about the circle's own centre" and "a circle through the centre of the ball", needed two readings. The value sin(π/18) is unexplained.
- **p. 4.** The Figure 2 caption contradicts the text's circle; I had to look back. I first reached the Main Theorem here. The "attained only for (2,3)" sentence: I read it as a theorem and was puzzled. "κ_d > 1" made me wonder whether (a) is stronger than the corollary.
- **p. 5.** Table 1 is hard to read: lim inf and lim sup share a row, and the Bang column changes normalisation between rows. The Barrier Theorem (b) exponent d/2 was mysterious. The two prose consequences I had to locate again later (Remark 4.12).
- **p. 6.** Contributions: (v) and (vi) are hedged and opaque ("Problem B.16"). Organisation sends me to §7 for computations, which are in §8.
- **pp. 7–8.** Lemma 2.1 in general j: I had to specialise to j = d − 1, m = 2 by hand. The proof of (i) is fine once I saw that κ′ = sκ is a reparametrisation.
- **pp. 8–9.** The §2.2 motivating paragraph is a second copy of the proof, and the chord rule appears a third time. Lemma 2.2 is clear. Its proof order, (b) then (a) then (c), made me look back.
- **pp. 10–12.** Proposition 3.1 is clear. The Lemma 3.2 table checks out (36 entries). In Lemma 3.3 I looked for where d ≥ 3 is used and did not find it. In Proposition 3.4 Step 2, I had to reconstruct the chain of inequalities.
- **pp. 12–13.** The three-step outline of §4 is helpful. θ_{n,d} appears with no reason; I understood it only at the end of Lemma 4.4. In (4.2) I had to guess the justification of the second inequality.
- **p. 14.** The Lemma 4.5 claim is fine, but j clashes with j-flats. The Ξ computation is fine.
- **p. 15.** Proposition 4.7 is clear. The "does not give 1/44" sentence is a distraction. The constants of Corollary 4.8 check out.
- **pp. 16–17.** The w_ε function and Proposition 4.10 are clear. In the Barrier proof I had to look back at Lemma 4.9(ii) for y_i, and keep µ (used here as a distance) apart from µ in §3.
- **p. 18.** Remark 4.12 is really a corollary. The quantifiers δ_0, c, n_1 and ε_0, with n_1 colliding with n_i, needed a careful second pass. Remark 4.13 is clear, but I did not expect it in §4.3.
- **p. 19.** The §5.1 overview refers to arcs and blocks that are not yet defined; I had to jump ahead to Figure 3 and p. 21. Lemma 5.1's hexagon vertices check out.
- **p. 20.** The Lemma 5.2 case analysis is the hardest page to read. I needed pen and paper to verify the bullets. A table would help.
- **pp. 21–22.** The labelling of the endpoints is long but correct. Remark 5.4 is long for a side remark, and ε is reused for the triangle size.
- **pp. 22–24.** The "idea" paragraph of §5.2 is good. The two meanings of K and µ (again) need care. The averaging in Lemma 5.5 is clear after checking Φ_j ± Φ_{j+K}.
- **pp. 24–26.** Lemma 5.7 and Proposition 5.8 are clear. The numerical constants check out.
- **pp. 26–29.** In §6, the Rescaling/Constructions paragraphs between proofs were confusing. Remark 6.2's β_{d,1} convention made me look back.
- **pp. 29–30.** Open problems are clear. §8 is clear.
- **pp. 31–35 (appendices).** App. A is careful. In App. B the δ/δ̄ clash slowed me. App. C is clear and well structured (test table, exact checks). App. D: I had to keep the chart index i, the transversal T and the reused ν apart.
