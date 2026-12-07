# Simplifying the proof of Proposition prop:three (lambda_2(3) = 1/2), 2026-12-07

Not in the paper unless stated there; nothing in the paper depends on these files.

Question (from an outside review): is there a substantially shorter proof of the six-arc argument?

Findings (floating point, exploration only):
- `explore_rules.py`: the midpoint of the largest arc, or of the largest arc in the heaviest three-arc window, does
  not always work (worst min F about 0.149 < 1/4).
- `explore_normals.py`: the six points +-n_i (circle points on the perpendiculars from the centre to the side lines)
  do not always work either (worst about 0.047 < 1/2).
- `explore_window_rules.py`: after the paper's normalisation, the paper's rule (p if p >= q and h >= 0, else the larger
  of q, r) works with worst value 0.25001, so it is essentially tight; four simpler rules fail. With three different
  equality cases (Remark rem:boundary) the case split seems close to forced.

Simplification that does work: the "Sine products" step. The linear conditions cut out a convex hexagon in the
(c,s)-plane whose six vertices all have sigma(c)sigma(s-c) >= 1/4 (= 1/4 at five, = 1 at one), and
log sigma(c) + log sigma(s-c) is concave, so the whole hexagon satisfies the bound. This replaces the monotonicity in c,
the piecewise maximum phi(s) and the segment-by-segment argument.

- `polygon_exact.py`: exact (Fractions) vertex enumeration of the hexagon; vertex values with mpmath (50 digits).
- `sine_products_old.tex`, `sine_products_new.tex`: the paragraph before and after.
- `sec_three_new.tex`: the whole subsection with the new paragraph.

In the paper since 2026-12-07 (with the referee's fixes; see `referee/`).
