# E4: chunk c4 (Section 5, Simplices), changes

File: `rd/E4/override_c4_simplices.tex`. The only files changed outside `rd/E4`:
- `/home/user/planks/paper1/figures/make_fig8_sixarc.py`: labels `$P_%d$` become `$Q_%d$`, and the docstring and comments now say Q.
- `/home/user/planks/paper1/figures/fig8_sixarc.pdf`: regenerated with `python3 -I -B make_fig8_sixarc.py`, run from `paper1/figures/`. The script writes `fig8_sixarc.pdf` to the current directory. Its printout was `best arc 1, min distance 0.775` (floating point, as before).
- Backups of both originals: `rd/E4/make_fig8_sixarc_ORIG.py` and `rd/E4/fig8_sixarc_ORIG.pdf`.

## Items

- **A10** done. sin(π/(2K)) is now `s_K` throughout §5.2–5.3, defined once ("For an integer K≥3 write s_K=…; for example s_4=sin(π/8)"). The cluster scale s of §2 is untouched, and §5 no longer uses a bare s.
- **A11** done. Lemma sixarc proof: "where u is the sum of its other two entries"; "these two conditions hold if".
- **B2/B26** done. §5.3 is one paragraph adapted from R6.4. It covers: degenerate sets handled directly; why D is a box (offsets in [−1,1]; normals with nonnegative third coordinate have stereographic coordinates in the unit disc); bisection; the two kinds of certificate (no normalised tetrahedron, or ρ≥sin(π/8) by a witness point or by Lemma caps); and why the pencil is no obstruction (slack √2 sin(π/8)). It has no test names, no (N)/(O1)–(O3)/(F), and no e_3. Theorem thm:tetra's statement and label are unchanged.
- **B3** done: "Since" for causes, splits at ";", proofs taken out of parentheses (R7.29.3–6, 29.9, 30.5, 32, 33).
- **B23** done.
  - §5.1 opens with the three-step reduction and a forward pointer to Figure 3.
  - The sine-product bound is now its own lemma, `c4:lem:sine`, placed before Lemma sixarc.
  - A paragraph between the lemmas states that (eq:sixarc-star) with c=α/2 is exactly (eq:sixarc-G). I checked this: 12c≥1, 2c+2w≥1, 6c+w≥1 and 3w≤12c+1 become 6α≥1, α+2w≥1, 3α+w≥1 and 3w≤6α+1.
  - The reduction paragraph in the proof of prop:three says the same.
  - A paragraph in the proof of Lemma sixarc gives the rule for k. k is in the heaviest block w_0: k=0 on II, otherwise k is the index of max(q,r). For k=0, h≥0 is exactly v≤2α+u for the block w_4, since h=2p+(y+z)−(q+r+x).
- **B24** done. "Six arcs" is renamed "Labelling the endpoints". It now has the interleaving statement, then the labelling. The degenerate-endpoint rule is one sentence, out of parentheses. The argument is kept in full because it will be refereed.
- **B25** done. New order of §5.2:
  1. the roadmap;
  2. s_K and K;
  3. C(c,τ);
  4. "The idea", with caps C(u,s_K+m) and C(−u,s_K−m), windows, and the extreme caps that just touch at the pencil (R4.9);
  5. "Labellings", with the geometric meaning of cap k (R4.4) and the definitions of c_k and τ_k in a new display, `c4:eq:labels`;
  6. "Admissible offsets", with Δ and χ explained as the change in cap radii (R4.3b);
  7. a motivating sentence, then Lemma opposite-caps;
  8. a sentence on what (5.4) means (R4.8), then Lemma caps;
  9. Lemma W, moved here from before the labelling, with a sentence on why (b) is needed (R4.23);
  10. Prop window.

  No proof uses a later result: Lemma W's proof uses only the definitions of W_K and f. All labels are kept.
- **B27** done. Remark rem:boundary is retitled "Three examples of equality". It contains the sentence E1 removes from §1: three kinds of triangle reach 1/2 for d=2; near-central ones and tiny ones at a boundary point do so only in the limit (Corollary cor:simplex and this remark); the third is the inscribed equilateral one. The arc vectors are now in running text. The T_ℓ check is kept but shortened, as instructed; it is not moved to the repository. The triangle size is renamed ℓ→ε (R4.18). Lines 1056–1061, which repeated Prop. three and §1, are dropped.
- **C1** (§5) done.
  - τ:=t_k → α in eq:sixarc-G, Lemma sixarc, its proof and the reduction.
  - s → s_K.
  - P_k → Q_k in the proof of prop:three, the Figure 3 caption and the figure file.
- **C2** done (§5 parts).
  - β_k and Φ_j are now defined only in Lemma opposite-caps. Lemma caps's proof refers to them.
  - τ_k and c_k are defined once, in (c4:eq:labels); both lemma statements cite it.
  - ℓ_j in Lemma caps is the instance of the lemma's reals. It is not a second definition.
  - "window" is used in the proof (R4.28).
  - β_k is shown to be defined in the statement, before it is used (R4.36).
