# F3: submission readiness of Paper I (`paper1/main_short.tex`), 2026-12-14

Scope: source `paper1/main_short.tex` (identical to HEAD a6c269e; the PDF `main_short.pdf` was built from it on
2026-12-14 05:52 with no LaTeX warnings and no overfull boxes; 36 pages). The repository was checked at the commit the
paper cites, 25182226890ddd64eb45a8ee069fd6291a95b0c2 (2518222), with `git show` and `git ls-tree` only. Nothing in the
repository was modified; reruns were done on copies in a scratch directory.

## 1. TODO comments in the source

| Line | Comment (short) | What the author must do | Class |
|---|---|---|---|
| 163-165 | Theorem A of the long version (test measures, 1+c_d, liminf n^d λ_d(n) ≥ d!(1+q_d)) and the results on small n > 6 and points anywhere are not in this version; decide where they go and whether to tell the editor. | Decide the fate of this material (later paper, or dropped). If a long version is public (e.g. on arXiv) or will be submitted elsewhere, say so in the cover letter. | **Must-do** (decision and cover letter), then delete. |
| 283 | `TODO verify ref`: CHLL checked only bibliographically; the parity-check analogy is ours. | Nothing is required: the sentence is a generic pointer, and the AI note already says that CHLL was checked only bibliographically. Optionally check the book. | Can stay as a comment; delete from the submitted source. |
| 1632 | Zenodo DOI and commit; cite the archived version in §8 and in the data statement. | Archive a fixed release and cite its DOI and commit in §8 and in "Data and code availability". | **Must-do.** |
| 1941-1942 | Check and complete the AI note; list the arguments the AI proposed; model version and dates if the journal asks. | Check the target journal's AI policy, then complete or confirm the note (see also §3 and §4). | **Must-do.** |
| 1955-1957 | Some results were checked by AI referee sessions only; check them yourself before keeping "The author has checked and verified every proof". | Check them personally, or reword the sentence. The list is also out of date: `prop:uniform`, `cor:farpoints` and `lem:heights` no longer exist in the source. It also leaves out results rewritten later: the 1/45 proof of `prop:alld` with Lemmas two-caps, incidences and second-moment, and the six-arc proof of `prop:three` (both 2026-12-07, per COMPUTATIONS.md); Theorem `thm:tetra` and Appendix C (2026-12-05/06); and Lemma B-random (changed 2026-12-14, commit a6c269e). | **Must-do (blocking).** As it stands, the printed declaration may be untrue. |
| 1967-1968 | Archive a fixed version (git tag or Zenodo DOI, with commit) and cite it here and in §8. | Same task as line 1632. | **Must-do.** |
| 1998 | Obtain [FM] and replace the review-based statements. | This is obsolete. Lines 260-261 record that [FM] cannot be obtained (author, 2026-12-14), so the hedged attribution stays. | Delete. |
| 2020 | Hunter: known only from its zbMATH summary (`TODO verify ref`). | §1.4 already discloses this. Optionally obtain the PAMS paper (it has a DOI in the bibliography). | Can stay as a comment; delete from the submitted source. |
| 2027 | Janson: theorem number checked only in the 1997 preprint (`TODO verify ref`). | The paper cites `[Janson, Theorem 2]` in Appendix B. Check that number in the printed RSA version, or say that it is the preprint's numbering. | Should do (low effort). Otherwise the AI note's disclosure covers it. Delete from the submitted source. |
| 2030 | Jia: known only from its zbMATH review (`TODO verify ref`). | §1.4 discloses this. However, the AI note lists only [FM] as known from a review (see §3). | Can stay as a comment; delete from the submitted source. |

Other comments that carry internal dates or check records and must not be submitted: lines 260-261, 1997, 1999-2000,
2025 and 2026. `make_submission.py` removes them all. I ran it on a scratch copy of `main_short.tex` and built the
result: 24 comment lines were removed, no TODO remained, and the PDF text is identical to `main_short.pdf`. The
committed `paper1/main_short_submission.tex` (2026-12-03) is stale and must be regenerated from the final source.

## 2. Computational claims against the repository at 2518222

All files the paper links to exist at 2518222: the tree; `certificates/`; `paper1/COMPUTATIONS.md`;
`certificates/second_moment/`; `certificates/lambda2_five/cert_lambda2_five.py`; `certificates/lambda3_four/`.
`certificates/`, `experiments/simplex_d3/` and `paper1/COMPUTATIONS.md` are unchanged between 2518222 and HEAD. Only
figure files changed in that range.

### Verified to match

