# Full referee review of Paper I (2026-12-07)

Eight referees (sections 1-7 and the whole paper) reviewed paper1/main_short.tex at commit 07f0ec8. Every labelled
result was found correct; there were no fatal issues. MERGED.md is the merged list of findings.

- `[1-7]_*.md`: the referee packets (section text sent to each referee). The whole-paper packet is not kept (it was a
  full copy of the paper).
- `[1-7]_*/`: the referees' check scripts. Files named float_* are floating point; exact_*/check_* use exact
  arithmetic. They are checks of the review only, not certificates.
- `apply/edits_A.py`, `apply/edits_BC.py`: the scripted edits that applied A1-A14 and B1-B3 and C1-C6 of MERGED.md
  (each replacement asserts its source text occurs exactly once). They were followed by small hand edits after the
  referee checks below.
- `apply/ref/A6.md`, `A7.md`, `A8.md`: referee packets for the changed proof text. Verdicts:
  - A6 (Barrier Theorem (a) by compactness and the zone theorem): correct. Clarifications applied: the set of spanned
    hyperplanes is nonempty, convergence means convergence of (u,m), the Lipschitz bound gives uniform convergence,
    and the zone theorem is applied to the distinct limit hyperplanes.
  - A7 (theta_k from a restricted additive basis in Theorem 6.1(c)): correct; exact check (Fractions) for n <= 7.
  - A8 (tiny triangles in Remark rem:boundary): correct. Clarification applied: why the parametrisation covers
    the disc.

B (references), checked against the sources on 2026-12-07:
- B1: [BL, Thm 3.1] (arXiv:0903.4842v1) allows tubes around arbitrary lines; [AKP, Thm 8.2] (arXiv:1404.0871v3,
  m >= 2) allows cylinders congruent to X x R^m. With unit weights both give exactly k rho^(d-j) >= beta_{d,j}.
  Cor 8.3 is the case m = 2. Wording changed to "with all weights 1".
- B2: Haanpaa's n'_ss excludes a = b (strict sum covers); Table 1 gives n'_ss(12) = 56, Table 4 lists the set.
  This is as cited; a comment was added.
- B3: GKP Definition 1.14 / Corollary 1.15: width = full angular width (twice the geodesic radius). These numbers
  hold only in arXiv:2112.05382v5 (v2: 1.10/1.11, v3: 1.11/1.12, v4: 1.13/1.14), so the bibliography now names v5.

Skipped from C2: the other local symbol clashes listed there (sigma, Delta(t), tau/s/t_k/q in Sec. 5, delta_H, theta,
x_k, Q, c), which are unambiguous in context.
