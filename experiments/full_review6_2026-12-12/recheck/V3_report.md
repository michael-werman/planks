# V3: check of the revision against MERGED.md (A1–A15, B1–B30, C1–C15)

The old source is `V_old_source_d298d2a.tex` and the new one is `V_source.tex`. Line numbers ("l.") refer to the new source unless marked "old". I read only the files named in the task. Items that depend on a figure file (A2, C1 P_k→Q_k) cannot be verified from the `.tex`. They are marked PARTLY and the note says why.

I did not count the agreed deviations against the revision: the Construction Theorem is kept, Lemma 2.1 stays general-j, the Lemma 3.2 table, the proof of Proposition 3.4, the six-arc cases and the T_ε check stay in the text, no figures were added, and the Pilatte sentence is moved rather than deleted.

## Summary count (item level; 60 items)

| Status | A (15) | B (30) | C (15) | Total |
|---|---|---|---|---|
| ADDRESSED | 13 | 25 | 8 | **46** |
| PARTLY | 2 | 5 | 7 | **14** |
| NOT ADDRESSED | 0 | 0 | 0 | **0** |
| MADE WORSE | 0 | 0 | 0 | **0** |

These items are not fully ADDRESSED:
- A: A2, A7
- B: B2, B4, B9, B16, B29
- C: C1 (P_k→Q_k figure), C3, C5, C7, C10, C14, C15

I also found **8 new problems** that the revision introduced or left behind (N1–N8, at the end). Three of them are real errors in the text: N1, N2 and N3.

## A. Errors, wrong pointers, missing definitions

| Item | Status | New l. | Evidence |
|---|---|---|---|
| A1 | ADDRESSED | 299–302 | The "three questions" paragraph is gone. A roadmap ("Organisation") now closes §1. (Its last sentence has a new error; see N2.) |
| A2 | PARTLY | 132–134 | The caption now says "the chord through the points labelled $b$ and $b'$". Whether the labels in `fig3_sums.pdf` now read "b=…" cannot be checked from the source. |
| A3 | ADDRESSED | 132–133 | The caption adds "in Lemma~\ref{lem:B-moment} the circle passes through the centre". |
| A4 | ADDRESSED | 106–114, 409–411, 431 | §1.2 now speaks only of the trace direction $-\sum\theta_k$. Lemma 2.2(b) states that the normal direction is $\frac\pi2-\sum\theta_k$ and that it is the trace rotated by $\frac\pi2$. |
| A5 | ADDRESSED | 653–666 | $s_H,\tau_H,\Delta_H$ and the $F$-versions are defined first. The chain (c3:chain) is then given once, with the role of each lemma. |
| A6 | ADDRESSED | 1418–1420 | Theorem 6.1 now begins "Let $\Omega\subset\R^d$ be compact with nonempty interior and $1\le j\le d-1$ …". |
| A7 | PARTLY | 47, 49, 54 | "Spanned hyperplanes" is defined (l. 54), and l. 47 now says "spanned by $d$ of them". However, l. 49 still says "centred on a hyperplane through $d$ of the points". |
| A8 | ADDRESSED | 108–109 | "Largest gap" is defined before the Construction Theorem. |
| A9 | ADDRESSED | 205–206 | "…cannot beat the bound of Conjecture 2, by (a), nor that of Conjecture 1, by … $\delta=0$". The "respectively" is gone. |
| A10 | ADDRESSED | 1168, 1725 | $s_K$ is declared for an integer $K\ge3$, and Appendix C uses $s_4$. |
| A11 | ADDRESSED | 1029, 355, 699 | $u$ is defined ("the sum of its other two entries"). $R$ is now $r$ ("Let $r>0$"). $q$ is motivated ("makes the terms $A_F$ cancel"). |
| A12 | ADDRESSED | 1577–1583, 1838–1839 | One commit, `2518222`, is used everywhere. "Each log records the SHA-256 hashes…". (See N5.) |
| A13 | ADDRESSED | 420–431 | Partial fractions come first, then "Hence Lemma 2.1 applies". (2.1) is derived once (l. 388–394, proof l. 427–428). |
| A14 | ADDRESSED | 1529–1532 | The cross-reference is gone: Open problem 1 was rewritten without it. |
| A15 | ADDRESSED | 189–190 | "A sequence $(P_i)$ … is \emph{near-central} if all spanned hyperplanes of $P_i$ pass within $\delta_i$ … $\delta_i\to0$." |

