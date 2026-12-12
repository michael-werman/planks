# FIX_CHANGES: final fix pass on paper1/main_short.tex

Backup taken before any edit: `rd/MERGED_v2_prefix.tex`. Everything from `\section*{A note on the use of AI}` to the end is byte-identical to the backup. `macros.tex` was not touched. All 86 `\label`s, every `\cite` with its locator, and all 11 TODO comment lines are unchanged (checked by script).

## A. Errors and wrong pointers

- A1 done. The Organisation paragraph now says Section 7 gives open problems and Section 8 describes the computations.
- A2 done, with a deviation. `certificates/lambda2_three_sixarc/check_sixarc.py` does not enumerate the hexagon. It enumerates the vertices of the pieces I–IV of the proof of `lem:sixarc`, without t_i<1/3 (14, 18, 6 and 6 vertices), and checks F^1_k,F^2_k,F^3_k ≥ 1/4 at each vertex. §8 now says exactly that, and adds that each piece then lies in G_k by log-concavity, "as in the proof of Lemma `c4:lem:sine`".
- A3 done. The new text reads "(d,n)=(2,3) is the only case with n>d in which we know that λ_d(n) is attained (Proposition `prop:three`)".
- A4 done.
  - l.69–70: "For large n we state bounds on λ_d(n) as bounds on Kλ_d(n); bounds for simplices, n=d+1, are stated for λ_d(d+1) itself."
  - l.84–85: "(n=d+1)", and "in both cases Bang's bound gives only Kλ_d(n)≥1".
- A5 done.
  - §1: "improves it asymptotically to liminf_n Kλ_d(n) ≥ κ_d, where κ_d increases with d and κ_d ≥ κ_2 > 46/45".
  - The "κ_d>1" in Corollary `cor:bang-large-n` is replaced (see the statements list below).
  - No other "κ_d>1" remains.
- A6 done. Remark `rem:flats-lower` now says: "for j=d−1 see Table 1, whose bounds are on binom(n,d)λ_d(n), while n^{(j+1)/(d−j)}=n^d∼d!binom(n,d)". Theorem `thm:flats`(b) itself is unchanged.
- A7 done. The text now reads "The first and third rest on the following lemma". A new sentence also says why the second inequality holds (V1 top-10 item 8).
- A8 done. The proof of `prop:alld` now names the exactly checked comparison, 18(46/45−45/46) < 1−r²−2r³ with r=46/135, which the decimal chain establishes. §8 says that `check_one_case.py` confirms "the comparison that ends the proof of Proposition 4.7 and the numerical facts of Corollary 4.8". I checked this against the script.
- A9 done. Step 1 now reads "Let d be large enough, as specified in Step 2 …; since log 55 > 4, d≥55 gives δ≤1/4 and 1+2δ≤3/2."
- A10 done.
  - Added the clause "No point lies on all three side lines, since these meet pairwise in the three distinct vertices; so E≠D′ and E′≠D."
  - Bullet IV now reads "since 2q≤p+r and y≥0".
- A11 done. The text now reads "12π<41<24√3, the latter because 41²=1681<1728".
- A12 done.
  - M1: the proof start now says ε_i>0, since finitely many hyperplanes do not cover B^d. This covers Step 4 and Corollary `cor:barrier`.
  - M2: in the proof, the sequences use i, and the recurring value is n′, with K′.
  - M3: the last sentence is rewritten (see below).
- A13 done. The proof of `thm:flats`(c) uses limsup in both places.
- A14 done. Added to §1.2: "It is not sup_{n>d} p_d(n)/binom(n,d), which is 1, attained at n=d+1."
- A15 done. The text now reads "a loss in this random-seed construction, not in the geometry, and not necessarily in seeds in general". The phrase "the last bound" is now named explicitly (V2 nit).
- A16 done. The sharpness sentence after `prop:window` now says that the simplices P_s of `cor:simplex` satisfy the hypotheses for small s with m̄,α→0. The reason: by the corollary's proof and Lemma `lem:B-lemma2-flats`(ii), their facet hyperplanes tend to a regular pencil.
- A17 done.
  - "C(u,s_K+m) and C(−u,s_K−m), when defined".
  - ζ is extended to Z_{2K} explicitly.
  - In Lemma `lem:caps`, the hypothesis index j is renamed j′, in the statement, eq. `caps-G` and the sentence before it.
