# Referee review of Paper I, Section 4 (2026-12-07)

Not certificates; nothing in the paper depends on these files. Each folder holds what one referee saw
(`packet.md`: the statement, the proof and the definitions it needed) and the scripts it wrote. Scripts marked
exact use Python Fractions/ints; the others are floating point and exploratory. Run with `python3 -I -B`.

- `round1_full_review/` — review of the committed Section 4 (commit 2d48955), one referee per result:
  `1_bang` (lem:bang), `2_tilt` (lem:tilt), `3_second_moment` (lem:second-moment), `4_alld` (prop:alld, seven-case
  version), `5_large_n` (cor:bang-large-n), `6_nearcentral` (prop:nearcentral), `7_barrier` (Barrier Theorem and
  cor:barrier), `8_square` (rem:square). All found correct; the fixes they proposed are in commit 7422f57.
- `round2_changed_proofs/` — review of the changed proofs before commit 7422f57: `1_tilt`, `2_second_moment`,
  `3_alld` (one-case version, 1+1/45), `4_large_n`, `5_barrier`. All found correct; one false sentence after
  prop:alld ("gives more for larger d or n") was corrected.
