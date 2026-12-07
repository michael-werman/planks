# Full referee review of Paper I (commit 07f0ec8), 2026-12-07: merged findings

Eight referees:
- R1 Sec. 2;
- R2 Sec. 3 + App. A, B;
- R3 Sec. 4;
- R4 Sec. 5.1–5.2;
- R5 Sec. 5.3 + App. C;
- R6 Sec. 6 + App. D;
- R7 abstract/intro/open problems;
- R8 whole paper.

Every labelled result was found correct. There are no FATAL issues. Packets and check scripts are in this directory.

Dismissed after checking the source:
- "thmM/thmNC/thmK/conjecture undefined" (R1, R2, R5, R6, R7): they are defined in the preamble of main_short.tex.
- Janson ordered vs unordered pairs (R2): the paper already says "unordered pairs, as in [Janson]".

## A. Fixable (content)

| # | Where | Problem | Fix | Raised by |
|---|---|---|---|---|
| A1 | Sec. 5.1 intro | "a one-variable inequality reduces the claim to linear inequalities" is left over from the old Sine-products step. | "an inequality for products of two sines, on a hexagon in the (c,s)-plane, reduces ..." | R8 |
| A2 | Sec. 7.1, bullet on Prop. 5.1 | "exact enumeration of the vertices of the four pieces, with the sine products checked at them, confirms the last step" may describe the old version. | Say exactly what the scripts now confirm. | R8 |
| A3 | Sec. 1.2 | "Clusters on a circle are not always best" overclaims. Only circle clusters from additive bases (sin(pi/18)) are beaten. The floating-point optimum over real angles is pi/9 > 1.0904 pi/10, so the claim is very likely true but unproved. | "Clusters on a circle built from additive bases are not always best". | R7, R8 |
| A4 | Sec. 1.1 | "points may merge in the limit, and then lambda_d(n) is not attained ... no other case we know, including (2,4)": merging does not imply non-attainment, and Remark 4.10 says nothing about attainment. | "... so lambda_d(n) need not be attained. We know it is attained only for (2,3) (Prop. 5.1); for (2,4) we do not even know lambda_2(4) (Remark 4.10)." | R7, R8 |
| A5 | Sec. 1.1 Status | "lower bound ... holds for near-central simplices (the Barrier Theorem)": (a) is a liminf statement. | "holds in the limit for near-central sequences of simplices (the Barrier Theorem (a))". | R7, R8 |
| A6 | Abstract; Sec. 1.1 after the Barrier Theorem | Barrier (a), with n fixed, follows from the zone theorem by compactness; only (b) needs [GKP, Cor. 1.15]. | Adjust the attribution. Optionally give the 3-line compactness proof of (a). | R7 |
| A7 | Thm 6.1(c), proof of the upper bound | Uses "the theta_k of the proof of the Construction Theorem", i.e. a proof, not a statement. | Define the theta_k = pi(l_k + 1/2)/N from an additive basis {l_k} of Z_N on the spot (R6 gave the text). | R6 |
| A8 | Remark rem:boundary | The bound proved is for the three limit lines through (1,0), but rho(T_l) -> 1/2 needs rho(T_l) <= 1/2 + l/2, which is not stated. | Replacement text from R4: "The three limit lines have covering radius 1/2 (shown below), so 1/2 <= rho(T_l) <= 1/2 + l/2 by Prop. 5.1, and rho(T_l) -> 1/2." | R4 |
| A9 | Sec. 1.3 Contributions | Omits the main new results: Main Theorem (a) (with Prop. 4.6, Cor. 4.7), lambda_3(4) (Thm 5.7), Prop. 5.6, Thm 6.1. | Add them. | R8 |
| A10 | Sec. 1.2 | "We do not know whether other angles do better (Open problems op:limit and op:sigma)": neither problem asks this. | Add that question to op:sigma, or drop the pointer. | R7, R8 |
| A11 | Open problem 6 | "The inequality k rho^{d-j} >= 1 of Remark 6.2": the remark has beta_{d,j}. | "(Remark 6.2 with beta_{d,j} replaced by 1)" or restate. | R8 |
| A12 | Open problem 1 | "clusters shrinking towards the centre": for d >= 3 they shrink towards a (d-2)-flat. | "the clusters of Section 2 as s -> 0". | R8 |
| A13 | Sec. 1.2, chord rule | Stated for "a circle about the centre", but applied to Lemma 2.2's points, which lie on a circle through the centre. "this rests on the chord rule", but the proof uses partial fractions. | State it for any circle, with angles measured from its own centre; "For d=2 this is the chord rule" (R7 checked the direction exactly). | R7, R8 |
| A14 | App. D (and Lemma 2.1(iii)) | \Sph prints as S, the same letter as the cyclic shift S, in the same line. | Rename the shift (e.g. tau) in App. D; do not touch macros.tex. | R6 |

## B. References to verify (TODO verify ref; outside the packets)

