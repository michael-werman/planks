# V2: copy-edit and notation report on `V_source.tex`

**Verdict.** The source is clean on the mechanical rules: there is no "i.e.", no sentence-initial causal "As", British spelling throughout, and "nonnegative", "$k$th" and "$d$-subset" are used consistently.
The real problems are two \ref/pointer errors (items 1–2), one sentence that reads as a false claim (item 3), and one place where a hyperplane bound is stated as $n^d\lambda$ (item 4).
The rest are symbol collisions (κ, $w_i$, ε, $E/D$, $a_k$, $c_k$, $s$, μ, δ, η, τ), repeated definitions of $K$, θ_{n,d}, ς and $E_0$, three overlong sentences in §1.4, and about 13 nested parentheses.

Scope: lines 1–1920, which covers everything except the AI note, the Declarations and the bibliography. LaTeX comments were ignored. Section numbers below are the compiled ones: 1 Intro (1.1 unlabelled, 1.2 `sec:intro-upper`, 1.3 `sec:intro-results`, 1.4 `sec:related`), 2 `sec:upper`, 3 `sec:pd`, 4 `sec:lower` (4.1 `sec:bang`, 4.2 `sec:alld`, 4.3 `sec:barrier`), 5 `sec:simplices`, 6 `sec:flats`, 7 `sec:open`, 8 `sec:comp`, App. A–D.

---

## 1. Wrong pointer: the computations are Section 8, not Section 7 (l. 301–302)
- **Text:** `Section~\ref{sec:flats} treats lower-dimensional flats and other bodies, and Section~\ref{sec:open} gives open problems and the computations.`
- **Problem:** The computations are a separate section, `\section{Computations}\label{sec:comp}` (l. 1574). `sec:open` (l. 1525) contains only the open problems.
- **Fix:** `… and other bodies. Section~\ref{sec:open} gives open problems, and Section~\ref{sec:comp} the computations.`

## 2. Wrong pointer: the sine-product bounds are attributed to Lemma `lem:sixarc` (l. 1592–1594)
- **Text:** `For Proposition~\ref{prop:three}, an exact vertex enumeration confirms the sine-product bounds in the proof of Lemma~\ref{lem:sixarc}, without the condition $t_i<\frac13$, …`
- **Problem:** Lemma `lem:sixarc` contains no sine products. l. 990 says it "does not involve the geometry". The sine-product bound is Lemma `c4:lem:sine`, and the condition $t_i<\frac13$ belongs to the case split in the proof of `lem:sixarc`. So the sentence points to the wrong lemma, or it mixes up two checks.
- **Fix:** The author should say what the enumeration actually checks. If it checks the inequalities $F^r_k\ge\frac14$ on the pieces I–IV, write: `… confirms that $F^1_k,F^2_k,F^3_k\ge\frac14$ on each piece of the proof of Lemma~\ref{lem:sixarc} (via Lemma~\ref{c4:lem:sine}), also without the condition $t_i<\frac13$, …`. If it checks only the hexagon vertices, cite `c4:lem:sine` alone.

## 3. A sentence that reads as a non-existent theorem (l. 184–185)
- **Text:** `for $n>d$ we know that $\lambda_d(n)$ is attained only for $(d,n)=(2,3)$.`
- **Problem:** As written, this says the paper knows that $\lambda_d(n)$ is *not* attained when $(d,n)\ne(2,3)$. The intended meaning is that $(2,3)$ is the only case where attainment is known.
- **Fix:** `for $n>d$ the only case in which we know that $\lambda_d(n)$ is attained is $(d,n)=(2,3)$.`

## 4. Normalisation: a hyperplane bound stated as $n^d\lambda$ (l. 1426, 1436, 1462–1469, 1513)
- **Text:** In Theorem `thm:flats`(b), with $1\le j\le d-1$: `$\limsup_{n\to\infty}n^{(j+1)/(d-j)}\lambda^{(j)}_\Omega(n)\le U_{d,j}R_j(\Omega)$`.
- **Problem:** When $j=d-1$, this is a hyperplane bound of the form $\limsup n^d\lambda^{(d-1)}_\Omega(n)\le(2d)^dR_{d-1}(\Omega)$. That is exactly the $n^d\lambda$ normalisation the paper should avoid, and part (c) right below states the sharper hyperplane bound as $\binom nd\lambda$.
  - Remark `rem:flats-lower`, l. 1513, compounds this: `the case $j=d-1$ is that of Table~\ref{tab:bounds}`. Equation `eq:flats-bounds` is in the $n^{(j+1)/(d-j)}$ normalisation, while the Table uses $\binom nd$, with different constants ($\kappa_d$ and $\pi/(2\sigma_d)$, not $d!$ and $U_{d,d-1}$).
