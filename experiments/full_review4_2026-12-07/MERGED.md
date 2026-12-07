# Fourth full referee review of Paper I (commit 5c2a2be), merged

Referees: R1 constructions, R2 additive bases, R3 lower bounds, R4 simplices + window, R5 tetrahedron + certificate
code, R6 flats, R7 abstract/intro/open problems, R8 whole paper. Packets now include the conjectures, named
theorems and definitions from the introduction.

Verdict: every labelled result correct; no FATAL issue. One false sentence in an open problem (A2), one typo that
round 3 introduced (A1), and one round-3 rewording that understates (A5).

## A. Inaccuracies (fix)
- A1 (R4.C1, R8.1) lem:caps proof: "which are H_0,...,H_{K-1}" -> "H_1,...,H_K" (round-3 typo).
- A2 (R7) op:stability(ii): "this is the most that lemma can give for any configuration (for d=2)" is false for
  degenerate sets (two lines of n/2 points: n^2 rho >= 4 > pi). Replace by: averaging gives at most
  rho >= pi/(2|H_P|); for sets with no three points collinear at most pi/(2K), so for d=2 the lemma cannot give more
  than liminf n^2 lambda_2(n) >= pi.
- A3 (R5.I1, R8.3) App C: "That the run terminated is not used in the proof" -> the proof uses only the recorded
  outcome (every leaf certified), not any argument for why the run terminates.
- A4 (R8.2) Section 5.3 and App C outline: "the four offsets and stereographic coordinates of three facet normals"
  reads as 10 coordinates; D has a_2 (b_2 = 0), (a_3,b_3), (a_4,b_4) and four offsets.
- A5 (R8.4) Contributions: round 3 wrote "only for some n"; with the blow-up the bound holds for all large n. The
  restriction is to N = p_d(n) and to d -> infinity.
- A6 (R4.C2) prop:window: v(a), v(b) independent "as e_1,e_2 orthonormal" -> "(cos a, sin a), (cos b, sin b) form a
  basis of R^2, as sin(b-a) != 0".
- A7 (R4.C3) Section three opening: "hexagon in the plane of their arguments" -> "(smaller argument, sum)".
- A8 (R8.8) after prop:window: "simplices give the same limit value s" -> "sin(pi/(2K))".
- A9 (R5.I2-I5) App C: "less than 10^-30 apart"; floating point also chooses the coordinate to bisect;
  "13 372 144 certified boxes"; "the logs record the SHA-256 of the scripts they ran".
- A10 (R7) Paragraph after the Barrier Theorem: "(b) for n >= n_0(d, eps_0), where (after decreasing eta if
  necessary) there are even at least c n^{d/2} such hyperplanes".
- A11 (R7) Table caption, row 3 upper bound "for suitable ones": name them (clusters of Lemma B-moment with
  s = s_n -> 0 fast enough).

## B. References and reproducibility
- B1 (R8.15) Pin the lambda2_five and second_moment certificate links to a commit, like lambda3_four.
- No action: Verreault Lemma 2.5 (R3.1) was checked against arXiv:2203.05540v2, as cited. Provenance of
  certificates/lambda3_four at f9e4144 (R5.I6): verified here; all five scripts at that commit match the current
  files and the SHA-256 in the logs.

## C. Clarity, notation, redundancy, English
- C1 Section 1 (R7, R8.6, R8.7, R8.9, R8.16, R8.14a): abstract "affinely independent d-subsets"; "It is proved in
  Section 2.2" after the Construction Theorem; rename the distance eta of the abstract/Section 1.1 to eta_0 (eta is
  the scale in Lemma 2.2 and Figure 1); define slab and half-width with plank; after the five-point example "(These
  points are not on a circle, so this does not answer the question above.)"; "the first bound polynomial in d that
  we know of".
- C2 Section 2 (R1.1-1.3, R8.13): "lifts" wording; c^F_{k_i} "in the role of the c_i"; cor:simplex "within distance
  delta(s) -> 0"; "largest gap" defined once (Section 1.2) and referred to in the lemmas.
- C3 Section 3 (R2): "(so delta <= 1/4 and 1+2 delta <= 3/2 for d >= 55)".
- C4 Section 5 (R8.16): "use the fact that the hyperplanes are spanned by points".
- C5 Section 6 (R6.C1, R8.5, R8.11, R8.12): projection pi -> Pi; grid paragraph ends "This is Proposition
  flats-constr"; thm:flats(c): sigma_d > 0 by the proof of the Main Theorem (b). (R6.C2 asked to make the
  theta_k choice self-contained again, R8.12 to cite more; we keep the round-3 version for theta_k.)
- C6 App A, App C (R8.14a, R8.10): delete "(rows, not columns)"; shorten the App C outline to a pointer to
  Section 5.3 and the list of tests.

## D. Optional / not recommended
- D1 (R2) lem:B-random "d >= 3" unused (kept deliberately).
- D2 (R3.3, R4, R6.C3) further renames: delta_H/delta_F, c_H, m_0, w, h, t, c, block index i.
- D3 (R3.4) rem:square: exact constants give lambda_2(4) > 0.172 (a new claim; would need the referee and a certificate).
- D4 (R3.2) strip LaTeX comments at submission.
- D5 (R5.I7) a name map (Lemma G, (G2') -> lem:caps, eq:caps-G) in certificates/lambda3_four/NOTES.md.
- D6 (R8.14b) move the proof of n^d sin(pi/(2 binom(n,d))) >= (pi/2) d! from Section 1.1 to Section 4.3.

## Dismissed
- R5.I8: the labelling is defined as a combinatorial pair before lem:opposite-caps (confirmed).
