# Referee report on the revised proof of Proposition 5.1 (large-arc case), summarised

Verdict: correct, with no errors or gaps.

The referee checked:
- by hand: the case coverage (the large-arc case and pieces I-IV), that tau matches k in each piece, and that each
  inequality used is available in its piece;
- exactly, with Fractions (check/cases.py, check/steps.py): 300 000 random rational t, normalised, assigned to the
  large-arc case or a piece, and checked against (eq:sixarc-G) and every intermediate chain;
- in floating point (check/sine.py, check/geom.py): the sine-product polygon (its vertices are checked exactly in
  check/poly.py) and 200 000 random triangles.

Minor points:
- 1 and 2 were applied in the paper: "(as q <= r and y >= 0)" in IV, and which t_i the blocks w_0 and w_1 contain.
- 3 (the c = tau/2 remark in "A linear condition") and 4 (p >= r in piece I) were not applied. The text already
  covers both.
