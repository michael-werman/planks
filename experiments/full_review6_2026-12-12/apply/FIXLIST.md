# Final fix pass on paper1/main_short.tex (current working tree, 36 pp)

## Sources and rules

**Report sources:**
- Referee reports: `rd/referee/P1_report.md` … `P6_report.md`.
- Re-review reports: `/home/user/planks/experiments/full_review6_2026-12-12/recheck/V1_report.md` (first-time reader), `V2_report.md` (notation and English) and `V3_report.md` (item checklist).

Read each cited item in full before fixing it. Line numbers in the V reports refer to `recheck/V_source.tex`, which is identical to the current `paper1/main_short.tex`.

**Rules:**
- `rd/GLOBAL.md` G1–G5 still apply, except that **"in particular," takes a comma** everywhere (this reverses G5).
- Do not change mathematics beyond the one-clause additions listed below.
- Do not edit `macros.tex`.
- Do not edit anything from `\section*{A note on the use of AI}` to the end. That covers the AI note, its TODO, the declarations and the bibliography.
- Keep all `\label`s and all citations with their locators.
- Keep author TODO comments.
- Build in `/home/user/planks/paper1`:

  ```bash
  latexmk -pdf -interaction=nonstopmode -halt-on-error main_short.tex
  ```

  The result must have 0 Overfull boxes and no undefined references. The page count must not grow beyond 36.

## A. Errors and wrong pointers (must fix)

1. **Organisation paragraph (about l. 301):** the computations are Section 8 (`sec:comp`). Open problems are Section 7.
2. **About l. 1592–1593:** "sine-product bounds in the proof of Lemma sixarc" is wrong. The sine products are in Lemma `c4:lem:sine` (the vertex enumeration of the hexagon). Point there, and say exactly what the check verifies; see V2 item 2 and the certificate description nearby.
3. **About l. 184–185:** reword to "$(d,n)=(2,3)$ is the only case with $n>d$ in which we know that $\lambda_d(n)$ is attained" (P2 F2, V1, V2, V3 N1).
4. **About l. 69–70:** "We state all bounds … for $K\lambda$" is garbled and false for the simplex values. Say that bounds for large $n$ are stated for $K\lambda_d(n)$, and that simplex bounds are unnormalised. Fix l. 85, which mixes normalised and unnormalised values in one sentence (V2 item 4, V3 N6).
5. **Corollary `cor:bang-large-n` as cited in §1:** say it improves the bound to $\liminf_n K\lambda_d(n)\ge\kappa_d$. Also note $\kappa_d\ge\kappa_2>46/45$; $\kappa_d$ is increasing in $d$, since $(d-1)/(6(2d-1))$ is. Use this wherever "$\kappa_d>1$" appears (P2 F1, V1).
6. **Theorem `thm:flats`(b) for $j=d-1$** is in the $n^d$ normalisation of §6. The sentence near l. 1513 that equates it with Table 1 must be corrected: state the relation honestly, $n^d\sim d!K$ (V2 item 4).
7. **About l. 665:** "All rest on the following lemma" should name which inequalities use Localisation (P2, V2 item 5).
8. **N4:** Proposition `prop:alld` still says `check_one_case.py` "confirms the arithmetic". Say what it confirms: it checks the old exact fraction chain, which implies the decimal bounds. Alternatively, phrase it as "the inequalities are also checked in exact arithmetic (Section 8)". Read §8 and the proof first.
9. **Proposition `prop:B-random`, Step 1:** "Let $d\ge55$" reads as the range of validity, but (H2) only holds for larger $d$. Say "$d$ is large enough", and note that $d\ge55$ gives $\delta\le\frac14$ and $1+2\delta\le\frac32$ (P1).
10. **Proposition `prop:three`:** add the clause that no point lies on all three side lines (the vertices are not collinear, and side lines of a triangle are not concurrent). This is needed for $E\ne D'$ and $E'\ne D$, near the "open arc from D to D′" claim (P4 l. 173–174 of its packet). Also apply P4's bullet IV wording: "$2q\le p+r$ and $y\ge0$".
11. **Proposition `prop:window`'s admissibility chain:** add the unstated step $41\le24\sqrt3$, since $1681<1728$ (P5).
12. **Barrier Theorem proof, Step 4:** say that $\eps_i>0$, which Lemma `c3:width`(ii) needs (P3 M1). In Remark `rem:barrier-contra`'s proof, avoid reusing the letter $n$ (P3 M2). Fix the last sentence's range of $\eps_0$, so that it is not vacuous (P3 M3).
13. **Theorem `thm:flats`(c) proof:** use $\limsup$ where a limit's existence is not shown (P1).
14. **P1:** add one clause that $\sigma_d$ is not $\sup_n p_d(n)/\binom nd$, which equals 1 at $n=d+1$.
15. **Remark "Origin of the factor 2":** say the loss is in this random-seed construction, not in seeds in general (P1).
16. **Proposition `prop:window`'s sharpness sentence ("$s_K$ cannot be increased, even for simplices"):** check that the simplices of Corollary `cor:simplex` satisfy its hypotheses, and say so briefly (P5 item 5).
17. **§5.2 "The idea":** write $C(u,s_K+m)$ "(when defined)". Extend $\zeta$ to $\Z_{2K}$ explicitly. In Lemma `lem:caps`, $j$ has two meanings; rename one (P5).
18. **Defined after use (V2 item 6):** "$d$-sums" (about l. 141) is never defined; define it as the sums $\sum_{k\in F}\theta_k$ over $d$-subsets $F$. $\beta_k$ and $\Phi_j$ (about l. 1207) appear before Lemma `opposite-caps` defines them.
19. **A7:** about l. 49, "a hyperplane through $d$ of the points" should read "spanned by $d$ of the points".