- **Fix:**
  - State (b) for $1\le j\le d-2$ and add `(for $j=d-1$ see (c))`.
  - In the last line of the theorem and in "Proof of (b) and the order", get the order for $j=d-1$ from (a) and (c).
  - At l. 1513 write: `for $j=d-1$ the corresponding bounds, in the normalisation $\binom nd\lambda_d(n)$, are those of Table~\ref{tab:bounds}.`

## 5. Normalisation: the policy sentence is false, and some statements mix normalisations (l. 69–70, 84–85, Table l. 232–235)
- **Text (l. 69–70):** `We state all bounds on $\lambda_d(n)$ for $K\lambda_d(n)$.`
  - **Problem:** Many bounds are stated unnormalised: the Construction Theorem, Main Theorem (c) and (d), Conjecture `conj:simplex`, Barrier Theorem (a), Remark `rem:square`, Theorem `thm:flats`(c) lower bound, and the bottom row of Table 1. The sentence is also awkward ("bounds on … for …").
  - **Fix:** `We state asymptotic bounds in the normalisation $K\lambda_d(n)=\binom nd\lambda_d(n)$, never $n^d\lambda_d(n)$.` (or similar).
- **Text (l. 84–85):** `Bang's bound gives only $1$ and $1/(d+1)$, respectively.`
  - **Problem:** One sentence gives one value normalised ($K\lambda$) and the other unnormalised ($\lambda$).
  - **Fix:** `Bang's bound gives only $K\lambda_d(n)\ge1$ in both cases.`
- **Table:** The top row is $\binom nd\lambda$, the bottom row is $\lambda_d(d+1)$, and the "Bang" column mixes $1$ with $\frac1{d+1}$. The caption says so, so this is acceptable. If full uniformity is wanted, give the bottom row as $(d+1)\lambda_d(d+1)$: Bang $1$; lower $\frac{46}{45}$ for $d\ge4$; upper $(d+1)\sin\frac\pi{2(d+1)}$.
- **Minor, $p_d$ only:** l. 158, 483 and 1626 switch between $p_d(n)/\binom nd$, $d!\,p_d(n)/n^d$ and $p_d(n)/n^d$. These are correct, but Prop. `prop:B-blowup`(b) could be stated with $d!$ to match (c).

## 6. Inaccurate pointer inside §4.2: not every inequality rests on Lemma `lem:localisation` (l. 664–666)
- **Text:** `All rest on the following lemma: within $\ball^d$, a hyperplane $H$ stays within height $s_H$ of its level.`
- **Problem:** Only the first inequality (Lemma `lem:two-caps`) and the third (Lemma `lem:incidences`) use Lemma `lem:localisation`. The second is the choice of $F_H$, and the last (`eq:sm-tilt`) is Cauchy–Schwarz.
- **Fix:** `The first and third rest on the following lemma: …`

## 7. Ambiguous "there" (l. 309–310)
- **Text:** `For $j=d-1$, the case used until Section~\ref{sec:flats}, $E_0=\R^{d-2}\times\{0\}$ is the flat $E$ there.`
- **Problem:** The nearest antecedent of "there" is Section 6, but the intended one is §1.2.
- **Fix:** `… is the flat $E$ of Section~\ref{sec:intro-upper}.`

