# T5: tightening of chunk c5 (§6–8, App. A–D)

File: `rd/T5/override_c5_flats_open_app.tex`. Before: a copy of `rd/c5_flats_open_app.tex`.

## Cuts by location

- **§6 opening.**
  - The order statement is merged with "only the exponent is determined" into one sentence. It also repeated §1.
  - The counting heuristic is deleted ("The exponent comes from counting … Part (a) makes this precise …"). The proof of (a) follows a few lines later and is that count.
  - "So we use grids of directions instead of additive bases" is deleted. The "Constructions" paragraph says the same.
- **§6 set-up.** The announcing sentence "The upper bounds depend on how far Ω reaches …" is deleted. The definition of R_{o,E} follows directly.
- **§6, after the proof of (b).** The comparison sentence is deleted: (c) gives d!πR/(2σ_d) ≤ (π/2)(d+1)^{d-1}R, whereas (b) gives (2d)^dR. It was commentary, and nothing cites it. The §6 opening still says that the constants for j<d−1 are cruder.
- **Remark `rem:flats-lower`.**
  - Its last two sentences are merged into one: "the constant of (a) for the ball, ω_d/(ω_jω_{d−j}) = (j/d)β_{d,j}, is smaller by the factor j/d".
  - The derived (d/j)^{1/(d−j)} factor for the liminf is dropped.
  - "coverings by neighbourhoods of arbitrary flats" is shortened to "neighbourhoods of arbitrary flats".
- **Remark `rem:ellipsoid`.** "which has width 2 in every direction" becomes "of width 2".
- **§7.**
  - op:simplex: the chord-identity formula is not repeated. It is defined in the proof of Prop. `prop:three`, which op:dim already points to.
  - op:stability(ii): the d=2 sentence is shortened.
  - op:sigma: the pointer "(for linear covering codes see Section related)" is deleted.
  - op:flats: "(and, by Bang, for j=d−1)" becomes "for j=1,2,d−1". Bang is already credited for j=d−1 in rem:flats-lower.
- **§8 (Computations).**
  - "All links to files in this paper point to" becomes "All links point to".
  - The Theorem `thm:tetra` bullet is now a single pointer to App. C: "(Appendix C)" replaces "the method and the run are described in …". The run is now described only in App. C.
  - The Prop. `prop:three` confirmation sentence is condensed. "not used in its proof" is dropped, because the bullet is headed "Confirmation only".
  - λ_2(5) paragraph:
    - Its opening "Clusters on a circle built from additive bases are not always best" is deleted. §1 has that sentence (G2), and the next sentence makes the point.
    - "checked in exact rational arithmetic" is deleted there, because the §8 bullet says it.
  - Simplices paragraph: the ratios 1.0010/1.0087 and "nothing below the conjectured values was found" become "are above sin(π/8) … and sin(π/10) …". "numerically" is deleted.
- **App. A.**
  - The "Idea" paragraph is merged into fewer sentences, with the same content.
  - In "A box meets every coset", the restated hypotheses of Lemma `lem:box-cosets` are compressed into one clause: "χ_J is onto, Θ_JZ^d ⊆ ker χ_J and det Θ_J = M ≠ 0".
- **App. B.** "The idea is sketched after Lemma B-random" is deleted. Lemma B-random's own text already points here.
- **App. C.**
  - "Let K=4 and s_4=sin(π/8), the value of s_K=… for K=4" becomes "Let K=4, so that s_K=s_4=sin(π/8)".
  - Outline: shortened. §5.3 already describes the plan, so "Degenerate sets are handled directly" and "five conditions" are deleted.
  - Normalisation: the parenthetical "(the normal lines of H_1 and H_2 make the largest angle)" is deleted, because it restated the inequality.
  - "The point p satisfies the following conditions." becomes "It satisfies:".
  - The two boundary-case sentences are merged into one "Since …" sentence.
  - Table vs. prose: the test table keeps the conclusions. The prose items no longer repeat them: "Then (N) fails on Q" (DOM), "Then (O1), (O2) or (O3) fails on Q" (ORD) and "Then (F) fails on Q. Indeed," (INF) are deleted. Their justifications stay. "at every point of Q" becomes "on Q" in WIT.
  - The computation:
    - "The proof uses only that the run ended with every box certified … (Section sec:tetra explains why the extremal pencil is no obstruction)" is deleted. The Conclusion paragraph carries the logic, and §5.3 has the pencil remark.
    - The termination-rule sentences are shortened.
  - "(these statistics are not needed for the proof)" becomes "(not needed for the proof)".
  - Conclusion: two sentences are merged.
