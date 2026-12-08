# Edits a-f after the sixth external review, 2026-12-08

Applied to `paper1/main_short.tex`, on the author's request "a b c, d e f" (plus the earlier "1 2": the pointer to
Figures 1-2 with the figures moved before the Main Theorem, and open problem op:small).

- a. Remark "Origin of the factor 2": the loss is in the seeds, not the geometry.
- b. Section 4.2: an explanation of s_H, tau_H, delta_H before Lemma two-caps.
- c. Proposition B-random: a plan sentence, and Step 2 split into (i)-(iii).
- d. New Lemma "Six arcs" (lem:sixarc): the combinatorial part of the proof of Proposition three, moved out unchanged
  apart from the normalisation sentence.
- e. Abstract: eta_0 clause shortened; moment curve described by what it does; random bound as a factor (2+o(1)) d log d.
- f. Section 1.2 opens with three questions; Contributions spell out what is new for restricted bases;
  Remark Ellipsoids shortened with a coordinate-free proof.

`edits_af.py` is the script (each anchor asserted to occur once); the referee fixes below were applied by hand.

## Referee (one fresh-context referee, packets in `packets/`, its scripts in `check/`)

- A (Lemma six arcs and its use in Proposition three): CORRECT. Exact Fraction tests on rational grids and
  2e5 random rational points; floating-point check of the sine products (min 0.25007).
- B (Remark ellipsoids, including the last sentence): CORRECT (floating-point spot check).
- C1 (Proposition B-random, steps (i)-(iii)): CORRECT, no circularity. Its Step 3 remark (cite sup p_d(n)/n^d) is
  already covered: Proposition B-blowup(c) states sigma_d = sup.
- C2 (Remark factor 2): fixed "by this method" -> "with random seeds ... in place of the second hypothesis", and
  "gives the upper bound pi/(2 sigma_d)" -> "every lower bound sigma_d >= c gives limsup <= pi/(2c)".
- C3 (abstract factor): CORRECT.
- C4 (Section 4 sentence): fixed to state Lemma incidences as a bound on sums over d-subsets (dependent ones
  included), Lemma two-caps as a lower bound of order 1/eps ("for small eps"), and "signed distance".