## 8. Symbols and terms used before they are defined
| Line(s) | Text | Problem | Fix |
|---|---|---|---|
| 141 (also 145, 154, 1474, 1607) | `angles whose $d$-sums are spread evenly mod $\pi$` | "$d$-sums" is never defined. | At first use: `whose $d$-sums (sums $\sum_{k\in F}\theta_k$ over $d$-subsets $F$) are …` |
| 1207–1208 | `$\frac\pi2-\beta_k$ is the radius of cap $k$, so $\Phi_j\ge0$ says …` | $\beta_k$ and $\Phi_j$ are defined only in the statement of Lemma `lem:opposite-caps` (l. 1212–1214). | Move the sentence after the lemma, or define them here: `with $\beta_k=\arcsin\tau_k$ and $\Phi_j=\ell_j-\beta_j-\beta_{j+K+1}$`. |
| 604 | `so nearly horizontal ones stay close, in mean square, to the mean height` | "horizontal" is never defined, and "height" is defined only at l. 632. | `so those with normals nearly parallel to $v$ stay close, in mean square, to the mean of the heights $\ip pv$ of the points`. |
| 183, 226 | $\kappa_d$ | Used before Corollary `cor:bang-large-n` defines it. Acceptable because of the reference. | none |
| 1389 | `normalised tetrahedron` | Defined only in App. C. Acceptable in an overview. | Optionally `(normalised as in Appendix~\ref{app:tetra})`. |

## 9. Symbols with two meanings: the ones that matter
Each is listed with its locations. Ordered by risk of confusion.

1. **κ.** A scalar in the proof of Lemma `lem:B-lemma2-flats`, l. 343–347 (`$T(u)+\kappa c$`, `$\kappa'=s\kappa$`), versus the constant $\kappa_d$ (l. 183, 226, 785–803; a headline result). **Fix:** in the proof, rename κ, κ′ (e.g. to γ, γ′, which are unused in §2).
2. **$w_i$.** Blocks $w_i=t_i+t_{i+1}+t_{i+2}$ (Lemma `lem:sixarc`, l. 1020–1024, 1128–1129) versus $w_i=w_{\eps_i}$ (proof of the Barrier Theorem and Cor. `cor:barrier`, l. 865–934). Further uses of $w$: the vector $w=\sum c_ia_i$ and $w_F$, $w_T$ (§2, App. D); the block $w$ in Lemma `c4:lem:sine`; the function $w_\eps(\mu)$. **Fix:** in §4.3, write $w_{\eps_i}$ instead of $w_i$.
3. **ε as a size parameter.** Remark `rem:boundary`, l. 1149–1153: `For $0<\eps\le2$ the triangle $T_\eps$ …` and `$\rho(T_\eps)\le\frac12+\frac\eps2$`. Everywhere else ε is a half-width or a covering radius, and here it appears next to ρ. **Fix:** use another letter, e.g. $T_a$, $0<a\le2$.
4. **$E,E'$ and $D,D'$ as chord endpoints.** Proof of Prop. `prop:three`, l. 1094–1099. Elsewhere $E$ is the $(d-2)$-flat or linear subspace (l. 103–110, 1415, 1450, 1473, 1882), $D$ is the box $D\subset\R^9$ (l. 1387, 1763ff.), and $D_J$ is a determinant (l. 1647). **Fix:** rename the endpoints, e.g. $A_1,A_1'$ and $A_2,A_2'$.
5. **$a_k$.** Lifts $a_k=1/(\mathrm i-x_k)$ (l. 316, 389, 408, 1897) versus pairwise coprime moduli $a_k$, with $M=a_1\cdots a_d$ (App. A, l. 1621, 1651–1660). Also $a_i,b_i$ are stereographic coordinates (App. C) and $a$ is a threshold (l. 719). **Fix:** rename the moduli, e.g. $M_k$ with $M=M_1\cdots M_d$.
6. **$c$, with many meanings.** Affine dependency $c$, $c^F_k$, $c_l$ (l. 315, 383–408, 1887); cap centres $c_k$ (l. 1187–1278, 1806–1816); $c_K$ (Cor. `cor:bang-large-n`, l. 793–800, where $K=\binom nd$); the point $c_H$ (l. 677); $(c,w)$ (Lemma `c4:lem:sine`); constants $c_0$ (l. 918) and $c=c(d,\eps_0)$ (l. 939). **Fix:** at least rename $c_K\to g_K$ (it is a multiple of $g$) and $c_H\to h_H$ or $o_H$.
7. **$s$.** The scale $s>0$ (§2, App. D), $s_H=s_F=\sin\psi$ (§4.2, l. 655–761, next to $K=\binom nd$), and $s_K=\sin(\pi/(2K))$ (§5.2, App. C). Also an index $s$ (App. A, l. 1647, 1658). **Fix:** rename one family, e.g. $s_H,s_F\to\sigma_H,\sigma_F$, or write $\hat s_K$.
8. **μ.** $\mu=\binom{n_0}d/N$ (Lemma `lem:B-random`, App. B), the distance argument of $w_\eps(\mu)$ (l. 814–835), and the admissible offset μ, $\mu_0$ (l. 1202–1286). **Fix:** write $w_\eps(m)$; the proof of Prop. `prop:nearcentral` already calls this quantity $m=\dist(0,H)$.
9. **δ.** The probability slack in the *statement* of Lemma `lem:B-random` (l. 530) versus the distance δ in the *statement* of the Barrier Theorem (l. 197). Also $\delta_i$, $\delta(s)$, $\delta_0$, $\delta_k=\beta_k-\beta_{k+K}$ (l. 1219), and $\bar\delta$ (App. B). **Fix:** rename the slack in `lem:B-random` and App. B, and rename $\delta_k$ in Lemma `lem:opposite-caps` (e.g. to $D_k$ once item 4 frees $D$).
10. **η.** The moment-curve scale (Lemma `lem:B-moment`, Fig. 1, App. D) versus the distance threshold in Cor. `cor:barrier` (`for every $\eta>0$`, l. 916–934). **Fix:** in Cor. `cor:barrier` use δ, which matches the proof's own phrase "with η in place of δ".
11. **τ and the word "level".** $\tau_H$ is the "level" of $H$ (l. 655–657). $\tau_k=s_K+\zeta_km_{\iota(k)}$ is also called "levels" (l. 1187, 1246, `room to spare in the levels $\tau$`). The two are different quantities. **Fix:** at l. 1246 say "in the cap parameters $\tau$", or rename $\tau_k$.
12. **$t$.** Base points $t_i$ (Lemma `lem:B-lemma2-flats`, App. D), heights $t(x)$ and $t_p$ (§4), arc fractions $t_k$ (§5.1), and the variable $t$ of $\Delta(t)$ and $W_K(t)$ (§5.2). Low risk because they sit in separate sections; say so in one line or rename the base points.
13. **$p$.** A point $p\in P$ (§4), $p=(t_0,0)$ (l. 351), $p=t_0$ (Lemma `lem:sixarc`, l. 1042), $p\in D$ (App. C), and $p\in[-1,1]^{m-1}$ (App. D). These clash with $p_d(n)$ visually. **Fix:** at least rename $p$ at l. 351.
14. **Indices $i$ and $j$.** In §4.3, sequences are $P_i,n_i,K_i$ (Barrier Theorem, Cor. `cor:barrier`), but Remark `rem:barrier-contra` uses $P_j,n_j,K_j$ (l. 953–965). Elsewhere $j$ is the flat dimension (Lemma `lem:B-lemma2-flats`, §6, App. D). **Fix:** use $i$ in the proof of Remark `rem:barrier-contra`.