- **App. D.**
  - The Idea paragraph has two sentences reworded (shorter).
  - Prop. `prop:flats-constr` proof: the reduction step ("Then Ψ(P_s)⊂Ω and limsup ρ_{Ω,j}(Ψ(P_s)) ≤ r_0R ϑ = R_{o,E}ϑ") is folded into "Covering", which now uses ρ_{Ω,j}(Ψ(P_s)) = r_0ρ_{Ω',j}(P_s) and r_0R_{E_0}(Ω') = R_{o,E}(Ω) from the §6 "Rescaling" paragraph. No step is lost.

## Statements and proofs whose text changed beyond trivial wording

- **Proof of `prop:flats-constr`** (App. D): the final rescaling step moved from "Reduction to the ball" into "Covering". It reads λ(n_M) ≤ λ(|P_s|) ≤ ρ_{Ω,j}(Ψ(P_s)) = r_0ρ_{Ω',j}(P_s), hence λ(n_M) ≤ r_0 limsup ρ_{Ω',j}(P_s) ≤ R_{o,E}(Ω)ϑ_M, since r_0R_{E_0}(Ω') = R_{o,E}(Ω). The mathematics is the same.
- **Proof of Prop. `prop:B-blowup`(b)** (App. A), "A box meets every coset": the hypotheses of Lemma `lem:box-cosets` are listed in one clause. The check T ≥ 1+max_k T_{J,k} is no longer restated, because it holds by the definition of T.
- **Proof of `thm:tetra`** (App. C), WIN: the closing sentence now reads "Since 3/5 is admissible by Lemma W(b), so is max_i|m_i|, and Lemma caps gives ρ ≥ s_4 on Q." This matches the current wording of Lemma `lem:caps` ("max_i|m_i| admissible"). The step from 3/5 to max_i|m_i| uses the monotonicity stated with the definition of admissible in §5.2. The old text spoke of a hypothesis "max_i|m_i| ≤ μ" that Lemma caps no longer has in that form.
- **Proof of `thm:tetra`**, DOM/ORD/INF: the "Then … fails on Q" sentences are removed (see above). The table states these conclusions, and the INF justification is kept in full.
- **Remark `rem:flats-lower`**: the consequence for the liminf constant ((d/j)^{1/(d−j)}) is no longer stated. The factor for the constant of (a) is kept.
- No theorem, lemma or proposition statement changed. All labels and \cite commands (with locators) are unchanged, I checked this by diff. The author TODO comment is kept in place.

## Word count

- Before: 4741 (`wc -w`).
- After: 4388.
- Target: ≤ 4300, so I stopped about 90 words short. What remains is:
  - proof steps (App. A–D);
  - content mandated by GLOBAL G2: the λ_2(5) example with coordinates and certificate, the App. D grid idea, and the App. C test table and condition list;
  - the repository links;
  - the open problems, whose remaining context sentences are mathematical hints: the planar hint in op:dim, the d=2 equidistribution remark in op:stability, and the AKP/Bezdek status in op:flats.

  Cutting further would mean dropping one of these hints, or the §6 sentence explaining why grids replace additive bases for j<d−1. I judged that to cost clarity. If the author wants the last ~90 words, the candidates are, in order: the op:stability(ii) d=2 sentence, the op:flats remark that the grid uses only a small fraction of the flats, and the op:dim planar hint.

## Build

`rd/assemble.sh rd/T5` gives exit=0, overfull=0, no undefined or multiply defined references, and pages=38. The other chunks are untouched. In the combined build, App. A starts one page earlier (p. 30 instead of 31) and App. D one page earlier (p. 34 instead of 35).
