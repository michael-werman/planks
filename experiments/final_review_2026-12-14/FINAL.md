# Final pre-submission review: main_short.tex at a6c269e (2026-12-14)

## Reports

| Report | Reviewer |
|---|---|
| F1_report.md | journal referee, whole paper |
| F2_report.md | copy-edit and consistency |
| F3_report.md | submission readiness (TODOs, repository against paper, front matter, figures) |

My own automatic checks found:

- a clean build with 0 warnings;
- 40 bibliography entries, all cited, and no missing citations;
- 6 repository links, all pinned to commit 2518222, which is in the pushed history; every linked path exists there.

## Verdict

- No mathematical, numerical or cross-reference error was found:
  - F1 checked the hand proofs line by line;
  - F2 checked all 86 references and every repeated constant;
  - F3 re-ran 7 short certificates, with matching outputs and hashes.
- F1 recommends minor revision. Significance is moderate: the asymptotic gap is still wide (about 1.03 to 2.02 against π/2 for d=2), but the framing and the exact small cases are good.

## M. Must fix in the paper (I can apply these)

- **M1.** The abstract says "within a factor (2+o(1)) d log d of the conjectured asymptotic value". Conjecture 1 is only a lower bound, so say "of the conjectured lower bound π/2" (F1).
- **M2.** The statement of Main Theorem (d) should say that λ₃(4) is computer-assisted (F1).
- **M3.** Contributions (vi) has a garbled sentence (F1).
- **M4.** §1.4's "the Main Theorem (a) does so" is misleading, since the zone theorem already improves Bang's bound for central planks. Qualify it (F1).
- **M5.** The abstract relies on the unnumbered consequences after the Barrier Theorem and on Remark 4.12, which has its own proof. Make them Barrier Theorem (c) and Corollary 4.12 (F1).
- **M6.** Describe the method of the λ₂(5) certificate in one sentence (F1).
- **M7.** Move the citation version "Lemma 2.5 of arXiv:2203.05540v2" into the Verreault bibliography entry (F1, F2).
- **M8.** Table 1's lim inf/lim sup column headers make no sense for the simplex row (F2).
- **M9.** Typesetting (F2 items 2, 4–7):
  - line breaks inside citations, repository paths and nested formulas;
  - bibliography article-number labels and the Bang50/BY entries are inconsistent;
  - B_s/B_0 (linear maps) clash with B^d in Lemma 2.1;
  - h_i clashes with h.
- **M10.** Figure 1 (F3):
  - its text is about 5.5 pt;
  - its panel title uses an undefined "s";
  - its "E" label sits on top of lines.

  Fix in `make_fig5_d3_pencil.py` and regenerate.

## S. Simplifications (recommended by F1; your choice)

- **S1.** Barrier Theorem (a) follows from the zone theorem alone, in a stronger, non-asymptotic form: ρ(P) ≥ sin(π/(2K)) − max_H dist(0,H). Moving each spanned hyperplane to the parallel central one changes distances by at most that amount. GKP would then be needed only for (b). This is simpler and stronger, and needs a referee pass.
- **S2.** State Lemma 2.1 for hyperplanes only, and move the general-j version to Appendix D.
- **S3.** Cut Corollary 4.11, most of Remark 5.4, Remark 6.3 and other unused clauses, about 1.5 pages.
- **S4.** State the Main Theorem earlier in §1.
- **S5.** Move §6 (flats and other bodies) with Appendix D to a separate note, about 4 pages. This is a big decision.

## U. Author items before submission

- **U1. AI note** (you will fix it in Overleaf):
  - It should name [Hunter] and [Jia] as known only from reviews, as §1.4 says.
  - "[Tarski] was checked through secondary sources" is stale: Theorem A was read in the 1932 scan (experiments/refcheck_2026-12-08).
  - The TODO lists labels that no longer exist (uniform, farpoints, heights) and omits the proofs rewritten since 12-05. Decide on "The author has checked and verified every proof".
- **U2.** Archive a fixed version (Zenodo DOI or git tag) and cite it in §8 and the data statement (TODOs at l. 1632 and 1967).
- **U3. Repository documentation is stale** (F3). I can fix the documentation, but not the certificate code:
  - the root README has the wrong title and results, and old numbering;
  - COMPUTATIONS.md still says σ₂ ≥ 7/18 and gives the λ₃(4) runtime as "half an hour", where the log shows about 40 min;
  - some commands and runtimes are missing;
  - the independent λ₃(4) log does not hash the `proposals.py` it imports, while §8 says "each log records the hashes".

  After that, re-pin all links to the new commit or to the archive.
- **U4.** Regenerate the comment-free submission source with `make_submission.py` at submission time; the current one dates from 12-03.
- **U5.** TODO at l. 163: decide whether the long-version material (Theorem A, small n) gets mentioned.
- **U6. F1's questions:**
  - Quote GKP Corollary 1.15 in the text, so readers can match the definitions.
  - Say where else, apart from the pencil, ρ comes close to s₄ in the d=3 search.

## Applied (2026-12-14, at the author's request: "apply all M fixes and the repo docs")

- **M1–M10** were applied to `paper1/main_short.tex` and `paper1/figures/make_fig5_d3_pencil.py`, and the figure was
  regenerated.
  - **M5.** "If all spanned hyperplanes pass within δ_i of the centre…" is now Barrier Theorem (c). Remark 4.12 is
    now Corollary 4.12 (`cor:barrier-contra`). The referee accepted both: they are correct, and no reference to
    them dangles. Its two wording suggestions were applied.
  - **M9.** Several changes:
    - Lemma 2.1's linear maps are renamed Θ_s.
    - In Remark 4.13, h is renamed a.
    - The Lemma 4.5 and M formulas are now displayed.
    - Some formulas are grouped so they cannot break across a line.
    - URLs no longer break at underscores.
    - Article-number labels in the bibliography now all read "Paper No.".
    - The Bang50 and BY entries are harmonised.
  - **M10.** Figure 1: the text is larger, the undefined "s" is dropped from the panel titles, and the "E" label in the
    right panel now has a leader line.
  - The build is clean: 36 pages, 0 overfull boxes, 0 warnings.
- **U3 (repository documentation)**:
  - The root `README.md` has been rewritten for the current Paper I.
  - `paper1/COMPUTATIONS.md` now has:
    - the commands, parameters, runtimes and logs of every computation;
    - the λ₃(4) runtime as 40 minutes;
    - ξ in place of λ for the INF multipliers;
    - a note on the σ normalisation;
    - the missing `proposals.py` hash in the independent λ₃(4) log, stated openly.
  - Section 4 of `certificates/lambda3_four/NOTES.md` is corrected.
  - The paper's Appendix C sentence about log hashes is reworded to match.
  - No certificate code was changed.
- The repository links in the paper are re-pinned to the commit that contains these documents.
- **Not done**:
  - the AI note (U1; the author's);
  - the archive and DOI (U2);
  - the submission source (U4);
  - U5 and U6;
  - the S items.