- **Theorem 5.9 / Appendix C (λ₃(4) = sin(π/8)).** `cert_lambda3_four.log.txt` records the command
  `python3 cert_lambda3_four.py 4 4096 30 500000` (MINLOG2 = 30, which matches the paper's 2^-30). The run figures in
  the log match the paper exactly:
  - 27,066,615 boxes processed, 13,533,308 leaves and 13,533,307 splits ("one more leaf than splits");
  - leaves DOM 137,686, ORD 2,272,016, INF 2,923,504, WIT 8,131,320, WIN 68,782;
  - 0 proposals rejected;
  - "smallest longest side of a split cell: 2^-5.0", which matches "no box with all sides below 2^-5 needed splitting";
  - S_HI − S_LO = 2.58e-31, below the paper's 10^-30;
  - the exact volume check is True;
  - wall time 2373.6 s, which matches "about 40 minutes on four cores".

  The independent check (`verify_independent.log.txt`) reports 13,372,144 leaves, which matches the paper. It uses
  `proposals.py`, so it is driven by the same proposal code, and its docstring gives a sharper chordal bound for St and
  a different split rule, as the paper says. The SHA-256 values recorded in the logs are equal to the files at
  2518222: `cert_lambda3_four.py` 6cf4968b…, `exact.py` 9d0b50fd…, `proposals.py` c84c2ce5…, `check_step1.py` 5962839b…,
  and `verify_independent.py` d26513e2…. These runs take about 30-40 minutes and were not rerun.
- **λ₂(5) ≤ 0.1705.** The point set in the paper matches the script and NOTES.md exactly. The certificate works with
  ε = 341/2000 = 0.1705. Log hashes match the files at 2518222 (56dd55dc…, f7a2b24d…). I reran both scripts with
  `python3 -I -B` on copies (Python 3.13.18). Both exit 0, and apart from runtimes the output is identical to the
  committed logs (0.007 s and 0.14 s). {0,1,2,4,7} covers Z₉.
- **Proposition 4.7 (prop:alld) and Corollary 4.8.** `check_one_case.log.txt` checks exactly the comparison
  18(46/45 − 45/46) < 1 − r² − 2r³ with r = 46/135 stated at the end of the proof, together with 23/135 > 0.170,
  1297 > 36², 577 > 24², the K ≥ 4 positivity and g < 1/12. The hash matches (ee644b13…). Rerun: exit 0, same output.
  One small gap: the proof states 1 − 4K⁻² − 16K⁻³ ≥ 1/2, but the script checks only > 0. Positivity is what the
  argument needs.
- **Lemma 3.2 (B-seed).** `certificates/blowup_bases/check_seed56.py` (hash cfda3566… matches) covers all 56
  residues. Rerun: exit 0, same output. The script does not check the paper's table, so I checked it separately in
  exact integers. All 36 entries b ↦ r satisfy a + b ≡ r (mod 56) with a < b in A₅₆. They are distinct and disjoint
  from the 20 residues 0+b and 1+b, and together they cover Z₅₆. The attributions to Haanpää's Tables 1 and 4 could
  not be checked offline.
- **Proposition 5.3, confirmation only.** `check_sixarc.py` and `verify_independent.py` find 14/18/6/6 vertices and
  132 products. Both hashes match, and both reruns exit 0 with the same output (1.2 s and 12.8 s). The script's
  regions are defined without t_i < 1/3, as the paper says. The two branch-and-bound checks also match their logs
  (hashes c7657cee… and b2b595db…) and pass on rerun (1.4 s and 3.5 s): `lambda2_three/cert_lambda2_three.py 60` and
  `lambda2_three_independent/verify_independent.py --max-depth 120 --audit 50`.
- **Simplex search (floating point).** The logs `experiments/simplex_d3/log_d3_seeds0-63.txt` and
  `log_d4_seeds0-39.txt` report "best 0.3830729; 64 runs" and "best 0.3116953; 40 runs". These match the paper's
  0.38307 and 0.31170.

### Mismatches and problems

1. **Runtime of λ₃(4).** The paper and the log say about 40 minutes (2373.6 s). `paper1/COMPUTATIONS.md` says
   "Runtime: about half an hour on four cores". That is stale: per NOTES.md, the run before the referee fixes took
   1857 s.
2. **Normalisation of σ_d.** The paper now defines σ_d = lim p_d(n)/C(n,d), giving σ₂ ≥ 7/9 and π/(2σ₂) ≤ 9π/14. At
   2518222 the repository uses the old normalisation σ_d = lim p_d(n)/n^d:
   - `check_seed56.py` docstring and output: "sigma_2 >= 56/144 = 7/18";
   - the folder name `certificates/sigma2_seven_eighteenths/`;
   - COMPUTATIONS.md: "liminf n^d lambda_d(n)/d! >= kappa_d";
   - `paper1/main_short.tex` at 2518222 itself: 7/18 and 9π/7.

   The paper changed in 9327830 ("one normalisation", 2026-12-12), after the pinned commit.
3. **The pinned commit is older than the paper.** 2518222 is 6 commits behind the version to be submitted, so its
   `paper1/main_short.tex` (which COMPUTATIONS.md describes) is an older version of the paper.
4. **Root `README.md` at 2518222**, which is the landing page the paper links to, is stale and contradicts §8:
   - it gives Paper I's title as "…covering by neighbourhoods of spanned flats";
   - it gives the main file as `main.tex`;
   - it calls `gamma6_gamma5` "the only computer-assisted result (Paper I, Remark 4.5, on the hexagon)";
   - it calls `certificates/lambda2_three/` "the computer part of the proof that λ₂(3) = 1/2" (the paper's proof is by
     hand);
   - it cites "Paper I, Theorem A and Appendix A" (not in this version), "the table for d = 2 is Paper I, Appendix C"
     (Appendix C is now the tetrahedron and the table is in Lemma 3.2), and "Paper I, Lemma 3.3" for A₅₆ (now
     Lemma 3.2);
   - it does not mention `lambda3_four`, `lambda2_five` or `lambda2_three_sixarc`, and its "Rerunning the checks"
     section leaves out both computer-dependent results.
5. **"each log records the SHA-256 hashes of the scripts it ran" (Appendix C)** is only partly true. The main log
   records the driver and the three modules it imports. `verify_independent.log.txt` records only
   `verify_independent.py`, although the script imports `proposals.py`. Its run (2026-12-04) predates the first commit
   of `proposals.py` (56f0a16, 2026-12-05), so the proposal code behind the count 13,372,144 is not pinned by a hash.
   Soundness is not affected, because proposals are untrusted. Either reword the claim or rerun with the module hash
   recorded.
6. **"every script, path, parameter and runtime is listed in paper1/COMPUTATIONS.md" (§8)** is overstated.
   COMPUTATIONS.md gives no command line or parameters for λ₃(4) (4 workers, 4096 items, MINLOG2 = 30, CAP = 500000)
   or for λ₂(5) (maxdepth 40, ε = 341/2000). It gives no runtime for λ₂(5), for the Lemma 3.2 check, for the
   independent λ₃(4) check (1835 s), or for the simplex searches (983 s and 2008 s). All of these are in the logs and
   NOTES. Add them, or say "in COMPUTATIONS.md and the logs it points to".
7. **Minor.**
   - §8 claims an exact confirmation of Lemma 3.2 but gives no path, whereas COMPUTATIONS.md has one.
   - COMPUTATIONS.md writes λ for the INF multipliers; the paper uses ξ.
   - COMPUTATIONS.md places λ₂(5) in "Section `sec:intro-upper`", but it is stated in §1.2 and certified in §8.
   - `cert_mutation_tests.log.txt` (2026-12-04) predates the referee fixes and records only its own hash. It is not
     cited in the paper.
   - Section 4 of `lambda3_four/NOTES.md` says "All runs on 2026-12-04", but the main log is dated 2026-12-06.

## 3. Front and back matter, figures

- **Title:** "Planks through points: covering by spanned hyperplanes". It fits the main content. §6 also treats j-flats
  and other bodies, which is acceptable.
- **Author block:** name, affiliation with postal address, email and ORCID, and an empty `\date{}`. Complete.
- **Abstract:** about 224 words if each formula counts as one word, and 266 tokens in the PDF text. This is close to
  the common 250-word limit; check the target journal's limit.
- **Keywords:** reasonable. "Zone conjecture" is now a theorem; "zone theorem" or "Fejes Tóth zone conjecture" may
  read better.
- **MSC 2020:** these judgements are from the code titles as I know them; check them at msc2020.org.
  - 52C17 (packing and covering in n dimensions) fits.
  - 52A40 (inequalities and extremum problems in convex geometry; Bang and plank-type inequalities) fits.
  - 52C35 (arrangements of points, flats, hyperplanes) fits the spanned hyperplanes.
  - 11B13 (additive bases, sumsets) fits the restricted additive bases.
  - Optional additions: 52C15 for the planar results, and 52-08 for the computer-assisted proof.
- **Declarations:** funding, competing interests, and data and code availability are present; an AI note is present.
  There is no author-contributions or ethics statement, which is normally not needed for a single-author mathematics
  paper; check the journal's template.
- **Data statement compared with §8:**
  - The data statement links the moving repository root with no commit, while §8 pins 2518222. Neither cites an
    archive yet (see the TODOs).
  - The links will work only if 2518222 has been pushed and the repository is public. The local clone has no
    remote-tracking refs, so I could not confirm either, and I did no web access.
- **AI note compared with §1.4:**
  - §1.4 says [FM], [Hunter] and [Jia] are known only from zbMATH reviews. The AI note's list of qualifications names
    only [FM]; add Hunter and Jia.
  - Several sentences in the note begin with a bracketed citation number ("[37] was checked…"), which is poor style.
    Use author names.
- **PDF metadata:** the Title and Author fields are empty. Consider `\hypersetup{pdftitle=…, pdfauthor=…}`.
- **Figures** (pages 3, 4 and 20; font sizes estimated from the matplotlib sizes and the scaling in the source):
  - **Figure 1** (`fig5_d3_pencil.pdf`, scaled to 0.61).
    - Most text is about 8 pt, but the subscripts of p₁…p₄ are about 5.5 pt and the p₂ label crosses plane edges; it
      is the smallest text in the paper.
    - In the right panel, the "E" label sits on the crossing lines at the centre.
    - The left panel's title "s = 0.3" uses s, which neither the caption nor the nearby text defines.
    - Content is consistent with the caption: four planes at π/4, and the marked point at 45° is sin(π/8) from the
      lines at 22.5° and 67.5°.
    - Suggest enlarging the labels, defining s in the caption, and moving the "E" label.
  - **Figure 2** (`fig3_sums.pdf`, scaled to 0.75): text about 8-9 pt, legible. I checked every chord label (pair sums
    mod 6) and the line directions π(b+b′)/6 + π/2 on the right against the caption; all are consistent.
  - **Figure 3** (`fig8_sixarc.pdf`, scaled to 0.91): legible. The grey t_k labels are small, about 6-7 pt for the
    subscripts. Counter-clockwise order Q₀…Q₅, chords [Q_k, Q_{k+3}], arc labels t_k and M₁ at the midpoint of the arc
    Q₁Q₂ all agree with the caption and the text.
- **Bibliography:** 40 items. Every item is cited and every citation resolves.

## 4. Material that should not go to a journal

- **Visible in the PDF:** no TODOs, no internal notes, no local paths, and no private URLs. The only dates are the
  standard "accessed …" dates in the [Green] and [OEIS] entries. No dates of internal checks are visible.
- **In the source only** (removed by `make_submission.py`):
  - the 10 TODO comments in §1;
  - internal check records with dates (lines 260-261, 1997, 1999-2000, 2025-2026);
  - the note "author, 2026-12-14" about [FM].

  Submit only the comment-stripped file, regenerated from the final source. The committed
  `main_short_submission.tex` is from 2026-12-03 and is stale. arXiv keeps comments in the source it serves, so the
  same applies there.
- **Printed declaration not yet true:** the AI note says "The author has checked and verified every proof", and the
  TODO at line 1955 says this is not yet so. This must be resolved before submission.
- **Repository contents:** the paper links to the whole repository. At 2518222 it contains `paper1/main_short.tex`
  with all these comments, the long version `main.tex`, `removed_round10.tex`, and many internal notes and referee
  logs in `experiments/`. Check that the author is content for all of it to be public, or point the paper to a
  cleaned archive.
- **Unused definitions:** `macros.tex` defines `thmA` and `thmB`, which this version does not use. This is harmless.

## Must do before submission

1. Check personally the results listed at line 1955, and the later rewrites listed in §1, or reword "The author has
   checked and verified every proof". Then complete the AI note (journal policy; arguments proposed by the AI; add
   Hunter and Jia to the "reviews only" list).