## B. Structure and clarity

| Item | Status | New l. | Evidence |
|---|---|---|---|
| B1 | ADDRESSED | 25, 69–70, 88, 171–181, 199, 225–230, 785, 1431, 1529, 1558 | Every asymptotic bound is now on $\binom nd\lambda_d(n)$. Instead of a new $\tau_d$, $\sigma_d$ is redefined as $\lim p_d(n)/\binom nd$ (l. 158). It is used consistently: $\sigma_2\ge7/9$, $9\pi/14$, $(\pi+o(1))d\log d$ and Problem 6 all check out. (l. 69–70 has a wording slip; see N6.) |
| B2 | PARTLY | 154–156, 1383–1393, 1585–1588 | λ₂(5), the grid, the square, the barrier and the cluster picture are now each told once, as asked. The computer proof is still told in §5.3 (about 9 sentences, not 4) and again in the §8 "Computer-dependent results" bullet, which was not merged into Appendix C "The run". |
| B3 | ADDRESSED | e.g. 64–68, 418, 791–800, 1090–1100, 1154–1155, 1821–1829 | R7.29's list is split: 13 of its 15 sentences are done, and the Contributions sentences (#2, #12) are covered under B9. All five R7.30 "As…" chains are fixed. The Lemma 4.1 proof is no longer in parentheses. |
| B4 | PARTLY | 44–302 | The new order is as asked: problem → Bang/pencils → conjectures → clusters, $p_d$, $\sigma_d$ → Main Theorem → Barrier → related work → roadmap. The duplicate preview and the "three questions" are gone. Length went down only from 2816 to 2466 words (about 12%), far from "about 4 pages". "Status" is 3 sentences plus a pointer to the table, not 2. |
| B5 | ADDRESSED | 172, 179–187 | (b) is a single line. The $\sigma_d$ bounds are in a separate paragraph, and the pointer paragraph is short. |
| B6 | ADDRESSED | 197–199, 203–205 | There is now one hypothesis ($o(n_i^{d/2})$ hyperplanes). The $o(\sqrt{n_i})$ case and the $\delta_i$ case follow as sentences after the theorem. |
| B7 | ADDRESSED | 208–209, 937–966 | The introduction keeps one sentence. Remark `rem:barrier-contra`, with its proof, now comes after Corollary 4.9. |
| B8 | ADDRESSED | 218–240 | Bang and Source columns are added. There is one normalisation. The dangling bound is fixed. The near-central row has moved to the text (l. 207–208). The caption is two lines. $\kappa_d$ points to its source through the Source column ("Cor."). |
| B9 | PARTLY | 283–297 | The list is numbered (i)–(vi), but inline: (i)–(v) are still one sentence of about 120 words with nested parentheses. The "for $d\ge3$" ambiguity in (iv) (R1.11) remains. |
| B10 | ADDRESSED | 244 | One sentence names FM, Hunter and Jia. No "According to its zbMATH review" remains. The AI-note side was not coordinated (protected text; see N8). |
| B11 | ADDRESSED | 246–254 | There is a heading, the display is gone and the wording is plain. The phrase "cluster value" is still undefined (minor). |
| B12 | ADDRESSED | 154–156, 1599–1608 | §1.2 keeps one sentence. Coordinates and path are in §8. |
| B13 | ADDRESSED | 382–396 | The mechanism (arguments add, partial fractions) comes before $x_k=-\cot\theta_k$. |
| B14 | ADDRESSED | 312–333, 336–337 | Base points, lifts and affine dependency are defined in the lemma. $\phi_*$ and $R_{E_0}$ are displayed. (iii) is split into (iii)/(iv). The scaling remark is in the proof. (The general-j form is kept, as agreed.) |
| B15 | ADDRESSED | 398–415 | The lemma is itemised (a)–(c) and there is no set-up paragraph inside it. |
| B16 | PARTLY | 474–476, 529–543 | (H1)–(H3) are labelled, and (H3)'s role is stated (l. 543). The opening only points back to §1.2 ("as in Section~\ref{sec:intro-upper}") instead of recalling $p_d$, $\sigma_d$ and seeds, and it does not give the role of Lemma 3.3 or Proposition 3.4. |
| B17 | ADDRESSED | 581–598 | The remark now comes after the proof and is 2 sentences. The proof is itemised. |
| B18 | ADDRESSED | 601–608, 659–666 | A three-step roadmap is given in prose. The master chain is displayed at the start of §4.2. |
| B19 | ADDRESSED | 627–649, 690, 710, 746–751 | The definitions precede the lemmas. γ is dropped and replaced by $\sum_F\cos\psi_F\ge1/\eps$. There is one standing-assumption paragraph, $\theta_{n,d}$ is defined once, and the lemmas say "for every unit vector $v$". |
| B20 | ADDRESSED | 668–687 | `lem:localisation` is now a numbered lemma, and it is cited by number. |
| B21 | ADDRESSED | 810–837 | Width is defined and the intuition is given. Only $w_\eps$ is used ($f_\eps$ is gone). The properties are in Lemma `c3:width`. |
| B22 | ADDRESSED | 864–935 | The compactness alternative is gone. (b) is split into Steps 1–4. Corollary 4.9 has its own proof, with the classes labelled (1)–(3), and a one-line motivation (l. 912–913). |
| B23 | ADDRESSED | 985–1017, 1050–1051 | The reduction comes first. The sine-product lemma precedes Lemma 5.1. "(5.1) is (5.2) at $c=\alpha/2$" is stated (l. 1015–1017). The rule for choosing $k$ is stated. |
| B24 | ADDRESSED | 1090–1100 | Interleaving is stated first, and the degenerate endpoints take two sentences. |
| B25 | ADDRESSED | 1168–1208, 1281–1311 | Caps and $C(c,\tau)$ come first, and then Δ, χ and admissibility, with their meaning. The labelling is given a geometric meaning. Lemma W is placed after the caps, and (b) is motivated. Step 1 is motivated ("just touch"). |
| B26 | ADDRESSED | 1383–1393 | This follows R6.4's replacement, with no test acronyms. It mentions degenerate sets and explains why D is a box. It uses $(0,0,1)$ in place of $e_3$. (It runs to about 9 sentences; see B2.) |
| B27 | ADDRESSED | 1142–1159 | Retitled "Three examples of equality". Three short sentences give the configurations. The T_ε check stays, as agreed. |
| B28 | ADDRESSED | 1396–1416, 1450–1460 | The section opens with "no other section depends on it … but not the constants". The set-up is clean, the hypotheses are in the theorem, and the grid paragraph has moved to Appendix D. |
| B29 | PARTLY | 1527–1572, 1574 | Problem 4 is trimmed, Problem 5 has moved to "The conjectures", and the computations have their own §8. Problems 1, 2, 6 and 7 still carry 2–4 sentences of context, against "at most one". |
| B30 | ADDRESSED | 1728–1742, 1754–1774, 1821–1829 | There is a test table, one (F)/(N)/(O1)–(O3) list and numbered normalisation steps. The rounding rule is stated exactly. |

