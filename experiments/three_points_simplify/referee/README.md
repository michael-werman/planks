# Referee check of the revised Proposition prop:three (2026-12-07)

- `packet.md`: what the referee subagent was given (statement, proof, definitions).
- `check_polygon.py` (exact, Fractions; vertex values in floating point): vertices of the hexagon in "Sine products".
- `check_pieces.py` (exact, Fractions): vertex enumeration of pieces I-IV; every vertex satisfies eq:sixarc-G for
  the stated k.
- `check_float.py` (floating point only): random sanity check of max_k min_j F^j_k >= 1/4.

Verdict: correct. Fixes applied in the paper:
1. Collinear case: the final paragraph now names the point (midpoint of the larger arc cut off by the one chord, at
   distance 1 + dist(0,L)), so the statement's second clause is proved for collinear vertices too.
2. "A linear condition": noted that the smaller argument c and the window s satisfy c <= s/2 and s <= 1.
3. Wording: dropped "0 <=" in "Sine products"; rewrote the last sentence of "A linear condition"; said that the
   reversal sends G_k to G_{2-k}; named the inequality x+y <= q+r used in III; noted that D, E may equal A or A'.