- A18 done.
  - "d-sums" is defined at first use (§1.2).
  - β_k=arcsin τ_k and Φ_j are defined in the sentence before Lemma `lem:opposite-caps`.
- A19 done. The text now reads "spanned by d of the points".

## B. Partly addressed items

- B9 done.
  - Contributions is now an `enumerate` (i)–(vi), one item per contribution.
  - Item (iv) now reads "For d≥3, the moment-curve construction, the Construction Theorem and Main Theorem (b),(c). For d=2 they may be contained in [FM]." This is my reading of the old text (V_old l.318–319) together with §1.4's "possibly the planar bound".
  - The GKP/Sándor sentence is split.
- B16 done. The §3 opening recalls p_d, σ_d and seeds in one sentence. It then gives the roles of the blow-up, Lemma `lem:B-seed`, Lemma `lem:B-random` and Proposition `prop:B-random`.
- B2 done.
  - §5.3 is cut to 4 sentences: what is checked, how (boxes, exact arithmetic) and where (Appendix C), plus the pencil/slack point.
  - The §8 "Computer-dependent results" bullet is now one line: Theorem 5.9 (Appendix C) and λ₂(5)≤0.1705.
- B29 done. Each of Problems 1, 2, 6 and 7 now has at most one sentence of context per question.
  - Problem 1: the "one might try" sentence is dropped.
  - Problem 6: the Θ(1) consequence is folded into the question.
  - Problem 7: it keeps a second, related question (kρ^{d−j}≥1 for 3≤j≤d−2), with one context sentence. The AKP/Bezdek citations are kept.
- C5 partly done. The drawing parameters (θ_k come from the proof; η=1/4, s=0.3) are now one sentence in the proof of `cor:simplex`, and the caption says only what is seen.
  - Skipped: "ρ(P_{0.3})≈0.49". This value was not in the caption, and I did not compute or invent it.
- C10 done. Before Lemma `lem:two-caps` there is now an intuition paragraph. It defines L_H, U_H, which moved from the proof. It also says that they bound how far the slab of H reaches below and above the mean height (from Lemma `lem:localisation`(i)), and why Bang's plank theorem forces large values of both.
- C14 done.
  - "in particular," now takes a comma everywhere (4 places added).
  - No "k-th", "d-sets" or "non-negative" remain.
- C15 done.
  - "the" is removed before every lettered Main/Barrier Theorem, including the proof title "Proof of Main Theorem (b)" and the §4.2 title.
  - "Bang's plank theorem" is now used for the theorem (Hunter, "Neither strictly improves", §4 intro, §6 intro, Remark 6.2, two-caps intuition). "Bang's bound" is kept for Kλ≥1 and Kρ≥1.