## C. Local clarity, notation, English (per sub-point)

| Item / sub-point | Status | New l. | Evidence |
|---|---|---|---|
| **C1** (overall) | PARTLY | | Every rename is made. Only the Figure 3 file cannot be verified. |
| m₀ → t̄ | ADDRESSED | 653 | `\bar t` is used throughout §4.2. |
| δ_H → Δ_H | ADDRESSED | 655–658 | Uses `\Delta_H`, `\Delta_F`. |
| η₀ → δ₀ | ADDRESSED | 938 | |
| n₀(d,ε₀) → n₁ | ADDRESSED | 939 | |
| τ := t_k → α | ADDRESSED | 1015–1056 | |
| w → a (Lemma 4.3) | ADDRESSED | 719–726 | |
| sin(π/(2K)) → s_K | ADDRESSED | 1168 ff., 1725 ff. | |
| P_k → Q_k | PARTLY | 1099, 1105–1115 | The text and caption use $Q_k$. `fig8_sixarc.pdf` must be regenerated, which cannot be checked here. |
| G → Γ_M | ADDRESSED | 1861 | |
| μ → κ′ | ADDRESSED | 344 | "With $\kappa'=s\kappa$". |
| c: three names, index clash (R2.25) | ADDRESSED | 315, 387, 408, 430 | "Affine dependency" is used throughout, and the proof writes "$c_i=c^F_{k_i}$". |
| App. C letter clashes (R5.39) | ADDRESSED | 1450, 1768 | The orthogonal map is now V and the triple is L. |
| **C2** | ADDRESSED | 1207–1215, 1263–1269, 657, 1261 | β_k is defined once, together with its definedness check. The Lemma 5.6 proof refers back to it. "Level" is defined once and "level hyperplanes" is gone. "Window" is used in the proof. |
| **C3** abstract (R1.12) | PARTLY | 23–36 | (a)–(d) are all done. R1.12's extra "limiting **normal** directions" (l. 32) is not. |
| **C4** | ADDRESSED | 46–49, 64–67 | The plank sentence and the Tarski/Bang sentence are split. "Width" is defined. |
| **C5** Fig. 1 caption | PARTLY | 122–126 | The caption now says what is seen. The parameters ($\theta_k$, $\eta$, $s=0.3$) are still in the caption, not moved to Corollary 2.3. |
| **C6** | ADDRESSED | 776–781 | A decimal version is given, the URL is out of the proof, and the "fails for 1/44" sentence is removed. (See N4.) |
| **C7** | PARTLY | 619 | The proof is out of parentheses. The version numbering is still in the text: `\cite[Lemma~2.5 of arXiv:2203.05540v2]{Verreault}`. |
| **C8** | ADDRESSED | 1494–1523 | The Gamma aside is gone. "The ball" is merged into Remark 6.2. The ellipsoid remark is 2 sentences (old: 9 lines). |
| **C9** (overall) | ADDRESSED | | |
| Prop 3.1 title, unused $l_j$ (R2.15) | ADDRESSED | 478, 482, 1644 | |
| Lemma 3.2 attribution, first sentence (R2.17/18) | ADDRESSED | 506–507, 515–517 | |
| Cor. 2.3 statement and proof order (R2.13/14) | ADDRESSED | 449–455, 466–469 | |
| "closer to 1" (R2.21) | ADDRESSED | 567–568, 578 | |
| Step 3 chain of Prop 3.4 (R2.20/22) | ADDRESSED | 551–578 | |
| "(repetitions do not affect ρ)" (R2.31) | ADDRESSED | 434 | "possibly with repeats". |
| "the j-flat of the y_i" (R2.28) | ADDRESSED | 317, 323 | |
| **C10** (overall) | PARTLY | | |
| Claim in Lemma 4.3 proof; $L_H$, $U_H$ (R3.9/R3.30) | PARTLY | 714–716 | The claim is labelled. The names $L_H$/$U_H$ are still unexplained, and there is no intuition sentence before the lemma. |
| Order of Lemmas 4.3/4.4 (R3.10) | ADDRESSED | 689–744 | Incidences now precedes Two balls. |
| Cor. 4.7 proof and κ_d phrase (R3.16/25) | ADDRESSED | 785–803 | |
| Prop 4.8 parentheses (R3.22) | ADDRESSED | 854–861 | |
| "at most X ≥ 0" (R3.23) | ADDRESSED | 874–877 | |
| Remark 4.10, first and last sentences (R3.31/32) | ADDRESSED | 969–976 | |
| §4.2 title (R3.33) | ADDRESSED | 651, 770 | |
| **C11** (overall) | ADDRESSED | | All sub-points below are done. |
| Lemma 5.5 "caps" (R4.12) | ADDRESSED | 1207–1208 | |
| Meaning of (5.3) (R4.8) | ADDRESSED | 1244–1246 | |
| Off-by-one in indices (R4.15) | ADDRESSED | 1182–1184, 1332 | |
| Prop 5.2 wording (R4.16) | ADDRESSED | 1077–1078 | |
| a, b, c in proof (R4.19) | ADDRESSED | 1343–1349 | |
| "exactly in an explicit neighbourhood" (R4.20) | ADDRESSED | 1164–1165 | |
| dist(X,YZ) (R4.34) | ADDRESSED | 1085–1086 | |
| W vs W₄ (R4.32) | ADDRESSED | 1301 | |
| μ (R4.33) | ADDRESSED | 1211, 1250 | |
| K = d+1 (R4.30) | ADDRESSED | 1169 | |
| "Three points of 𝒯" (R7.39) | ADDRESSED | 1143–1146 | |
| Parentheticals (R4.26/27/35) | ADDRESSED | 1020–1021, 1048–1049, 1266–1267 | |
| **C12** (overall) | ADDRESSED | | |
| R5.11 | ADDRESSED | 1776–1778 | |
| R5.12 | ADDRESSED | 1812–1818 | |
| R5.13 | ADDRESSED | 1822–1823 | |
| R5.14 | ADDRESSED | 1833–1837 | |
| R5.15 | ADDRESSED | 1620–1626 | |
| R5.16 | ADDRESSED | 1675–1684 | |
| R5.18 | ADDRESSED | 1428–1434 | |
| R5.19 | ADDRESSED | 1397–1399 | The sentence is replaced by "but not the constants" in the opening. |
| R5.20 | ADDRESSED | 1476, 1480–1483 | |
| R5.22 | ADDRESSED | 1589–1594 | (It introduced a wrong reference; see N3.) |
| R5.23 | ADDRESSED | 1610–1614 | |
| R5.25 | ADDRESSED | 1559 | |
| R5.26 | ADDRESSED | 1566–1571 | The bounds are quantified ($\sqrt2$, $6\sqrt2$; checked). "There" now has an antecedent. |
| R5.27 | ADDRESSED | 1534–1537 | |
| R5.28 | ADDRESSED | 1658–1660 | |
| R5.29 | ADDRESSED | 1704–1706 | |
| R5.30 | ADDRESSED | 1711–1717 | The display is done. The optional pointer "(idea sketched after Lemma 3.3)" was not added. |
| R5.31 | ADDRESSED | 1450–1456 | |
| R5.32 | ADDRESSED | 1455 | |
| R5.35 | ADDRESSED | 1855–1858 | |
| R5.36 | ADDRESSED | 1861 | |
| R5.37 | ADDRESSED | 1902–1903 | |
| R5.38 | ADDRESSED | 1788–1789 | |
| R5.40 | ADDRESSED | 1646–1647, 1652–1653, 1618, 1687, 1723 | Appendix titles are also fixed. |
| **C13** | ADDRESSED | 260 | Moved to "Planks and directions", as agreed. |
| **C14** (overall) | PARTLY | | |
| nonnegative / noncollinear | ADDRESSED | 271, 1084 | No hyphenated forms remain. |
| kth / jth | ADDRESSED | 731, 1658, 1889 | |
| d-sets → d-subsets | ADDRESSED | 542 | None left. |
| i.e. → that is | ADDRESSED | | None left. |
| Comma after "in particular" | PARTLY | 150, 413, 615, 1320 | The usage is now uniform *without* the comma (the commas at old 254 and 603 were removed), except "In particular," at l. 1320. The fix asked for the comma. |
| "half-widths" → half-sides | ADDRESSED | 1780–1781 | |
| "in Lemma" → "as the data of" | ADDRESSED | 407–408 | |
| "from above" | ADDRESSED | | Gone. |
| "which" antecedent, App. C | ADDRESSED | 1766 | "It satisfies:". |
| Dangling modifiers (R7.33) | ADDRESSED | 344, 1292–1293, 1227, 1332–1333 | |
| Stacked parentheticals (R7.32) | ADDRESSED | 336, 859–860, 1149–1151, 1782, 1839 | |
| **C15** (overall) | PARTLY | | |
| Subsection title (R1.10) | ADDRESSED | 62, 166 | |
| Covering-radius sentence (R1.14) | ADDRESSED | 55–57 | |
| Parallel spanned hyperplanes (R1.17) | ADDRESSED | 72 | |
| Pencils, central (R1.18) | ADDRESSED | 74–80 | |
| "extremal pencil" (R1.20) | ADDRESSED | 96–99, 212–213 | |
| "It is proved in Section…" (R1.27) | ADDRESSED | 145–146 | |
| Additive-bases paragraph (R1.31/32) | ADDRESSED | 267, 272–274 | |
| "the Main Theorem (a)" style (R1.36) | PARTLY | 581, 651, 955, 963, 975–976 | Mostly fixed. "the/The Main Theorem~(a)/(b)" and "the Barrier Theorem~(a)/(b)" remain at these lines. |
| K reminder in §4 (R7.16) | ADDRESSED | 628 | |
| t → ε (R7.21) | ADDRESSED | 58 | |
| m in §6 before definition (R7.22) | ADDRESSED | 1400–1401 | |