**Lower-risk clashes.** These each sit inside separate proofs; fix them only if convenient.
- Δ: l. 655 / 1194 / 1692
- β: β∈Λ, l. 339 / β_k, l. 1212 / β_{d,j}, l. 1501
- Λ: l. 339 / j-flat, l. 1408
- χ: l. 1194 / homomorphism, l. 1629
- Γ: Gamma function, l. 1501 / dependency graph, l. 1690 / Γ_M, l. 1861
- ν: vector, l. 1363 / App. A, l. 1621 / App. D, l. 1861
- Q: ball, l. 721 / Q_k, l. 1099 / box, l. 1780
- T: right inverse, l. 343 / T_ε / 𝒯, l. 1099 / integer, l. 1630 / transversal, l. 1895
- h: l. 882 h_i / l. 971 / l. 1042 / half-sides, l. 1780 / index, l. 1856
- q: l. 699 / l. 1042 / q_k, l. 1316 / l. 1905
- g: g_F, l. 361 / l. 791 / g_i, l. 1356 / g_j, l. 1656 / orthogonal map, l. 1752 / g∈Γ_M, l. 1863
- f: l. 361 / l. 620 / l. 1204 / l. 1889
- u: normals / ς(u), l. 987 / l. 1029 / u_j=(1,j,…), l. 1646
- X: l. 248 / X_p, l. 694 / vertex X, l. 1084 / X_j, l. 1622 / l. 1862
- N vs N_a: l. 719
- M: M_k, l. 1111 / modulus, l. 1621 / grid, l. 1849
- m: m=d−j+1, l. 313 and l. 1403 / offsets m_H, m_i
- L: L_w / L_H, l. 714 / line, l. 1136 / index set, l. 1768
- U_H vs U_{d,j}
- C: C(u), l. 343 / C_*, l. 883 / C(c,τ), C_k / ellipsoid, l. 1518 / C_0
- Φ_j vs Φ: l. 1518
- ω_k vs ω: l. 1266
- α: l. 116 / l. 729 / l. 1015 / l. 1316
- W: l. 1200 / l. 1433 / l. 1648
- B: B_s, l. 347 / ball B^d / B_T, l. 1631 / 𝓑_l, l. 1863
- θ: θ_k / θ_{n,d} / l. 1154 / l. 1343
- φ, ψ: l. 1343
- F vs F^r_k: l. 1115
- I: 𝓘 / identity, l. 354 / index set, l. 1182
- x_k vs x_K: l. 793 / x=t_3
- b: b_k / b_j, l. 737 / b=(1,0) / l. 1638 / l. 1697
- r, A, S, y, z: several local uses each

