# Fifth full referee review of Paper I (2026-12-08)

Eight referees reviewed paper1/main_short.tex at commit 2518222: sections 1-7, and one reviewed the whole paper. This
is the first review after the revised proof of Proposition 5.1 (large-arc case first). R4 checked it by hand and
exactly, with 300 000 random rational t and about 770 000 grid points, and found no gap.

Every labelled result was found correct, and there were no fatal issues.
- R1-R6 found no mathematical gap.
- R7 recommends acceptance with fixes.
- R8 recommends major revision, for non-mathematical reasons: the source [FM] is unseen, the AI note, and density.

MERGED.md is the merged list:
- A: inaccuracies;
- B: references and reproducibility;
- C: clarity, notation, English;
- D: for the author.

A, B and C were applied; D was not.

Files:
- `[1-7]_*.md`: the referee packets, built by `build.py`. The whole-paper packet, a full copy of the paper, is not
  kept. `8_whole_paper/` holds that referee's scripts.
- `[1-7]_*/`: the referees' check scripts. Each script says whether it is exact or floating point. They check the
  review only; they are not certificates.
- `R1_report.md`-`R8_report.md`: summaries of the referee reports.
- `apply/edits.py`: the scripted edits, 51 replacements. Each one asserts that its source text occurs exactly once.
  Hand edits made afterwards are listed at the end of the file.
- `apply/ref/P1_changed.md`, `P1_check/`, `P1_report.md`: the referee packet, check script and summarised report for
  the changed claims. All five were found correct. One fix was applied: "for all $d\ge2$ and $n>d$" in the opening
  of Section 4.

Main changes:
- A: overstatements were narrowed:
  - additive structure of lines in R^m;
  - what [FM] contains;
  - what Lemma incidences shows;
  - whether lambda_d(n) is attained.
- A: Section 5.3 and App C now match the code: the order of DOM, ORD and INF; the test WIN; and that the run is part of
  the proof.
- A: wording fixes in Section 5: "Moreover", "in the limit ... exactly", "up to sign".
- B1: the certificates/ and COMPUTATIONS.md links are pinned to commit 2518222, like the other certificate links.
- C: wording, notation and cross-references throughout; see MERGED.md.

Not applied:
- The D items.
- Re-raised points already checked in earlier rounds: Janson, Verreault, GKP, JP and Haanpaa.
- R6.5's restatement of theta_k in the proof of Theorem flats(c), which conflicts with R8.12 (round 4). Only its
  citation part was applied: Proposition B-blowup(c) for sigma_d.

Build after the edits: 34 pages, 0 overfull boxes, no undefined references.