- **C11** done: R4.8, 12, 15, 16, 19, 20, 26, 27, 30, 32, 33, 34 and 35, and R7.39. For R4.15 I used a general index set I in place of the suggested re-indexing (see below).
- **C14** done for this chunk: "noncollinear" (×2). There were no "i.e.", "k-th" or "d-sets".
- **R4.1–37** all done, except:
  - **R4.24** skipped. It is a new figure, a D5 author decision.
  - **R4.13** modified. The title is "Three examples of equality", not "Extremal configurations", which could still read as a characterisation.
  - **R4.29** modified. The parenthetical is replaced by one sentence: s_K cannot be increased even for simplices, since the simplices of Cor. cor:simplex have ρ→s_K. This is needed for the sharpness of the "In particular" clause.
  - **R4.15** done differently. A labelling is a bijection {0,…,K−1}→I for any K-element index set I. Prop window uses I={0,…,K−1} and ι the identity, so it needs no re-indexing. Appendix C keeps I={1,…,4} and needs no change.
- **R6 rec. 8 (§5)** done, except two author decisions, which I kept in place:
  - The case analysis of Lemma 5.1 stays in place. It is only reorganised: separate paragraphs for I/II and III/IV, and a closing list.
  - The T_ℓ computation stays in place, shortened.

  The §5.1 order is "reduction → Lemma (sine) → Lemma (six arcs) → Prop", not "Prop first". Lemma opposite-caps stays before Lemma caps because caps's proof uses it; R6 asked for the reverse.
- **R7** 12, 13, 15 and 17 done. 18 done in substance: s_K is now self-describing, and the lemma statements cite (c4:eq:labels) and "admissible", which are defined in the subsection.
  - Other R7 issues in lines 897–1269 done: 24 (rewritten), 29.3, 29.4, 29.5, 29.6, 29.9, 30.5, 32 (l. 1047), 33 (l. 1094, 1130, 1209), 36 and 39.
  - R7.45: Λ is removed (the sum is written out), and the ι(k)=k+1 bridge is removed. F^i_k, "blocks" and δ_k (local to one proof) are kept.

## Changed proofs and statements

- **c4:lem:sine (new, Lemma "Sine products").** The statement is the old "Sine products" claim from the proof of prop:three; it now defines ς itself. The proof is the old one: the hexagon's vertices, then concavity of log ς. No mathematical change.
- **lem:sixarc.**
  - Statement: τ→α. "blocks" is defined in a separate sentence. Mathematically unchanged.
  - Proof: u is defined. The rule for choosing k is added; it is explanatory and nothing depends on it. The standing conditions of the pieces are now a sentence. The I/II and III/IV paragraphs are split. The final summary sentence is removed, since it repeats "We show that…". The case checks are unchanged.
- **prop:three.**
  - Statement reworded (R4.16): "the three side lines … cut the unit circle into at most six arcs, and the midpoint of one of these arcs is at distance ≥½ from all three side lines". This is equivalent to the old "one such point is the midpoint of one of the arcs into which the endpoints of the chords L∩B² cut the circle". Its second part is unchanged.
  - Proof: the same steps, reorganised: chord identity, labelling (same argument, D/E naming, same degenerate rule), distances, reduction.
  - The reduction now cites c4:lem:sine. It states explicitly that (eq:sixarc-star) at c=α/2 is (eq:sixarc-G) and is monotone in c.
  - The collinear and equilateral parts are unchanged.
- **rem:boundary.**
  - Retitled; the same three configurations.
  - The covering radius ½ of three central lines at angles π/3 is now cited to the regular pencil of §1 (sin(π/(2K)) with K=3); the old remark gave a one-line proof.
  - The "exactly ½ for the inscribed triangle" sentence is dropped.
  - The T_ε argument is unchanged in content: ρ(T_ε)≤½+ε/2, ≥½ by Prop. three, and the bound on the limit lines via x=b+r(−cosθ,sinθ). The reason for |θ|≤π/2 is restored as a sentence, and |1−ε|≤1 is restated.
  - The equality point (½,√3/2) is kept.
- **§5.2 definitions.**
  - s→s_K.
  - Labelling: ι maps onto an arbitrary K-element index set I. It was {1,…,K}.
  - "Admissible" gains the remark that admissibility is inherited by every μ′∈[0,μ]. This is immediate from the definition.
  - c_k and τ_k are defined once, in (c4:eq:labels).
  - C(c,τ) is defined before the lemmas. It was in the proof of lem:caps.
- **lem:opposite-caps.**
  - Hypothesis: "max_i|m_i| admissible", in place of "m_i∈[−μ,μ] for an admissible μ". These are equivalent by inheritance.
  - τ_k is taken from (c4:eq:labels), and β_k=arcsin τ_k, which is the same as before.
  - The definedness check moved into the statement.
  - Proof: Λ is written out, and μ_0=max|m_i| is used directly. Otherwise unchanged.
