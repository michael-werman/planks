# Simplifying the proof of Lemma lem:B-lemma2-flats (Paper I, Section 2.1), 2026-12-07

In the paper since 2026-12-07. Suggested by an outside review: replace the projector calculation in (ii).

- `proof_new.tex`: new proof of (i) and (ii). The direction space of the y_i is written as the image of
  B_s(u,mu) = (u, mu w + s C(u)), an injective linear map that tends to B_0 with image E_0 + R(0,w). This gives (i)
  and the setting of (ii) together, and removes the choice of indices i0, i1 and the basis argument. The
  projector estimate itself is kept, as it is short. (iii) is unchanged.
- `check_param_float.py` (floating point only): image of B_s = span(y_i - y_0); the distance error decreases with s.
- `referee/`: the referee packet, its checks (`check_lemma.py`, exact with sympy, except the final estimate, which is
  floating point) and output. Verdict: correct; cosmetic fixes C1-C6 applied in `proof_new.tex`.
