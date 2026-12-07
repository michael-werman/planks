# Second full referee review of Paper I (commit 6b8cf72), 2026-12-07: merged findings

Eight referees: R1 Sec. 2; R2 Sec. 3 + App. A, B; R3 Sec. 4; R4 Sec. 5.1-5.2; R5 Sec. 5.3 + App. C; R6 Sec. 6 + App. D;
R7 abstract/intro/open problems; R8 whole paper. Every labelled result was found correct; no FATAL issues.
Individual reports: R1_report.md ... R8_report.md; check scripts in the numbered folders.

Dismissed after checking the source: "theorem environment undefined" (R5, R6; defined in the preamble); "labelling must
be combinatorial" (R5; it is defined as a fixed pair (iota, zeta) before lem:opposite-caps); Janson unordered pairs (R2;
the paper says "unordered pairs, as in [Janson]", checked in Janson's preprint).

## A. Fixable (content)

| # | Where | Problem | Fix | By |
|---|---|---|---|---|
| A1 | Abstract; Sec. 1.1 after the Barrier Theorem | "a configuration beating either bound must use hyperplanes far from it": Barrier (a) is a liminf statement, so it only forces this for configurations beating a bound by a fixed margin. | "...hold in the limit when the spanned hyperplanes approach the centre, so configurations beating either bound by a fixed margin need spanned hyperplanes bounded away from it." Similarly in Sec. 1.1. | R7 |
| A2 | Sec. 1.1 | "We know that it is attained only for (2,3)" is ambiguous, and lambda_d(d)=1 is attained. | "For n>d, the only case in which we know that lambda_d(n) is attained is (d,n)=(2,3)". | R7, R8 |
| A3 | Abstract | "for all n>d>=2, so Bang's bound is never sharp": for n=d it is sharp. | "...so for n>d Bang's bound is never sharp." | R7 |
| A4 | lem:B-random | Vacuous for d=2 (n_0^2<=N gives mu<1/2<log 2). This came from last round's C3 edit (d>=3 -> d>=2). | Back to "Let d>=3". | R2 |
| A5 | App. D, proof of Prop D.2 | One cyclic shift still printed as plain S ("sS^ib/c_l"): last round's rename missed it. | \mathcal S. | R6, R8 |
| A6 | Sec. 5.3 | "(this is not used in the proof)" (last round's edit) reads as if Lemma caps were unused. | "Near the pencil the search terminates only because of the latter test (termination itself is not needed for the proof)." | R8 |
| A7 | Sec. 7.1, first bullet | No main verb (last round's reorder). | "...which nothing else uses, is checked in exact rational arithmetic with an independent second check; Theorem 5.7 (...) is an exact branch and bound..." | R8 |
| A8 | Open problem 2 (Sec. 7) | Chord identity dist(X,PQ)=1/2|XP||XQ| stated without "on the unit circle" (planned last round, not applied); P is also the point set. | "for X,Y,Z on the unit circle, dist(X,YZ)=1/2|XY||XZ|". | R7 |
| A9 | Sec. 1.1 Status | "for j=d-1 the Construction Theorem transfers to Omega": only the p_d form, with factor R_{d-1}(Omega); "the covering radius in Omega has optimal order": it is the least covering radius. | Reword both. | R8 |
| A10 | Table caption | Row 3's lower bound is the Barrier Theorem (b), not cor:bang-large-n. | "...in rows 1-2 are Corollary..., and that in row 3 is the Barrier Theorem (b)". | R7 |
| A11 | rem:boundary | "In all three cases ... exactly 1/2": no argument for the three lines through the centre. | Add: every point of the circle is within angle pi/6 of one of them, with equality at the bisectors (distance sin(pi/6)). | R4 |
| A12 | Remark after prop:window | "simplices approach it; see cor:simplex": the corollary gives the limit value, not convergence of normals. | "simplices give the same limit value (Corollary cor:simplex)". | R4 |
| A13 | thm:tetra | "Hence lambda_3(4)=sin(pi/8)": the upper bound (Main Theorem (c)) is not cited in the statement. | "Hence, with the Main Theorem (c), ...". | R5 |
| A14 | App. C | Termination "explained in Section 5.3" overstates: only shown that the pencil is not an obstruction. Depth cap 2^-50: say what happens. | "(the run terminated; Section 5.3 explains why the pencil is not an obstruction; termination is not used)"; "an uncertified box at this depth would abort the run; this did not occur." | R5 |
| A15 | lem:tilt / Sec. 4.1 | Orientation, psi_H defined only "for such a v", but two-caps is said to hold for every unit v. | "For any unit vector v, orient each H...; if v has this property, then (eq:tilt)". | R3 |
| A16 | Sec. 4.2 opening | "Lemmas two-caps and incidences bound ... the larger sum above": incidences alone does not. | "...and Lemma incidences with (eq:sm-tilt) bounds ... above". | R3 |

## B. References (TODO verify ref)

| # | Reference | What to check |
|---|---|---|
| B1 | Hunter, Jia (Sec. 1.3) | Known only from zbMATH (bib comments), but stated as facts. Write "According to its zbMATH review, ..." or check the papers. (R8) |
| B2 | [Green, Problem 40] (Sec. 1.3) | "random covering codes ..., which are not known to be linear" is odd: say what Problem 40 asks (probably whether linear codes reach the KSV bound). (R7) |
| B3 | [JP, Theorem 1] (Open problem 3(ii)) | Does JP state an equality case? (R7) |

## C. Cosmetic

C1. Small statement/proof points: two-caps proof "(N_w>=1, as Q is nonempty)" (R3); restate the hypotheses at the start of
the proof of Barrier (b) (R3); App. A chi_J onto: take y=(w,...,w) (R2); prop:B-random Step 1 "(the other hypotheses are
verified in Step 2 for all sufficiently large d)" (R2); prop:window proof: independence of (cos a, sin a), (cos b, sin b)
(R4); six arcs: how an endpoint equal to A or A' is read (R4); WIT: x rational, |x|<=1 checked exactly (R5); slack sqrt2 s
for the labelling c_k=q_k, t_k=s (R5); App. D direction needs x_m>0 (R6); Lemma 2.1(iii) gap of the distinct directions
(R1); cor:bang-large-n could state liminf binom(n,d) lambda_d(n) >= kappa_d (R3).

C2. Pointers and wording: op. 3(i) "c in (0,1)" (R7, R8); Contributions: add the Barrier Theorem to the near-central
barrier, and "(Main Theorem (a), i.e. Proposition 4.6, and Corollary 4.7)" (R8); "Construction Theorem (Section 1.2)" at
first use (R8); "near-pencil" undefined in Sec. 1.2 (R8); op. 2 "probably out of reach" (R8); Sec. 6 opening "For j<d-1
our constants are cruder" (R6); Sec. 3 opening "bounds p_d(n) and sigma_d (mainly from below)" (R2); Sec. 5.3 "orthogonal
maps remove three of the twelve; the four offsets and stereographic coordinates of three facet normals" (R5); "We do not
know whether other angles do better" -> say which (R8).

C3. Notation: sigma(u) in Prop 5.1 vs sigma_d; sets G_k vs gap G; Delta simplex vs Delta(t); window (three arcs) vs window
(K caps) (R4, R8); "Two caps" lemma is about balls (R8); Q orthogonal map vs Q point set (R6); (x,y,z)->(x,-y,z),
h_a vs h_{a_i}, e_3 undefined in App. C (R5); E vs E_0 in the lead-in to Lemma 2.1 (R1); base points eta(x_k,...) (R1);
seed elements b_k vs l_k, unused A_0 (R8); barrier delta vs delta_H, c vs c_H (R3).

C4. Redundancy (R8): grid construction three times (Sec. 6 opening, its paragraph, App. D opening); limiting direction
pi/2 - sum theta three times; Sec. 3 opening repeats Sec. 1.2; prop:flats-constr "infimum over o and E" twice (R6); drop
"whose proof is elementary" (R1).

C5. English (R8): "three quite different kinds of triangle"; "that we found in the literature" (Bajnok, Jia); "the other
d-subsets are dependent"; App. C "It took about 40 minutes"; "(d) is Proposition 5.1 and Theorem 5.7, in Section 5".

## D. Not recommended / for the author

- D1. R8 suggests reverting last round's A7 (self-contained theta_k in Thm 6.1(c)) and shortening last round's A6
  (second proof of Barrier (a)). Both were added on purpose; I suggest keeping them.
- D2. macros.tex: unused thmA/thmB and an outdated header comment (R8). macros.tex is not to be edited without the author.
- D3. rem:square: the exact-theta version gives lambda_2(4) >= 0.172 vs 23/135 (R3; was D2 last time).
- D4. prop:B-random: the o(1) converges slowly (R2, float); only matters if the bound is quoted for specific d.
- D5. TODO comments in the source (R7, R8): the author's.