- **lem:caps.**
  - Index set I. Hypothesis "max_i|m_i| admissible", equivalent as above. c_k and τ_k come from (c4:eq:labels).
  - Proof: β_k and Φ_j are no longer redefined; Step 1 cites Lemma opposite-caps for them.
  - The parenthetical on ω=0 and ω=π is deleted, since the general argument covers both. For ω=0 the point at angle min(r,0)=0 is the centre; for ω=π any half great circle is a shortest arc.
  - Otherwise unchanged.
- **lem:W.** Moved after lem:caps. s→s_K, and W→W_4 in (b) (R4.32). (a) gains the step "we have 2√K<K+1" (R4.31). Statement unchanged.
- **prop:window.**
  - Statement: s→s_K, otherwise unchanged.
  - Proof: Lemma caps is applied with I={0,…,K−1} and ι=id, so the re-indexing ι(k)=k+1 is gone. Admissibility is shown for m̄ and passed to max|m_k| by inheritance. a,b,c→φ,ψ,θ in the sine identity. The K=4 example is now a sentence. Otherwise unchanged.
  - Discussion after the statement: the constants are rounded to 3 decimals, and the exact forms are kept. The sharpness sentence replaces the parenthetical, as noted above.
- **thm:tetra.** Statement unchanged. The outline is rewritten; it is not part of the proof.

## New labels and removed environments

- New: `c4:lem:sine` (Lemma "Sine products") and `c4:eq:labels` (the display defining c_k and τ_k).
- No environment or label was removed. All old labels are present.
- Equation order changed: eq:sixarc-star is now (5.1) and eq:sixarc-G is (5.2). (5.3) is the new display, and eq:caps-G is (5.4).
- Theorem numbers shift by one from Lemma 5.2 on. The new numbering is: sixarc 5.2, three 5.3, rem 5.4, opposite-caps 5.5, caps 5.6, W 5.7, window 5.8, tetra 5.9.

## Cross-chunk notes

- **E1.** The "three kinds of triangle with ρ=½" sentence is now in rem:boundary.
  - rem:boundary and the discussion of prop:window cite "Section sec:intro" for the covering radius sin(π/(2K)) of the regular pencil of K hyperplanes. Keep that fact in §1, or tell me where it moves.
  - §5 uses the term "extremal pencil" 6 times. If E1 renames it (R6.10), §5 must follow.
  - §5.2 no longer repeats the near-central barrier (B2).
- **E5, Appendix C.**
  - Write s_4 (or s_K with K=4) for sin(π/8) (G4).
  - "labelling (ι,ζ) as in Lemma caps" still works with I={1,…,4}. c_k^0 and τ_k^0 are now "c_k, τ_k of (c4:eq:labels) at p^0".
  - "μ=3/5 admissible by Lemma W(b)" together with max|m_i|≤3/5 now gives "max|m_i| admissible" directly, since admissibility is inherited by smaller values.
  - "We follow the plan of Section sec:tetra: degenerate sets are handled directly" and "Section sec:tetra explains why the extremal pencil is no obstruction" are both still true.
  - The §7.1 sentence on "the four pieces of the proof of Lemma sixarc (taken without t_i<1/3)" is still true.
- **Figure 3.** `fig8_sixarc.pdf` in `paper1/figures/` already shows Q_0…Q_5. Until this chunk is merged, the live `main_short.tex` caption still says P_k.
- **D7.** Theorem numbers in §5 shifted (see above). A grep of `/home/user/planks/certificates` for "Lemma 5.", "Proposition 5." and "Theorem 5." found no hard-coded §5 numbers.

## Problems found

None in the mathematics. Floating-point checks, not certificates, in `scratchpad/e4chk/chk.py`:
- the six hexagon vertices;
- the sine lemma minimum ≥ 0.2502 on 6·10^5 samples;
- Lemma sixarc and the stated choice rule for k (0 failures on about 1.5·10^5 normalised samples);
- covering radius ≈ 0.49997 for the three limit lines, and ρ(T_ε) ≈ ½+ε/2;
- the constants 1/6, 0.15851 and 0.13820;
- W_4(3/5) ≈ 0.0836 and t* ≈ 0.41759.

Minor points for the referee:
- (i) "such as small equilateral triangles at the centre" in rem:boundary is illustrative and was in the original. The paper proves the limit ½ only for the triangles of Cor. cor:simplex.
- (ii) The §5.3 claim that Lemma caps certifies every small enough box near the pencil "by continuity" is unchanged, and the proof does not use it.

## Build

`rd/assemble.sh rd/E4`: `exit=0`, `overfull=0`, `pages= 36`, no undefined or multiply defined references. The original chunk assembles to 35 pages. §5 is now about 0.7 page longer: 391 against 347 non-empty text lines. The growth comes from the explanations the items require: the rule for k, the meaning of caps and labellings, the meaning of (5.4), the motivation of Lemma opposite-caps, and the roadmap. The Remark and §5.3 are shorter than before.
