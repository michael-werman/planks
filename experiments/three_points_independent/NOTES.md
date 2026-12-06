# Three points in the disc: an independent proof of λ₂(3) = 1/2

Status (2026-12-06): **refereed — correct but needs clarification (cosmetic only).**

`proof.md` is a second hand proof of Proposition `prop:three` of Paper I (λ₂(3) = 1/2). It was written as
step 5 of the Paper I correctness audit by an agent that saw only the statement and the definitions, not
the paper's proof. It was then checked by a fresh `referee` subagent that saw only the statement and this
proof. `proof.md` is copied unchanged; its §7 item 5 ("not referee-checked") is superseded by this note.

**Comparison with the paper's proof.** Same core idea (caps on the unit circle, a one-dimensional Helly
step, concavity of r(t) = arccos(1/2 + sin t), which is the paper's R(−t), and a Lipschitz vertex
constraint), but a different case split: by the position of the centre relative to the triangle (signs of
the offsets θ), instead of the paper's normalisation by max|τ|.

**Referee verdict.** No mathematical error and no missing step. The referee re-derived all six region
systems of the table directly (not only by relabelling), checked the symmetries (S1), (S2), exhaustiveness
of every case split, and every inequality chain by hand. Cosmetic notes, not applied to `proof.md`:
1. §0: in the collinear case, say explicitly that x = −u lies on S¹ at distance 1+h ≥ 1/2 from the line,
   so the first claim of the statement also covers degenerate triangles.
2. (S1): "every permutation": add that the checked permutations generate S₃.
3. Lemma 1: C denotes both a vertex and an angle, and ρ clashes with ρ(P); rename the vertex.
4. (N-III)(iii): "by symmetry assume p ≤ q" is the symmetry of that inequality in p, q (with η ≤ min(p,q)),
   not (S1).
5. §7 item 3: the margins quoted are too small; floating point gives H(π/12,π/12) − π ≈ 0.22 and
   K(π/12) − π ≈ 0.31 (only the bound via (R4) is tight). §7 is commentary, not part of the proof.
6. The equality-case remark rests on floating-point exploration and is not used in the proof.

**Scripts** (run with `python3 -I -B`; none is a certificate):
- `indep_verify_tree2.py`, `indep_verify_param2.py SEED N` (author; e.g. `1 100000`): floating point. About 2·10⁵ random triangles
  (vertices on S¹, triangles down to diameter 10⁻⁶) and 1.8·10⁶ random admissible parameter sets; the
  decision tree of §5 never failed.
- `ref_indep_exact.py` (referee): sympy, exact identities (Lemma 1 derivative, Lemma 2, (R4)).
- `ref_indep_r.py`, `ref_indep_float.py`, `ref_indep_tree.py` (referee): floating point. Grid checks of
  (R1)–(R6); 60k random triangles against a brute-force cap test; 400k random admissible data biased
  towards case (N-III).