## 10. Duplicated definitions
| Lines | Text | Fix |
|---|---|---|
| 60, 628, 747–748, 873, 942 (and $K=d+1$ at 1169, $K=4$ at 1725, "integer $K\ge3$" at 1168) | `$K=\binom nd$` | Define it once (l. 60). Delete the repeats at 628, 747–748 and 873, and say at 1168–1169 that §5.2 reuses $K=d+1=\binom{d+1}d$, which it already does. |
| 628, 748 | `$\theta_{n,d}=\frac{n-d}{n(d-1)}$` | Keep it at 628. Lemma `lem:second-moment` (l. 747–748) re-states all the standing hypotheses of l. 627–628; reduce it to "With the standing notation, …". |
| 987, 994 | `$\varsigma(u)=\sin(\pi u)$` | Delete the definition in the statement of Lemma `c4:lem:sine` or the one at l. 987. |
| 310, 315, 430, 1451 | `$E_0=\R^{d-2}\times\{0\}$` / `$E_0=\R^{j-1}\times\{0\}$` | Define it in Lemma `lem:B-lemma2-flats` only. At 430 and 1451 write "with $E_0$ as in Lemma …". |
| 179, 449, 586 | `$p_d(d+1)=d+1$` | Fine as recalls; 449 and 586 could just cite (a). |
| 1495, 1507 | `$R_j(\ball^d)=1$` | Delete the second occurrence. |
| 1300, 1310 | `$s_4<0.382684$` | Keep one. |

## 11. "As above", "by the above" and "the set above" without saying what
| Line | Text | Fix |
|---|---|---|
| 322 | `let $t^F_i$, $c^F$, $a^F_i$ be data as above` | `be base points, an affine dependency and lifts as in the first paragraph of the lemma` |
| 1473 | `let $o$, $E$, $r_0$, $V$, $\Psi$, $\Omega'$ be as above` | `be as in the paragraph \emph{Rescaling}` |
| 1679 | `then $p_d(n)\ge N_0M\ge N_0\nu^d$ by the above` | `by the previous paragraph` |
| 856 | `So the set above is the closed geodesic …` | `So $\Sph^{d-1}$ meets the slab in the closed geodesic …` |
| 1420 | (in the statement of Theorem `thm:flats`) `… and $R_j(\Omega)$ as above.` | This one names its symbols. Optionally write `as defined in this section`. |

## 12. Sentences over 45 words
Counting each inline formula as one word. Splits proposed.
1. **l. 283–292 (about 120 words, one sentence).** `To our knowledge the following are new: (i)~… (vi)~… that we know of.` **Split:** make it an `itemize`, or end each item with a full stop: `To our knowledge the following are new. (i) The improvement of Bang's bound (…). (ii) The value of $\lambda_3(4)$ (…) and the bound near the extremal pencil (…). (iii) …`
2. **l. 276–281 (about 50 words).** `Seeds are analogues of parity-check matrices … (see also Open problem~\ref{op:sigma}).` **Split:** `Seeds are analogues of parity-check matrices of linear covering codes; on covering codes see~\cite{GS85,CHLL}. Lemma~\ref{lem:B-random} is the additive analogue of the random covering codes of Krivelevich, Sudakov and Vu~\cite{KSV}. For linear covering codes even the optimal asymptotic density is open~\cite[Problem~40]{Green}; see also Open problem~\ref{op:sigma}.`
3. **l. 293–297 (about 47 words).** `The near-central barrier (…) is a short consequence of~\cite[Corollary~1.15]{GKP}, and Lemma~\ref{lem:B-random} is a variant of …` **Split** after `\cite[Corollary~1.15]{GKP}.` and start a new sentence: `Lemma~\ref{lem:B-random} is a variant of S\'andor's random bases …`.