| # | Reference | What to check |
|---|---|---|
| B1 | Remark 6.2, [BL, Thm 3.1] (j=1) and [AKP, Thm 8.2/Cor 8.3] | That they apply to arbitrary flats, and that the equal-weight case gives exactly beta_{d,j}. The existing TODO covers only AKP for j=2. |
| B2 | Lemma 3.2 | "p_2(12)=56 is shown [Haanpaa, Table 1]": check whether Haanpaa's notion allows a=b, and the table number. The lower bound is proved in the paper. |
| B3 | Prop. 4.8, GKP Definition 1.14 | The width convention. |

## C. Cosmetic

C1. Source comments with internal history and repository paths:
- after Lemma 2.1;
- after Prop. 5.1;
- after Thm 5.7 ("% Source: ...");
- after cor:bang-large-n;
- the Verreault comment.

They do not reach the PDF, but they would ship with an arXiv source upload. Suggest stripping comments at submission. (R1, R3, R5)

C2. Notation reuse (none of it ambiguous in context; optional renames):
- sigma(u) vs sigma_d;
- simplex Delta vs Delta(t);
- tau, s, t_k, q in Sec. 5;
- q=(1,0) in Remark 5.2 vs q=t_1 (R4, R8);
- delta_H vs Barrier delta;
- theta vs theta_k;
- y_i vs y in S^{m-1};
- lambda in Lambda vs lambda_d(n);
- x_k vs x;
- Delta = diag in App. A vs Janson's Delta-bar;
- Q orthogonal map vs Q point set;
- c dependency vs centre.

C3. Small statement and proof points:
- Lemma 2.1(iii): phi_* as a max is justified only in the proof.
- Lemma 2.2: "listed in any order" should be "indexed 0..d-1"; the paragraph between statement and proof says "the hyperplane ... tends to".
- Lemma 3.3: "d >= 3" is never used.
- Prop. 3.4: "(<= 1/4 for d >= 55)" could add "the other hypotheses only for larger d".
- Lemma 4.1: k >= 1.
- Lemma 4.2: the orientation when <u,v> = 0.
- Lemma 4.4 holds for every unit v.
- Lemma 5.4: "increasing on the open interval".
- Remark 5.2: "correspond to the extremal configurations" should be "to extremal configurations".
- WIN: add "s = sin(pi/8); the labelling is fixed for the whole box".
- Normalisation in App. C: state the targets with each step.
- Thm 6.1(c): "n > d" could be "n >= d".
- "Since dist(tx,H) = t dist(x,H)": add "for t >= 0".
- "a factor pi/2 worse" should be "asymptotically a factor pi/2 worse".
- Chord identity dist(X,PQ) = 1/2 |XP||XQ|: add "for X, P, Q on the unit circle".

C4. Pointers and labels:
- Sec. 1.3 cites Prop. B-random where Lemma B-random is meant (twice), and "(Propositions B-random and B-blowup(c))" should be "(Lemma 3.3, Prop. 3.1(b))".
- Table 1 caption, "Row 1 is the case d=2 of row 2": add "with sigma_2 >= 7/18 (Lemma 3.2)".
- Remark 3.5 should say which factor 2.
- label prop:flats-lower is on a remark.
- eq:window-W is never referenced.
- Remark 6.3 (Ellipsoids) is never referenced.
- The COMPUTATIONS.md link shows the full URL.
- Sec. 7.1, simplex search: add "(for d=3 now Thm 5.7)".
- Sec. 5.3, "The latter makes the search finite": add "(not used in the proof)".

C5. Redundancy:
- the grid construction is explained in both Sec. 6 and the App. D intro;
- the "s cannot be increased" argument after Prop. 5.6 re-proves Lemma 2.1(iii);
- the termination remark appears twice in App. C;
- the second-moment strategy is outlined three times;
- the Sec. 3 intro repeats Sec. 1.1–1.2.

C6. English:
- abstract, "the infimum of their half-width";
- Sec. 1, "Spanned hyperplanes are all parallel only if ..." lacks its point;
- Sec. 4.1, "In the same range, v is as in Lemma 4.2, the height ...";
- Sec. 7.1, "which nothing else uses";
- Sec. 1.3, "not known to be linear";
- "it cites [FM]";
- "extremal pencil (extremal for d=2,3)" should be "(extremal, as a limit, ...)";
- "The three levels are as follows".

## D. Optional improvements found

- D1. Simplex rows of Table 1: Lemma 4.5 with the exact theta and K gives (d+1) lambda_d(d+1) >= 1.035 (d=4) up to about 1.041. This is already on the open list (floating point, R7).
- D2. Remark 4.10: the exact K=6 and theta=1/2 give lambda_2(4) > 0.172, against 23/135 (R3).
- D3. App. C: the chordal identity |St(w) - St(w0)| = 2|w - w0| / sqrt((1+|w|^2)(1+|w0|^2)) gives r_i directly (R5).
