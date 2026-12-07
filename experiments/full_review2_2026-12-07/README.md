# Second full referee review of Paper I (2026-12-07)

Eight referees (sections 1-7 and the whole paper) reviewed paper1/main_short.tex after commit 6b8cf72 (the first
review's fixes). Every labelled result was found correct; there were no fatal issues. MERGED.md is the merged list of
findings (A: errors and inaccuracies, B: references, C: clarity/notation/English, D: optional suggestions).
A, B and C were applied; D was not.

- `[1-7]_*.md`: the referee packets (section text sent to each referee). The whole-paper packet is not kept (it was a
  full copy of the paper); `8_whole_paper/sanity.py` is that referee's check script.
- `[1-7]_*/`: the referees' check scripts. Files named float_* are floating point; exact_*/check_* use exact
  arithmetic. They are checks of the review only, not certificates.
- `R1_report.md`-`R8_report.md`: the referee reports. `build.py` assembled the packets.
- `apply/edits.py`: the scripted edits for A1-A16, B1-B3, C1-C5 (each replacement asserts its source text occurs
  exactly once), followed by the small hand edits after the referee checks below.
- `apply/ref/P1-P5.md`: referee packets for the changed mathematical text. Verdicts:
  - P1 (Remark rem:boundary, tiny triangles and the three limit configurations): correct. Applied: the vertex
    (1-l,0) is in the disc because |1-l| <= 1; the equality distances name the lines (directions 0, pi/6, -pi/6).
  - P2 (Lemma tilt restated for any unit vector v): correct. Applied: after the lemma, the hyperplanes are oriented
    with respect to v as in the lemma (Lemma two-caps holds for every v with that orientation).
  - P3 (abstract/intro consequences of the Barrier Theorem): accept with fixes. "Need spanned hyperplanes bounded
    away from the centre" overstated the contrapositive; now: a configuration beating a bound by a fixed margin has a
    spanned hyperplane at distance at least some eta > 0 depending on d and the margin (asymptotic case: at least
    c n^(d/2) of them), and "in the limit" is split into fixed n = d+1 and n -> infinity. The referee's request to
    mark the zone theorem / GKP attribution "TODO verify ref" was not applied: the packet omitted the proof, and the
    paper cites [GKP, Corollary 1.15], checked against arXiv:2112.05382v5 in the first review.
  - P4 (chi_J onto in Appendix A): correct. Applied: z is an integer vector with (det V_J)^(-1) an integer inverse
    mod M.
  - P5 (six-arc endpoint rule in Proposition 5.1): correct. Applied: the other endpoint of such a chord is not A or
    A' (distinct side lines share at most one point), and "weak counter-clockwise order" is spelled out along the
    loop A -> A' -> A.

B (references), checked against the sources on 2026-12-07:
- B1: the Hunter and Jia results are now attributed "according to its zbMATH review" (the papers were not read).
- B2: Green's list, Problem 40, asks for the optimal density of linear covering codes; it does not say that the
  Krivelevich-Sudakov-Vu codes are nonlinear. The sentence was reworded accordingly (a comment in the source records
  the check).
- B3: Jamison-Pinchasi Theorem 1 states the equality case, as cited; no change.

Not applied from C:
- C3, renaming the barrier delta vs delta_H: it touches many statements, and the subscript already distinguishes them.
- C3, seed letters: l is kept for seed elements in Proposition 3.1(b) and Appendix B, since b is used there for
  box cosets; b_k is used in Theorem 6.1(c).

Theorem environments reported as undefined are defined in the preamble of main_short.tex; the "labelling is not
well defined" point was dismissed (the labelling is a fixed combinatorial pair defined before Lemma opposite-caps).

Build after the edits: 34 pages, 0 overfull boxes, no undefined references.