- V2 item 8 done.
  - K is restated only as a reminder at the start of §4 ("K=binom(n,d) as before").
  - The restatements in Lemma `lem:second-moment` (now "With the standing notation of this section"), in Barrier part (a) and in (c3:contra-hyp) are removed.
  - "as above" is resolved at l.322 (base points, affine dependency and lifts as in the lemma's first paragraph), l.856 (the slab meets S^{d−1} in …), l.1473 (as in the paragraph *Rescaling*) and l.1679 (the conditions are named).
- V2 item 9 done.
  - The seeds/covering-codes sentence is split, as are the Contributions sentence (now a list) and the GKP/Sándor sentence.
  - Nested parentheses are removed at §1.2 σ_d, Status, the Construction Theorem proof, before Corollary 2.3, its proof, the Contributions, Remark 4.13, thm:flats(c), App. B (dependency graph, now its own sentence), App. D and the Step headings of Prop. 3.4.
- V2 item 7 renames, each throughout its scope:
  - Lemma 2.1 proof: κ, κ′ → γ, γ′.
  - App. A: moduli a_k → M_k (M=M_1⋯M_d), and diag(a) → 𝒟=diag(M_1,…,M_d). Note: M_k is also the arc midpoint in §5.1, in a different section.
  - Rem. `rem:barrier-contra` proof: j → i; the recurring n → n′, with K′.
  - Remark `rem:boundary`: T_ε, ε → T_a, a (0<a≤2).
- V1 pure-wording items done:
  - one sentence motivating the exponent d/2, after the Barrier Theorem;
  - one sentence on θ_{n,d} at §4;
  - Barrier Theorem (a) restated via "near-central sequence";
  - the second inequality of (4.2) explained;
  - "in the limit" added to the near-central sentence.
- V1 cluster definition done. It now reads "For d≥3, a cluster near E is … in general position in E, that is, any d−1 of them are affinely independent … For d=2, E is the centre, and a cluster is a set of points near the centre."
- V1 Table 1 done. The column heads are now "Lower bound (liminf)" and "Upper bound (limsup)", stacked to avoid an overfull box. The caption is shortened.
- Extra small wording fixes:
  - "We verify the seed".
  - "The other endpoint is not A or A′".
  - Remark `rem:boundary`: "reached, for example, by" and "arc vectors, or their limits" (P4 item 3).

## Statements and proofs whose text changed beyond wording

1. Corollary `cor:bang-large-n` (statement): "so that κ_d>1" is replaced by "κ_d ≥ κ_2 = (1+√1297)/36 > 1+1/36 > 46/45". This follows from the monotonicity already proved there.
2. Barrier Theorem (a): restated with "near-central sequence". This is equivalent by the definition just above it.
3. Proof of the Barrier Theorem: adds "ε_i>0, since finitely many hyperplanes do not cover B^d".
4. Remark `rem:barrier-contra`:
   - The display no longer redefines K. It uses K=binom(n,d) with n=|P|.
   - Last sentence: the old one assumed Kρ(P)≤(1−2ε_0)π/2, which is vacuous for ε_0≥1/2. It now reads: if 0<ε_1<1 and Kρ(P)≤(1−ε_1)π/2, then (c3:contra-hyp) holds with ε_0=ε_1/2 for n large in terms of d and ε_1.
   - The proof is re-indexed (i, n′, K′); its logic is unchanged.
5. Lemma `lem:second-moment` (statement): the explicit hypotheses are replaced by "With the standing notation of this section". The conclusion is the same.
6. Proposition `prop:alld` (proof, last sentence): it now names the exactly checked comparison.
7. Proposition `prop:B-random`, Step 1: "Let d≥55" becomes "d large enough, as specified in Step 2". d≥55 is still used for δ≤1/4.
8. Proposition `prop:three`, proof: adds the clause that no point lies on all three side lines, so E≠D′ and E′≠D. Bullet IV adds "and y≥0".
9. Lemma `lem:caps` (statement and eq. `caps-G`): the index j is renamed j′. The meaning is unchanged.
10. Proposition `prop:window`:
    - The K=3 step adds 41<24√3.
    - The remark after it now justifies that the simplices of `cor:simplex` satisfy the hypotheses.
11. Theorem `thm:flats`(c), proof: lim is replaced by limsup.
12. Remark `rem:flats-lower`: the j=d−1 sentence is corrected (normalisation n^d ∼ d!binom(n,d)).
13. Remark `rem:boundary`: ε is renamed a; "as a→0" is added.
14. Proof of Proposition `prop:B-blowup`(b): the moduli are renamed. The "by the above" step now names its conditions (n≥d+1 and n_0(ν+C_0)≤n≤N_0M).
15. §5.2 definitions: ζ is extended explicitly, and β_k and Φ_j are defined before use. Lemma `lem:opposite-caps` is unchanged.
16. §8: the descriptions of the sixarc check and of check_one_case.py now match the certificates.

None of these is a new mathematical claim beyond the one-clause additions in the FIXLIST. Under CLAUDE.md rule 6, items 4 (new last sentence), 8 and 10 (sharpness justification) should still go to the `referee` subagent. I could not start a subagent from this session.

## Build

`latexmk -pdf -interaction=nonstopmode -halt-on-error main_short.tex` in paper1/ gives:
- **36 pages** (unchanged);
- **0 Overfull** boxes;
- 0 Underfull boxes;
- **no undefined references or citations**.

The bibliography now starts on p. 34, and p. 36 is about two-thirds full. To stay at 36 pages after the additions, the C10 paragraph, the §3 recall, the Table caption and the rem:barrier-contra/flats sentences were written compactly.
