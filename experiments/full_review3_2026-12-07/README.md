# Third full referee review of Paper I (2026-12-07)

Eight referees (sections 1-7 and the whole paper) reviewed paper1/main_short.tex at commit b9464b3. Every labelled
result was found correct; there were no fatal issues. MERGED.md is the merged list (A: inaccuracies and gaps,
B: references and reproducibility, C: clarity, notation, redundancy, English, D: optional). A, B and C were applied;
D was not.

- `[1-7]_*.md`: the referee packets, built by `build.py`. The whole-paper packet (a full copy of the paper) is not
  kept; `8_whole_paper/consistency_checks.py` is that referee's script.
- `[1-7]_*/`: the referees' check scripts. Scripts named float_*/explore_* are floating point; the others use exact
  arithmetic (Fractions/sympy), except the 30-digit g_i check in 4_three_window/check_constants_exact.py. They are
  checks of the review only, not certificates.
- `R1_report.md`-`R8_report.md`: summaries of the referee reports.
- `apply/edits.py`: the scripted edits (each replacement asserts its source text occurs exactly once), followed by
  small hand edits after the referee checks below.
- `apply/ref/P1-P3.md` and `apply/ref/P1-P3/`: referee packets and check scripts for the changed proof text. Verdicts:
  - P1 (consequence of the Barrier Theorem by contraposition, and the new inequality
    n^d sin(pi/(2 binom(n,d))) >= (pi/2) d! for n > d): correct; uniformity of eta in n confirmed. Applied: the last
    step n pi^2 <= 24 n^2 <= 24 binom(n,d)^2 of the inequality, "n > d" in the second case, and "(d+1)-point
    configurations" instead of "simplices".
  - P2 (Lemma B-moment proof, re-indexed; Corollary simplex, now affinely independent for every s): correct. Applied:
    the reason every d points span H_0, and the explicit linear map (u,v) -> (u,(s'/s)v).
  - P3 (upper bound of Theorem flats(c), now by reference to the Construction Theorem proof): correct. Applied: why
    Lemma B-lemma2-flats(iii) applies (moment curve, distinct x_k), and that negation preserves gaps.

Main changes (A): the abstract/introduction consequence of the Barrier Theorem had claimed eta uniform in n for the
asymptotic bound without justification; it now uses (a) for bounded n with the inequality above, and (b) for large n.
Barrier proof (a) restates its hypotheses and (b) states delta in [0,1); op:dim, Contributions and op:stability(ii)
were narrowed to what is proved; App C wording now matches the code (splitting rule, sign normalisation of (u_i,m_i));
Lemma caps no longer says "distinct"; Corollary simplex holds for every s.

B: B1 -- abstracts of GS85 and HHO could not be reached (IEEE, zbMATH and Elsevier refused automated access); the
text now presents the parity-check analogy as ours ("on covering codes see [GS85, CHLL]") and source comments mark
HHO, Kohonen, GS85 and CHLL "TODO verify ref". B2 -- the certificate link is pinned to commit f9e4144 (the last commit
touching certificates/lambda3_four), and the text says the logs record the SHA-256 of each script.

Not applied, or applied in part:
- C5, rem:ellipsoid: c renamed x_0; the offset h was kept (renaming it to tau or m would clash with tau_H or with
  m = d-j+1 in that section).
- C7: only theta -> theta_{n,d} (Section 4) and varsigma_k -> T^-_k (Lemma A.1); the other clashes are D5.
- R8.12 (delete the recap of hypotheses in the Barrier proof (b)) conflicts with R3 (restate more); we kept the recap.
- Dismissed: "theorem environment undefined" (defined in the preamble); packet-limit notes; earlier-checked
  references (Janson, GKP, BL/AKP, Haanpaa).

Build after the edits: 34 pages, 0 overfull boxes, no undefined references.