Borderline (42–45 words), optional: l. 96–99 (`The inscribed regular simplex …`; split before `so $\rho\ge2/d$…`), l. 1456–1460, l. 1592–1594 (rewrite anyway, see item 2), and l. 1689–1694.

## 13. Nested parentheses
| Line(s) | Text | Fix |
|---|---|---|
| 159, 289, 442, 449, 475, 1486 | `(Proposition~\ref{prop:B-blowup}(c))` and the same with (a)/(b) | Drop the outer parentheses: `…, by Proposition~\ref{prop:B-blowup}(c).`, or write `(part (c) of Proposition~…)`. |
| 291 | `(Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c))` | `, by Lemma~…, Proposition~… and Proposition~\ref{prop:B-blowup}(c),` |
| 469, 1900 | `(Lemma~\ref{lem:B-moment}(a))`, `(Lemma~\ref{lem:B-lemma2-flats}(i))` | `by Lemma~…(a)` |
| 1557 | `(bounds: Lemma~\ref{lem:B-seed}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c))` | `; for bounds see Lemma~…, Proposition~… and Proposition~\ref{prop:B-blowup}(c).` |
| 212, 970 | `(Barrier Theorem~(a))` | `, by Barrier Theorem~(a),` |
| 556 | `\emph{Step 2 ((H2) and (H3) for large $d$).}` | `\emph{Step 2: (H2) and (H3) for large $d$.}`. Also align Steps 1 and 3 (`Step 1: parameters.`, `Step 3: bound on $\sigma_d$.`). |
| 1691 | `(for disjoint index sets … the families $(A_i)_{i\in I}$ and $(A_{i'})_{i'\in I'}$ are independent)` | Make it a separate sentence after the inequality: `Here $\Gamma$ is a dependency graph if, for disjoint …, the families … are independent.` |
| 404 | `(for $d=2$, $y_k(s)=s/(\mathrm i-x_k)$)` | Math inside text parentheses; acceptable. Optionally `; for $d=2$ this reads …`. |