## New problems noticed in passing

- **N1 (meaning changed, l. 184–185).** The new text says "for $n>d$ we know that $\lambda_d(n)$ is attained only for $(d,n)=(2,3)$". This claims that $\lambda_d(n)$ is *not* attained in any other case, which is not proved. The old text said that (2,3) is the only case in which attainment is known (old l. 155–156). The citation of Proposition 5.2 was also dropped. Suggested fix: "the only case with $n>d$ in which we know that $\lambda_d(n)$ is attained is $(d,n)=(2,3)$ (Proposition~\ref{prop:three})".
- **N2 (wrong pointer, l. 301–302).** "Section~\ref{sec:open} gives open problems and the computations". The computations are now a separate `\section` (l. 1574, `sec:comp`, §8).
- **N3 (wrong reference, l. 1592–1593).** "an exact vertex enumeration confirms the sine-product bounds in the proof of Lemma~\ref{lem:sixarc}". After the reorganisation, Lemma 5.1's proof is purely linear; the sine products are in Lemma `c4:lem:sine` and the proof of Proposition 5.2. The old wording (enumeration of the vertices of the four pieces, with the sine products checked at them) was accurate.
- **N4 (certificate may not match the proof, l. 781 and 1589–1591).** The hand arithmetic of Proposition 4.6 is now in decimals (0.342, 0.117 + 0.081 < 0.2, 4095 < 4140). The text still says "This step is also checked in exact arithmetic" and that `check_one_case.py` "confirms the arithmetic of the hand proofs". That script was cited for the old fraction chain (1980043/44286750). Check what the script verifies, or reword. The new decimal chain itself is correct; I checked it.
- **N5 (commit unification, l. 1578–1606, 1838).** The λ₂(5) certificate (old commit 0fd60f3), `second_moment` (old d9f6e6a) and the Appendix C logs (old f9e4144, the commit cited for the SHA-256-logging statement) are now all linked at `2518222`. Confirm that these files and logs exist in that form at 2518222; this cannot be checked from the source. TODOs l. 1616 and 1949 (Zenodo/tag) remain open.
- **N6 (garbled and over-broad sentence, l. 69–70).** "We state all bounds on $\lambda_d(n)$ for $K\lambda_d(n)$." The intended meaning is presumably "as bounds on". Also, "all" is not true: Conjecture 2, Barrier (a), Theorem 5.8 and the bottom row of Table 1 are unnormalised. Suggested: "From now on we state asymptotic bounds as bounds on $K\lambda_d(n)$."
- **N7 (new factual details, l. 1610–1612).** "Differential evolution followed by Nelder–Mead (64 runs for $d=3$, 40 for $d=4$)" is new information. Check it against COMPUTATIONS.md before keeping it.
- **N8 (inconsistency, protected text, l. 244 vs l. 1931–1936).** The introduction now says that [FM], [Hunter] and [Jia] are known only from their zbMATH reviews. The AI note's list of qualifications names only [FM]. This needs the pending AI-note wording (D6).

Minor, for information only:
- Labels `op:stability`, `rem:boundary`, `sec:three`, `sec:window`, `c3:weps` and a few others are no longer referenced. This is harmless.
- Lemma `c3:width` is the only lemma without a title.
- α is now used both in Lemma 5.1 ($\alpha=t_k$) and in Proposition 5.7 (normal tolerance). They are in different subsections, so the risk is low.
- There are no undefined `\ref`/`\eqref` and no missing or uncited `\bibitem`s.
