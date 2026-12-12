# T4: tightening pass, chunk c4 (Section 5)

File: `rd/T4/override_c4_simplices.tex`. No other file was edited. A copy of the starting chunk, used for the baseline build, is in `rd/T4base/`.

## Cuts by location

- **§5 opening.** The three-sentence roadmap of the subsections is gone; the subsection titles show it. The comparison with Corollary cor:simplex stays.
- **§5.1 opening.** The "three steps" paragraph is compressed. It still states the goal, the formula 2ς(c)ς(w−c) with c and w, and the roles of the two lemmas.
- **Lemma sine, proof.** "in the (c,w)-plane" dropped. The concavity sentence is shortened.
- **Paragraph between the lemmas.** "persist when c increases" is now said only in the Reduction step of prop:three. "provides for one arc and the three blocks" is dropped, since the lemma states it.
- **Lemma sixarc, proof.**
  - Normalisation: two sentences merged. The standing conditions are joined to the display of the pieces.
  - "The rule behind this choice" paragraph cut to one sentence: k lies in w_0, and off II it is the index of max(q,r). The sentence rewriting h for k=0 is dropped, since item II already says "v≤2p+y+z is h≥0".
  - The sentence before the itemised checks no longer repeats which blocks are ≥½. It refers to the first paragraph and names w_0, and w_1 in III and IV.
- **prop:three, proof.**
  - Labelling: the interleaving claim is stated once, without "if … meet, then"; "We use this to label the endpoints", "with coincidences allowed", "in this order" and the second pointer to Figure 3 are dropped. The degenerate-endpoint rule is split into two sentences, with the same content.
  - Distances: "Going" ×2 dropped; "It therefore" → "So it".
  - Reduction: rewritten as one chain: Lemma sixarc gives k, (5.2) is (5.1) at c=α/2, (5.1) persists as c increases, then Lemma sine. This removes the duplicated "By Lemma sixarc some k satisfies …" sentence.
- **Figure 3 caption.** "The six arcs in the proof of Proposition …" and "k=0,1,2" dropped.
- **rem:boundary.**
  - The three arc vectors are given in one list, in the same order as the three kinds of triangle.
  - The two limits (regular pencil; limit lines) are given in one sentence.
  - "quite different" and the illustrative aside "such as small equilateral triangles at the centre" are dropped. E4 had flagged the latter as not proved in the paper.
  - T_ε paragraph: wording only ("By symmetry in the first axis", "and ρ(T_ε)→½ by Proposition three"). Every step is kept.
- **§5.2 opening.**
  - "The main tool is Lemma caps, which the proof of Theorem tetra also uses" is dropped; §5.3 says it.
  - "for example, s_4=sin(π/8)" is dropped; s_4 is the case K=4 of s_K, and App. C defines it again.
- **The idea.** Wording only.
- **Labellings.**
  - "We formalise the numbering of the caps" is dropped.
  - "the K caps of a window belong to different hyperplanes" is dropped; "The idea" says it.
- **Admissible offsets.** The sentence on how an offset changes the two radii is merged into the sentence that explains Δ and χ.
- **Sentence before lem:opposite-caps.** Shortened. The meaning of ℓ_j, β_k and Φ_j is kept.
- **lem:opposite-caps, statement.** "put ℓ_{j+K}=ℓ_j, so that ℓ_j is defined for j∈Z_2K" → "extended to j∈Z_2K by ℓ_{j+K}=ℓ_j".
- **lem:caps, proof.** The sentence listing H_ι(k),…,H_ι(k+K−1) is shortened to "the caps of a window belong to all the H_i, one each".
- **Before lem:W.** Two sentences merged.
- **After prop:window.** The sharpness sentence keeps only the simplices of Cor. cor:simplex, which already show that s_K cannot be increased, even for simplices. The clause on the regular pencil with its pointer to §1 is dropped.
- **§5.3.** The normalisation is compressed. It still says why D is a box: offsets in [−1,1], and normals with nonnegative third coordinate have stereographic coordinates in the closed unit disc. sin(π/8) is written s_4 where it is the threshold, and "does have margin there" → "does". The content is the same.

## Statements and proofs changed in more than trivial wording

- **lem:sixarc (proof).** The explanation of the choice of k is one sentence. The h-rewriting sentence is dropped, since item II covers it. The case checks are unchanged.
- **prop:three (proof).** The Reduction paragraph is reordered into one chain, as described above. The steps and hypotheses are the same.
- **rem:boundary.** The illustrative aside on small equilateral triangles is removed. The three examples, the T_ε bound and the equality point are unchanged.
- **lem:opposite-caps (statement).** The extension ℓ_{j+K}=ℓ_j is reworded only.
- **Discussion after prop:window.** The sharpness justification now uses only the simplices of Cor. cor:simplex.
- No mathematics, hypothesis or constant changed. No label was removed, and the label list is identical. No citation or TODO comment was touched; the chunk has none.

## Word count (`wc -w`)

- Before: 3660.
- After: 3323, which is 337 words or 9.2% fewer.
- Target: 3200. I stopped 123 words short.
  - Most of what remains is proof steps a reader needs: the six-arc case analysis, the endpoint-labelling argument (B24, kept in full for the referee), the T_ε check (kept by author decision), and Lemmas opposite-caps, caps and W.
  - The rest is explanations the reviewers asked for: the meaning of the caps and of (5.4) (R4.4, R4.8), the gain-versus-loss sentence (R4.3b), and why part (b) of Lemma W is needed (R4.23).
  - Further cuts would remove one of these.

## Build

`rd/assemble.sh rd/T4`: `exit=0`, `overfull=0`, `pages= 38`, no undefined or multiply defined references.

The page count is unchanged because the saving sits inside page 26. §6 now starts at about line 22 of page 26, against line 61 at the baseline (`rd/T4base`), so §5 is about 0.7 page shorter.