## 14. Inconsistent terminology
1. **Bang (l. 25, 69, 262, 601, 605, 1398, 1491, 1503, 1557).** l. 69 *defines* "Bang's bound" as $K\lambda_d(n)\ge1$. It is then used for $K\rho(P)\ge1$ (601), for the general plank theorem on balls and convex bodies (605, 1398, 1503, 1557), and alongside "Bang's plank theorem" (25, 1491) and "Bang's inequality" (262). **Fix:** use "Bang's plank theorem" for the general statement and "Bang's bound" only for $K\lambda_d(n)\ge1$ and $K\rho(P)\ge1$. At 262 write "equality in Bang's plank theorem".
2. **Additive basis versus restricted additive basis (l. 143, 155, 269–276, 290).** l. 143 defines *restricted* bases (distinct summands). l. 273 says `For an additive basis $A$ of order $d$ of $\Z_N$` while covering both kinds (Jia's bases allow repeated summands). **Fix:** at 273 write `For a restricted additive basis …`, and say "(unrestricted) bases" for Jia.
3. **"Near-central" (l. 189 versus 212, 450, 808, 970, 1144, 1146).** It is defined for *sequences* but applied to simplices, sets and triangles. **Fix:** add to l. 189–190 `we also call the sets $P_i$ near-central`. Also use the term in Barrier Theorem (a) (see item 15).
4. **"Level"** for both $\tau_H$ and $\tau_k$ (see item 9.11).
5. **"Block"** for both the sums $w_i$ (Lemma `lem:sixarc`) and the sets of $j+1$ groups (App. D, l. 1849, 1890). Rename one, e.g. "chart block" in App. D.
6. **"Angular width"** of zones (l. 79–80) versus **"width"** of spherical segments (l. 812–814, the same notion). Use one term, or add `(the width of the corresponding segment)`.
7. **With and without "the".** "Main Theorem~(b)" (l. 99, 207, 264, 274, 288) versus "the Main Theorem~(b)" (581, 651, 975). Likewise "Barrier Theorem~(a)" (212, 970) versus "the Barrier Theorem~(a)" (955, 957, 963). Pick one.
8. **Simplex condition.** `for simplices ($n=d+1$)` (abstract, l. 26) versus `for simplices ($K=d+1$)` (l. 84). Use $n=d+1$ in both.
9. **"mod π"** everywhere except `modulo $\pi$` at l. 1551.
10. **A remark that is really a result.** Remark `rem:barrier-contra` states a quantitative result with a proof and is cited as such (l. 209, 1548). Consider Corollary. Remark `rem:square` and Remark `rem:boundary` also have proofs; these are acceptable.

## 15. The same thing said twice
| Lines | What | Fix |
|---|---|---|
| 154–156 and 1599–1608 | The question whether unequally spaced $d$-sums beat $\pi/p_d(n)$, and $\lambda_2(5)\le0.1705$, are both stated twice. | Keep the question in one place, preferably §1.2, and let §8 say only `(see Section~\ref{sec:intro-upper})`. |
| 810–813 and 858–859 | `segments … that cover $\Sph^{d-1}$ have total width at least $\pi$` [GKP, Cor. 1.15], twice on one page | At 858–859: `By~\cite[Corollary~1.15]{GKP} (quoted above), …`, or delete the l. 812 clause. |
| 189–190, 195–196, 203–204 | Defines "near-central", then Barrier Thm (a) spells out the definition instead of using it, and l. 203–204 spells it out again with lim sup | (a): `If $n>d$ and $(P_i)$ is a near-central sequence of $n$-point sets in $\ball^d$, then …` |
| 31–32, 208–209, 945–946, 1548–1549 | "Beating either conjecture needs spanned hyperplanes far from the centre" | Abstract plus §1.3 plus the Remark is enough. At 1548–1549, cut the sentence after `Conjecture~\ref{conj:asymp}`. |
| 980–981 and 1328–1329 | The upper bound of Cor. `cor:simplex` and the claim that it cannot be increased | Keep one. |
| 1015–1017 and 1130–1132 | The reduction $c=\alpha/2$ turning `eq:sixarc-star` into `eq:sixarc-G` | Keep the explanation at 1015–1017 and cite it at 1130. |
| 1383–1387 and 1744–1766 | Degenerate sets and normalisation, first in the overview and then in App. C | Acceptable as overview plus detail. At 1383–1384 say "spans at most one plane" consistently with App. C, which also covers the collinear case. |

## 16. Hyphenation and wording nits
- l. 1177 `a half great circle` → `half of a great circle`.
- l. 731 `List the $L_H$ in decreasing order` → `nonincreasing order` (ties are possible).
- l. 507 `We verify it.` → `We verify the seed.` ("it" could mean $p_2(12)=56$).
- l. 1156 `By symmetry in the first axis` → `By reflection in the first axis`.
- l. 1096 `That endpoint is not $A$ or $A'$` → `The other endpoint of its chord is not $A$ or $A'$`.
- l. 1147 `(Section~\ref{sec:intro})` points to the whole of Section 1; label §1.1 and cite it.
- l. 595 `in the last bound` → `in the bound $\pi/(2\sigma_d)\le(\pi+o(1))\,d\log d$`.

## 17. Checked and found consistent (no action)
- **"i.e." / "that is":** no "i.e." or "e.g." anywhere.
- **Sentence-initial "As":** only l. 799 ("As $n\to\infty$"), l. 1227 ("As $j$ runs over") and l. 1833 ("As consistency checks"). None is causal.
- **Spelling:** British throughout (centre, neighbourhood, labelling, normalise, summarise, colour, Organisation). No "-ize" forms.
- **Hyphenation:** "nonnegative", "nonempty", "nonincreasing", "noncollinear" (no hyphen); "$k$th", "$j$th"; "$d$-subset(s)"; "counter-clockwise"; "set-up", "blow-up" (noun) and "blow up" (verb); "floating point" and "branch and bound" as nouns, hyphenated as adjectives.
- **Cross-references:** every other `\ref`/`\eqref` was checked against the content of its target and is correct.
- **Unused labels:** `sec:related`, `sec:clusters`, `sec:three`, `sec:window`, `c3:weps`, `rem:boundary` and `op:dim`/`op:simplex`/`op:small`/`op:limit`/`op:stability` are never referenced. This is harmless.