## B. Items only partly addressed (V3 report): finish them

- **B9:** make Contributions a real list (`itemize` or `enumerate`), one item per contribution. Fix the "for $d\ge3$" ambiguity in item (iv): it applies only to the moment-curve construction and Main Theorem (b),(c) for $d\ge3$. Check against the pre-revision text in `recheck/V_old_source_d298d2a.tex`.
- **B16:** the §3 opening should recall in one sentence what $p_d$, $\sigma_d$ and a seed are, and give the role of Lemma 3.3 (random seeds) and Proposition 3.4.
- **B2:**
  - Shorten §5.3 to at most about 5 sentences: what is checked, how (boxes, exact arithmetic) and where (Appendix C).
  - Make the §8 bullet one line pointing to Appendix C.
- **B29:** trim the context of Problems 1, 2, 6 and 7 to at most one sentence each.
- **C5:** move the Figure 1 caption's drawing parameters ($\theta_k$, $\eta$, $s=0.3$, $\rho(P_{0.3})\approx0.49$ floating point) into one sentence in the proof of Corollary `cor:simplex`, or into §2. Keep the caption about what is seen.
- **C10:** before Lemma `lem:two-caps`, give one sentence of intuition and say what $L_H$ and $U_H$ are: the lower and upper groups of heights, or whatever the proof actually uses.
- **C14:**
  - "in particular," with a comma, everywhere.
  - "kth", "$d$-subsets" and "nonnegative" consistently.
- **C15:**
  - Write "Main Theorem (a)" and "Barrier Theorem (b)" without "the", consistently.
  - Use one term for Bang's result: "Bang's bound" for $K\lambda\ge1$, "Bang's plank theorem" for the theorem.
- **V2 item 8:** $K=\binom nd$ is restated five times; keep the definition and at most a reminder at the start of §4. Resolve the "as above" at about l. 322, 856, 1473 and 1679 by naming what is meant.
- **V2 item 9:** split the three sentences over 45 words (about l. 276–281 and 293–297; the Contributions sentence becomes the list). Remove nested parentheses where easy.
- **V2 item 7, symbol clashes.** Fix only those that can be fixed safely and locally:
  - $\kappa$ (a constant in Lemma 2.1's proof) against $\kappa_d$;
  - $a_k$ (lifts) against moduli $a_k$, if both are in the paper;
  - $P_i$ against $P_j$ in §4.3;
  - $\eps$ in $T_\eps$ (Remark 5.3) against the plank half-width $\eps$: rename to $T_t$ or similar.

  For each rename, apply it throughout its scope and list it.
- **V1 top-10 items that are pure wording:** apply them if they are cheap, such as motivating the $d/2$ exponent and $\theta_{n,d}$ with one sentence each.
- **V1, the cluster definition for $d=2$:** a $(d-2)$-flat for $d=2$ is a point, the centre. Make the definition read correctly for $d=2$.
- **V1, Table 1 mixes $\liminf$ and $\limsup$ in one row:** label the columns as "lower bound ($\liminf$)" and "upper bound ($\limsup$)".

## Not to do (author decisions)

- Do not move the Main Theorem earlier.
- Do not move Lemma 2.1's general-$j$ version.
- Do not remove $d\ge3$ from Lemma 3.3.
- Do not change the AI note.
- Do not add a DOI.
- Do not mark references TODO from these referee notes. The reference check is a separate, completed task: GKP, JP, Tarski and Bang were verified earlier.

## Deliver

Write `rd/FIX_CHANGES.md` with:
- one line per item: done or skipped, with the reason;
- every statement or proof whose text changed beyond wording, with what changed;
- the build result: pages, Overfull, undefined.

Return at most 12 lines.
