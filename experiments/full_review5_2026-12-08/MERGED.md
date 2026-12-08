# Fifth full referee review of Paper I (commit 2518222), merged

The eight referees were:

| Referee | Part reviewed |
|---|---|
| R1 | constructions |
| R2 | additive bases (with Apps A, B) |
| R3 | lower bounds |
| R4 | three points, window (incl. the revised proof of Prop 5.1) |
| R5 | tetrahedron, certificate code |
| R6 | flats (with App D) |
| R7 | abstract, introduction, open problems |
| R8 | whole paper |

Verdict: every labelled result is correct, and there is no FATAL issue.
- R1-R6 found no mathematical gap; the revised proof of Prop 5.1 was checked by hand and exactly (R4, R8).
- R7: accept with fixes.
- R8: major revision, for non-mathematical reasons: the source [FM] is unseen, the AI note, density.

## A. Inaccuracies (fix)
- A1 (R6.1) Sec 6: "lines in R^m have no additive structure" is too strong -> "we know no analogue of".
- A2 (R7.1) Related work: the planar bound is credited to [FM] beyond the review's evidence -> "and possibly".
- A3 (R3.6) Sec 4 opening: Lemma incidences bounds the levels (in mean square), not the heights.
- A4 (R7.4) "lambda_d(n) need not be attained" -> "it is not clear that lambda_d(n) is attained".
- A5 (R5.4) Sec 5.3: the run uses the test WIN (which applies Lemma caps), not Lemma caps directly.
- A6 (R5.1) Sec 5.3: DOM, ORD, INF exclude (N), (O1)-(O3), (F), in that order.
- A7 (R5.6) App C: the run is part of the proof; only its statistics are not needed.
- A8 (R5.7) App C: the independent log records the hash of its own script only.
- A9 (R4.1) Prop 5.1: "Hence" -> "Moreover" (the collinear case is separate).
- A10 (R4.2) Sec 5.2: "in the limit ... but exactly in an explicit neighbourhood".
- A11 (R4.3) After Prop window: "the normals are, up to sign, within alpha".

## B. References and reproducibility
- B1 (R7.9, R8.3) Pin the certificates/ and COMPUTATIONS.md links to commit 2518222.
- No action, already checked in earlier rounds (paper line "The theorem and problem numbers cited from ... were checked
  in their arXiv versions"):
  - R2.1 Janson's Delta-bar over unordered pairs;
  - R3.1 Verreault Lemma 2.5 (arXiv v2);
  - R3.4 GKP Cor 1.15;
  - R7.2 JP Theorem 1 for all d;
  - R2.5 Haanpaa tables (the proofs use only the verified lower bound).

## C. Clarity, notation, English
- C1 Section 2 (R1.1-R1.7):
  - cor:simplex: statement wording, the gap description, and a definition of delta(s);
  - "we call the a_i the lifts";
  - affine dependencies of the base points, and "d-subset";
  - "(operator norm)";
  - name the weights c^F_k in Lemma moment.
- C2 App A idea (R2.3): {l_j} x X_j in Z_N0 x Z_M; "The key step".
- C3 Section 4 (R3.3, R3.5, R3.7, R3.8):
  - Lemma tilt comma;
  - "K lambda_d(n) >= 1 + 1/45";
  - "With P, eps and v as above" in Lemmas incidences and second-moment;
  - Lemma bang: hypotheses reordered.
- C4 Section 5.1-5.2 (R4.4, R4.5, R4.7):
  - the overview of the sine-product inequality;
  - Remark 5.2 "(up to shifting and reversing the indices)";
  - Lemma W(b) "(used in Appendix C)".
- C5 Section 5.3 / App C (R5.2, R5.3, R5.5):
  - "corresponds to a point of";
  - define q_k there;
  - "rationals xi_l".
- C6 Section 6 / App D (R6.2-R6.8):
  - state the limsup conclusion in (b);
  - define the vector of ones;
  - the j=1 sentence in Remark flats-lower;
  - cite Prop B-blowup(c) for sigma_d;
  - name the transversal index set I;
  - first sentence of Sec 6;
  - the "angles of order" sentence.
- C7 Introduction / Section 7 (R7.3, R7.5-R7.9):
  - "(as p_d(d+1)=d+1)";
  - quantifier order for eta_0;
  - "up to rotation";
  - "(Appendix D)";
  - the English of op:stability(ii);
  - "of that proof".
- C8 (R8.7, R8.8, R8.10b):
  - "with Corollary simplex" in Thm 5.7 and App C;
  - Table: "(computer-assisted)";
  - split the long flats sentence in Sec 1.1.

## D. For the author (not applied)
- Literature and the author's own text:
  - R8.1 / R7.1 Obtain [FM] before submission (the author's TODO).
  - R8.2 AI note vs the source comment listing AI-only checks (the AI note is the author's text).
  - R8.11 Results known only through zbMATH reviews: [FM], [Hunter], [Jia].
- Presentation and scope:
  - R8.3 One archived release (DOI) for all programs.
  - R8.4 Move the contraposition (eta_0, c n^{d/2}) into Sec 4.3 as a numbered corollary.
  - R8.5 Significance:
    - a motivation paragraph;
    - name the main results and rename the Barrier Theorem;
    - give per-(d,n) constants (R3.9);
    - shorten (move Rem 6.3, Rem 3.5, Cor 4.9, the lambda_2(5) example; or split off flats).
  - R8.10a Shorten the abstract (cut the eta_0 sentence). R8.12 Redundancy between Sec 5.3, Sec 7.1 and App C.
- Notation and source cleanup:
  - R8.6 / R4.6 Notation overloads (M, s, Phi, delta, eta; cap levels t_k).
  - R8.9 Unused macros in macros.tex (not ours to edit).
  - R2.4, R3.2 Remove the dated % comments before posting the source.
- Minor and optional:
  - R2.2 Lemma B-random holds for d >= 2 (the hypothesis d >= 3 is unused).
  - R2.6 The o(1) in Prop B-random is slow (no change needed).
- Kept from earlier rounds: R6.5, restating theta_k locally in the proof of flats(c), conflicts with R8.12 (round 4);
  the round-3 text is kept.
