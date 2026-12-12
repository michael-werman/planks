# T3: tightening pass, chunk c3 (Section 4)

File: `rd/T3/override_c3_lower.tex`.

## Cuts by location

- **§4 roadmap.**
  - Dropped "simplices included; Section 5 treats simplices in more detail" and the definition of height, which §4.1 gives.
  - Dropped the step numbers (1)–(3) and the restatement of the bounds that Prop. alld and Cor. bang-large-n give (§1.3 states them).
  - Shortened the closing sentence to "Section 4.3 is independent of Sections 4.1 and 4.2".
- **§4.2 opening.**
  - "In this subsection v is any unit vector, except in the last step …" became "Here v is any unit vector".
  - Dropped the gloss of s_H, which repeats the tilt definition of §4.1, and the gloss of Δ_H, which repeats the display. The definition of "level" is kept.
  - The "replacing v by −v" sentence moved into the proof of Lemma two-caps, its only user.
  - The definitions paragraph and the chain paragraph are merged.
- **Master chain paragraph.** The "(step (k) above)" cross-references to the roadmap are dropped. The tilt budget is cited only as eq:sm-tilt.
- **Before Lemma two-caps.** Deleted the intuition paragraph, which repeats the third sentence of the roadmap.
- **Lemma two-caps proof.**
  - Dropped "for the balls in the lower and in the upper part".
  - The restated claim for −v is replaced by one sentence in the Summation step: replacing v by −v swaps L_H and U_H and negates t̄, "hence likewise Σ(U_H)_+² ≥ Ξ(1−t̄)".
- **Lemma second-moment proof, Conclusion.** "The other three are …" became "The others are …", and the last two sentences are merged.
- **After Prop. alld.** Deleted the commentary paragraph: the 1/44 remark, the "larger constant for each d and n" remark, and the "as n→∞" motivation. The Corollary follows directly.
- **§4.3 introduction.**
  - "We prove the Barrier Theorem of Section 1.3 from …, a theorem of Glazyrin, Karasev and Polyanskii" became "Both parts of the Barrier Theorem follow from …". The \cite and its locator are kept. §1.3 already names the authors.
  - Dropped "zones are the segments symmetric about the centre", since §1.1 defines zones.
  - Dropped "For n=d+1 the bound of (a) is attained in the limit (Cor. simplex, Fig. d3)". Table 1 and Main Theorem (c) say this, and fig:d3 is still cited in §1 and §2.
- **Lemma c3:width (i).** Dropped the formula for w_ε on [0,1−ε] from the statement. It is still in the proof, the only place that uses it.
- **Barrier proof, part (a).** Replaced the restated hypothesis with "Here n and K are fixed, and δ_i→0".
- **Barrier proof, the two consequences.** The points version is condensed from three sentences to two. Dropped the closing sentence on δ=0 near-central sequences: it is the case δ=0 of the line before it, and §1.3 derives it in the same words ("by the previous sentence with δ=0").
- **Before Cor. barrier.** The motivation is now one sentence. The pointer to Open problem op:stability is dropped, since op:stability itself cites Cor. barrier.
- **Cor. barrier proof.** Dropped "Split the spanned hyperplanes into three classes", which the labels (1)–(3) already show.
- **Remark barrier-contra.** Dropped the lead clause "Sets that beat the bound of the regular pencil …", which repeats the title and the §1.3 sentence. The last two sentences are rephrased into one sentence per conjecture.
- **Remark square.**
  - "here C(4,2)=6" is dropped.
  - The Barrier (a) sentence is merged into the first sentence ("although it holds for near-central sets in the limit").
  - Dropped "we do not know whether the square is optimal", which is Open problem op:small.

## Statements and proofs whose text changed beyond trivial wording

- **lem:two-caps (proof).** The U_H half is no longer written out as a separate claim for −v. It is one sentence in the Summation step. The argument is unchanged.
- **lem:second-moment (proof).** The Conclusion is merged into one sentence. The logic is unchanged.
- **c3:width (statement).** The explicit formula on [0,1−ε] was removed from (i). It follows from the definition (c3:weps), and the proof states it.
- **Barrier Theorem (proof).** Part (a) no longer restates the hypothesis, the first consequence is condensed, and the δ=0 sentence is removed. No step was removed.
- **rem:barrier-contra (statement).** The lead clause is dropped and the "this concerns Conjecture …" sentences are reworded. The claims and constants are unchanged.
- **rem:square.** Only the commentary was condensed. The proof is unchanged.

No mathematics, hypothesis or constant was changed. No label was removed, and no \cite was removed or altered. There were no author TODO comments in c3.

## Notes for the merge

- The removed 1/44 sentence was R3.24's wording. It was commentary, so it was cut for length. Restore it, at 20 words, if the author wants it.
- The removed "near-central (δ=0) gives π/2" sentence was mentioned in E3's notes as used by Table 1. §1.3 derives it itself ("by the previous sentence with δ=0"), so nothing is lost.

## Word count

`wc -w`: 2965 before, 2599 after (target ≤ 2600).

## Build

`assemble.sh rd/T3`: exit=0, overfull=0, no undefined references, pages=38. §4 now spans pp. 12–18; in MERGED_v1 it spanned pp. 12–19, with §5 starting on p. 19. The total stays 38 because the other chunks are unchanged here.