2. Decide where Theorem A and the other long-version results go, and mention any public long version in the cover
   letter (line 163).
3. Update the repository so that it matches the paper:
   - root `README.md`: title, main file, which results are computer-assisted, the lambda3_four and lambda2_five
     entries, lemma and appendix numbers, rerun commands;
   - `COMPUTATIONS.md`: runtime "about 40 minutes", commands, parameters, runtimes, ξ notation;
   - the σ normalisation (7/9 rather than 7/18) in `check_seed56.py` text and the related notes.
4. Commit and push, make the repository public, archive that commit (Zenodo DOI or tag), and cite the DOI and the
   full commit in both §8 and the Data and code availability statement (TODOs at lines 1632 and 1967). Repin every
   `tree/<commit>` link to the new commit.
5. Fix or soften two claims in the paper: "each log records the SHA-256 hashes of the scripts it ran" (the independent
   λ₃(4) log lacks the `proposals.py` hash) and "every … parameter and runtime is listed in COMPUTATIONS.md".
6. Regenerate the comment-free submission source with `make_submission.py` from the final `main_short.tex`, and build
   and check it.
7. Recommended: check the Janson Theorem 2 number in the printed version. Enlarge the Figure 1 labels and define s in
   its caption. Check the abstract length and the MSC codes against the chosen journal. Set the PDF title and author
   metadata. Delete the obsolete [FM] TODO.
