# Fourth full referee review of Paper I (2026-12-07)

Eight referees reviewed paper1/main_short.tex at commit 5c2a2be: sections 1-7, and one reviewed the whole paper.
This round the packets also include the conjectures, named theorems and definitions from the introduction.

Every labelled result was found correct, and there were no fatal issues. MERGED.md is the merged list:
- A: inaccuracies and gaps;
- B: references and reproducibility;
- C: clarity, notation, redundancy, English;
- D: optional.

A, B and C were applied; D was not.

Files:
- `[1-7]_*.md`: the referee packets, built by `build.py`. The whole-paper packet, a full copy of the paper, is not kept.
  `8_whole_paper/*.txt` holds that referee's label, reference and citation lists.
- `[1-7]_*/`: the referees' check scripts. Scripts named float_* are floating point. The others use exact arithmetic
  (Fractions/sympy). They check the review only; they are not certificates.
- `R1_report.md`-`R8_report.md`: summaries of the referee reports.
- `apply/edits.py`: the scripted edits. Each replacement asserts that its source text occurs exactly once. Two wording
  fixes from the referee check below were made after it.
- `apply/ref/P1_changed_claims.md`, `P1_check/`, `P1_report.md`: the referee packet for the changed claims, its check
  script (floating point), and a summary of the report. Verdicts:
  - A2, op:stability(ii), d=2: correct. Applied: "equidistribution would give the bound pi of Conjecture 1".
  - A5, Contributions: the qualifiers are accurate (N = p_d(n), all large n, d -> infinity). Applied: the bound is
    stated as an inequality |A|^d/(d! N) <= (2+o(1)) d log d, "of polynomial order in d".
  - A6, the pencil identity and its justification: correct.

Main changes:
- A1 and A5 correct mistakes I introduced in round 3:
  - A1: H_0..H_{K-1} -> H_1..H_K in the proof of Lemma caps;
  - A5: "only for some n" understated the result; with the blow-up the bound holds for all large n.
- A2: a false sentence in op:stability(ii) was replaced. Two lines of n/2 points give more than pi, so the claim now
  applies only to sets with no three points collinear.
- A3, A4, A9: App C and Section 5.3 now match the code:
  - only the recorded outcome of the run is used;
  - D has 10 coordinates;
  - floating point also chooses the coordinate to bisect;
  - points are less than 10^-30 apart;
  - 13 372 144 certified boxes.
- A10: eta -> eta_0 in the abstract and Section 1.1.
- A11: the table caption names the clusters.

B:
- B1: the lambda2_five and second_moment certificate links are pinned to commits, as lambda3_four was.
- Provenance of certificates/lambda3_four at f9e4144: verified. All five scripts at that commit match the current
  files and the SHA-256 recorded in the logs.

Not applied:
- The D items.
- R6.C2 (cite theta_k differently in the proof of Theorem flats(c)) conflicts with R8.12. We kept the round-3 text and
  applied only the sigma_d citation.
- R3.1 (Verreault Lemma 2.5): this was checked against arXiv:2203.05540v2, as cited, so no change was made.

Build after the edits: 34 pages, 0 overfull boxes, no undefined references.
