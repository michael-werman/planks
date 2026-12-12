# R5: readability review of Section 6, Section 7 and Appendices A–D

Referee report on "Planks through points: covering by spanned hyperplanes". Line numbers are those of `P5_flats_open_appendices.txt`.

## 1. Overall verdict

The mathematics in this part is correct as far as I checked. I re-derived Theorem 6.1(a), the constant $U_{d,j}$, the equality $\omega_d/(\omega_j\omega_{d-j})=\frac jd\beta_{d,j}$, every step of Appendices A, B and D, the soundness of the five tests in Appendix C, and the run statistics (the test counts add up to 13 533 308, and 27 066 615 boxes = 2·leaves − 1). I found no mathematical error.

Readability is uneven:
- **Section 6.** A non-specialist will follow the statement of Theorem 6.1, but the setup paragraph packs seven definitions into running prose. The grid-construction paragraph (1327–1339) is an outline of Appendix D written with symbols that are defined only in Appendix D. The section never says that it is independent of the rest of the paper, or that only the exponent is sharp.
- **Section 7.** Problems 1 and 4 are short essays, not questions. The "Computations" subsection is reproducibility material and does not belong under "Open problems".
- **Appendix C.** It is sound but hard to audit:
  - the five test names are never expanded;
  - the five admissibility conditions are scattered over three places;
  - the normalisation is a single sentence of five steps;
  - the rounding rule ("the safe direction for the sign of its net coefficient") is not stated precisely enough to check;
  - three different commit hashes are cited for the certificates.

**The three changes that would help a reader most:**
1. **Appendix C.** Put a test table (name, meaning, conclusion) in the Outline. Gather (F), (N) and (O1)–(O3) into one list. Number the normalisation steps. State exactly which quantities are irrational and how each one is rounded (issues 1–3, 10–14).
2. **Section 6.** Open the section with one sentence saying it is self-contained and determines only the exponent. Move the detailed grid paragraph into Appendix D as its idea paragraph, and leave a three-sentence summary in Section 6 (issues 5–7).
3. **Section 7.** Make each open problem a single question with at most one sentence of context. Move the commentary of Problems 1 and 4 out of the list. Move Problem 5 under "The conjectures". Move the computer-dependence list out of the open-problems section. Pin one commit or DOI everywhere (issues 4, 8, 9, 17, 22–27).

## 2. Issues

The issues are numbered from most to least important.

**1. [major] 1588–1591, "*Outline.* We follow the plan … tests DOM, ORD, INF (no point of the box satisfies (N), all of (O1)--(O3), or (F), respectively) and WIT, WIN".**

Problem: The five acronyms are never expanded anywhere in the paper. The parenthetical "respectively" mapping is hard to parse, and the conditions it names are defined only later. A checker needs a map before the details.

Fix: replace lines 1588–1591 with the text below. The expansions in the "name" column are my guesses; use the author's own names.

```latex
\emph{Outline.} We follow the plan of Section~\ref{sec:tetra}. Degenerate sets are handled directly. A
tetrahedron is normalised to a point $p$ of a box $D\subset\R^9$ satisfying five conditions, (F), (N) and
(O1)--(O3), listed below. A bisection of $D$ then runs until every box $Q$ passes one of five tests, each
checked in exact arithmetic:
\begin{center}\small
\begin{tabular}{@{}lll@{}}
\toprule
Test & name & conclusion, at every point of $Q$\\
\midrule
DOM & domain & (N) fails\\
ORD & order & (O1), (O2) or (O3) fails\\
INF & infeasible & (F) fails\\
WIT & witness point & $\rho\ge s$\\
WIN & window (Lemma~\ref{lem:caps}) & $\rho\ge s$\\
\bottomrule
\end{tabular}
\end{center}
```

**2. [major] 1597–1599 and 1613–1619. (F) appears as an item at 1598, is restated mid-sentence at 1613–1614 ("which satisfies (F), that is, for each triple…"), and (N), (O1)–(O3) form a second list. (O3) is not even an item label ("(O2) $m_1\ge|m_2|$; \quad (O3)").**

Problem: The checker must assemble the admissibility conditions from three places.

Fix:
- At 1596–1599, replace
  `; and \begin{itemize} \item[(F)] any three of the facet planes have a common point in $\ball^3$ (the vertex they share). \end{itemize}`
  with
  `; and any three facet planes have a common point in $\ball^3$, the vertex they share.`
- At 1613–1619, replace from `which satisfies (F), that is,` through `(O3) $|m_3|\ge|m_4|$.\n\end{itemize}` with:

```latex
which satisfies the following conditions.
\begin{itemize}
  \item[(F)] For each triple $T$ of indices, the equations $\ip x{u_l}=m_l$ ($l\in T$) have a common solution $x\in\ball^3$.
  \item[(N)] $a_3^2+b_3^2\le1$ and $a_4^2+b_4^2\le1$.
  \item[(O1)] $|\ip{u_i}{u_j}|\ge\ip{u_1}{u_2}=(1-a_2^2)/(1+a_2^2)$ for all $i\ne j$.
  \item[(O2)] $m_1\ge|m_2|$.
  \item[(O3)] $|m_3|\ge|m_4|$.
\end{itemize}
```

**3. [major] 1668–1670, "with square roots and $s$ replaced by rational bounds (less than $10^{-30}$ apart for $s$), each taken in the safe direction for the sign of its net coefficient".**

Problem: "Net coefficient" is undefined. The reader is not told which quantities are irrational. The reader is also not told that the centre data $u_i^0=\operatorname{St}(a_i^0,b_i^0)$ are rational, which is what makes the tests exactly checkable.

Fix: replace the clause from `every test is then checked` to `net coefficient.` with:

```latex
every test is then checked in exact rational arithmetic (Python integers and fractions). As $p^0$ is
dyadic and $\operatorname{St}$ is a rational map, the $u_i^0$, $m_i^0$ and $h$ are rational. The only
irrational quantities are $s$ and the Euclidean norms (in $r_i$, in INF and WIN, and $|x|$ in WIT). Each
one is replaced by a rational upper or lower bound, chosen so that the rational inequality implies the
real one; for $s$ the two bounds are less than $10^{-30}$ apart.
```

**4. [major] 1479–1481 (commit `25182226…`), 1679–1680 (commit `f9e4144`), the TODO at 1490, and Section 1 (commit `0fd60f34…` for `lambda2_five`).**

Problem: Three different commits are given for "the" certificates. A checker cannot tell which tree holds the authoritative scripts and logs. The parenthetical "(the independent log, of its own script only; Section~\ref{sec:comp})" is also opaque.

Fix: pin a single archived commit (or Zenodo DOI) and use it in all three places. Replace the clause at 1680 with:

```latex
each log records the SHA-256 hash of the script it ran.
```

**5. [major] 1327–1339, "*The grid construction.* … This is Proposition~\ref{prop:flats-constr} …".**

Problem: A 13-line paragraph between two proofs uses charts, blocks, groups, transversals, $\nu$ and $M$, which are all defined only in Appendix D. In effect it is Appendix D's idea paragraph, placed where the reader cannot yet use it. Meanwhile Appendix D itself starts without an idea paragraph (1687: "where the construction is outlined").

Fix, in two parts.
- Replace 1327–1339 with:

```latex
\emph{Constructions.} The upper bounds (b) and (c) use the rescaling above, which replaces $\Omega$ by
$\Omega'\supseteq\ball^d$, and clusters near $E_0$. By Lemma~\ref{lem:B-lemma2-flats}(ii) and~(iii) their
limiting flats are $E_0\oplus\R(0,w)$, and the covering radius is governed by how well the lines
$\R w\subset\R^m$ approximate every line of $\R^m$. For (c) the directions of the $w$ come from additive
bases, as in Section~\ref{sec:hyperplanes}. For (b) they form a grid: $m(j+1)M^{m-1}$ points give lines
$\R w$ within angle about $\sqrt{m-1}\,M^{-(j+1)}$ of every line of $\R^m$
(Proposition~\ref{prop:flats-constr}, Appendix~\ref{app:flats}). As $m-1=d-j$, this is of order
$n^{-(j+1)/(d-j)}$, the order of (a).
```

- In Appendix D, replace the opening `We use the notation of Section~\ref{sec:flats}, where the construction is outlined.` with:

```latex
We use the notation of Section~\ref{sec:flats}.

\emph{Idea.} By Lemma~\ref{lem:B-lemma2-flats}(iii) we need clusters whose vectors $w$ approximate every
line of $\R^m$. We cover the lines of $\R^m$ by $m$ charts. In a chart, the line through $(p,1)$,
$p\in[-1,1]^{m-1}$, is approximated by the line through $(\xi/\nu,1)$, with $\xi/\nu$ on a grid of step
$1/\nu\approx2M^{-(j+1)}$. Each chart has its own block of $j+1$ groups of $M^{m-1}$ points. A transversal
(one point from each group of the block) spans a $j$-flat whose $w$ is a sum with one term from each group.
Base-$M$ digits, with group $l$ supplying digit $l$, make these $M^{(j+1)(m-1)}$ sums run over the whole
grid (Lemma~\ref{lem:chart-sumset}).
```

**6. [major] 1272–1279, the opening paragraph.**

Problems:
- The section is not marked as secondary: nothing says it is independent of the rest of the paper. (I checked: no proof outside Section 6 cites Theorem 6.1, Remark 6.2 or Remark 6.3.)
- The exponent-versus-constant distinction appears only as "our constants are cruder", with no pointer to where the gap is quantified.
- "Universal order of magnitude" is vague.
- $m$ ("lines in $\R^m$, $m\ge3$") is used before it is defined (at 1286).
- Remark 6.3 (ellipsoids) is not announced.

Fix: replace 1272–1279 with:

```latex
This section extends the problem to $j$-flats and to other bodies; no other section depends on it. For
$n$ points in a compact set $\Omega\subset\R^d$ with nonempty interior, the least covering radius of the
$j$-flats they span has order $n^{-(j+1)/(d-j)}$ for fixed $d$, $j$ and $\Omega$ (Theorem~\ref{thm:flats}).
The exponent comes from counting: there are at most $\binom n{j+1}\le n^{j+1}$ spanned $j$-flats, and the
$\rho$-neighbourhood of a $j$-flat meets $\Omega$ in volume $O(\rho^{d-j})$, so covering $\Omega$ needs
$n^{j+1}\rho^{d-j}$ bounded below. Part~(a) of the theorem makes this precise, and parts~(b) and~(c) give
constructions of this order.

Only the exponent is determined; the constants are not. For hyperplanes, part~(c) transfers the
constructions of Sections~\ref{sec:upper} and~\ref{sec:pd} to $\Omega$. For $j<d-1$ the constants are
cruder (see~\eqref{eq:flats-bounds} and Open problem~\ref{op:flats}). The limiting flats are then indexed by
lines in $\R^{d-j+1}$, of dimension at least $3$, for which we know no analogue of the additive structure of
angles mod $\pi$, so we use grids of directions instead of additive bases (Appendix~\ref{app:flats}).
Remark~\ref{rem:ellipsoid} restates the hyperplane problem for ellipsoids.
```

**7. [major] 1281–1290, the setup paragraph.**

Problem: Seven notions are defined in one run-on paragraph: $\mathcal F_j$, $\rho_{\Omega,j}$, $\lambda^{(j)}_\Omega$, $m$, $|\Omega|$, $\omega_k$, and $R_{o,E}$ together with $R_j$. The monotonicity remark comes at the end, after $R_j$. The role of $m$ (the dimension of $E_0^\perp$) is never stated.

Fix: replace 1281–1290 with:

```latex
Throughout, $\Omega\subset\R^d$ is compact with nonempty interior, $1\le j\le d-1$, and $m=d-j+1$, so that
$\R^d=\R^{j-1}\times\R^m$ as in Lemma~\ref{lem:B-lemma2-flats}. We write $|\Omega|$ for the volume of $\Omega$
and $\omega_k$ for that of the unit ball of $\R^k$. For finite $P\subset\R^d$, let $\mathcal F_j(P)$ be the set of
$j$-flats through $j+1$ affinely independent points of $P$, and
\[
  \rho_{\Omega,j}(P)=\max_{x\in\Omega}\min_{\Lambda\in\mathcal F_j(P)}\dist(x,\Lambda),\qquad
  \lambda^{(j)}_\Omega(n)=\inf\{\rho_{\Omega,j}(P):P\subset\Omega,\ |P|=n\}\quad(n\ge j+1),
\]
with $\rho_{\Omega,j}(P)=\infty$ if $\mathcal F_j(P)$ is empty. As $\mathcal F_{d-1}(P)=\mathcal H_P$,
$\lambda^{(d-1)}_{\ball^d}(n)=\lambda_d(n)$ for $n\ge d$. Adding a point of $\Omega$ to $P$ only adds flats,
so $\lambda^{(j)}_\Omega$ is nonincreasing in $n$.

The upper bounds depend on how far $\Omega$ reaches from a $(j-1)$-flat through an interior point. For
$o\in\inter\Omega$ and a $(j-1)$-dimensional linear subspace $E$, let
$R_{o,E}(\Omega)=\max_{x\in\Omega}\dist(x,o+E)$, and let $R_j(\Omega)$ be the infimum of $R_{o,E}(\Omega)$ over
all such $o$ and $E$.
```

**8. [major] 1427–1441, Open problem 4 (Stability).**

Problem: The item runs 15 lines. Two questions are followed by five sentences of commentary: the equality case of [JP], Lemma 4.5 seen as stability, the $d=2$ equidistribution argument, and the averaging limit of Lemma 4.1. The questions get lost.

Fix:
- End the item after "…as in our constructions?" at 1433.
- Change "$n^d\rho(P_n)-n^d\lambda_d(n)\to0$" to "$n^d(\rho(P_n)-\lambda_d(n))\to0$".
- Move the text from "For fixed $n$ and spanned hyperplanes near the centre" to "…$\ge\pi$." (1433–1441) unchanged into an unnumbered paragraph after the list, headed `\emph{Remarks on Problem~\ref{op:stability}.}`.

**9. [major] 1413–1417, Open problem 1.**

Problem: The item is a cross-reference followed by a 3-line parenthetical. The actual question, "prove $\liminf_nn^d\lambda_d(n)\ge\frac\pi2d!$", is never stated in it.

Fix: replace the item text through "…of Section~\ref{sec:intro})." with:

```latex
Prove Conjecture~\ref{conj:asymp}, $\liminf_nn^d\lambda_d(n)\ge\frac\pi2\,d!$, even for $d=2$. Known bounds
are in Table~\ref{tab:bounds}. The conjecture holds for near-central configurations (the Barrier Theorem),
and in particular, by its part~(a), for the clusters of Section~\ref{sec:upper} at each fixed $n$ as $s\to0$.
```

Keep the two sentences that follow ("Even … would be progress; …").

**10. [minor] 1601–1608, the normalisation: one sentence of about 90 words chaining five operations with "first … then … then … and finally, if needed".**

Problem: A checker must verify that each operation preserves the earlier ones, which is hard to do in a single sentence.

Fix: replace from `So we may first fix the sign` to `nonnegative second coordinate.` with:

```latex
So we may apply, in order:
\begin{enumerate}[label=(\roman*),nosep]
  \item a sign change of $(u_1,m_1)$ so that $m_1\ge0$, and a rotation taking $u_1$ to $e_3=(0,0,1)$;
  \item sign changes of $(u_i,m_i)$, $i=2,3,4$, so that $u_2,u_3,u_4$ have nonnegative third coordinates;
  \item a rotation about $e_3$ after which $u_2$ has second coordinate $0$ and nonnegative first coordinate;
  \item if needed, $(y_1,y_2,y_3)\mapsto(y_1,-y_2,y_3)$, which fixes $e_3$, $u_2$, the offsets and the
        third coordinates, so that $u_3$ has nonnegative second coordinate.
\end{enumerate}
```

**11. [minor] 1621–1622, "Boundary cases … do occur, so below these conditions are excluded only by strict inequalities."**

Problem: "Conditions are excluded" is unclear. The intended point is that a test discards a box only if a condition fails strictly on the whole closed box.

Fix: replace with:

```latex
Boundary cases such as $a_2=1$, $m_1=0$, $a_3^2+b_3^2=1$ and equality in (O1)--(O3) do occur. So DOM, ORD
and INF below discard a box only when a condition fails, with strict inequality, at every point of the closed box.
```

**12. [minor] 1651–1657, WIN.**

Problem: The reader must go back to Section 5 to recall $c_k$, $\tau_k$ and why the indices are $k+3$ and $j\in\{k+1,k+2\}$. The parenthetical "(with $K=4$ and $s=\sin(\pi/8)$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b); the labelling is fixed for the whole box)" is cluttered.

Fix: replace `(with $K=4$ and $s=\sin(\pi/8)$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b); the labelling is fixed for the whole box)` with:

```latex
(fixed for the whole box; here $K=4$, $c_k=\zeta_ku_{\iota(k)}$ and $\tau_k=s+\zeta_km_{\iota(k)}$ for
$k\in\Z_8$, so the indices $k+K-1$ and $k+1,\dots,k+K-2$ of~\eqref{eq:caps-G} are $k+3$ and $k+1,k+2$)
```

Then end the WIN item (after "so $\rho\ge s$ on $Q$.") with:

```latex
The bound $\max_Q|m_i|\le\frac35$ is the hypothesis $\max_i|m_i|\le\mu$ of Lemma~\ref{lem:caps} for
$\mu=\frac35$, which is admissible by Lemma~\ref{lem:W}(b).
```

**13. [minor] 1665–1666, "A box all of whose sides are below $2^{-30}$ is not split; … (in fact no box with all sides below $2^{-5}$ was split)."**

Problem: Two thresholds and a double negative. The reader has to work out that neither the $2^{-30}$ rule nor the $2^{-50}$ grid ever came into play.

Fix:

```latex
To guarantee termination, a box with all sides below $2^{-30}$ is never split, and an uncertified box of
that size would make the run fail. This rule never applied: no box with all sides below $2^{-5}$ needed splitting.
```

**14. [minor] 1674–1678, "The run".**

Problems:
- The counts are listed in the order WIN, WIT, but the order everywhere else is WIT, WIN.
- "The same floating-point proposals … with a different bisection" reads as a contradiction: with a different bisection, the proposals cannot be the same.
- "Independent" should say what is independent, namely the exact checker, which is the only part soundness depends on.

Fix: list the counts as "DOM, ORD, INF, WIT, WIN" (or add a column to the table of issue 1). Replace `An independent implementation of the exact tests (with a sharper radius bound for $\operatorname{St}$, and the same floating-point proposals), with a different bisection, also certifies` with:

```latex
A second, independently written exact checker (with a sharper radius bound for $\operatorname{St}$),
driven by the same floating-point proposal code but with a different bisection, also certifies
```

**15. [minor] 1494–1497, "*Idea of the proof.*".**

Problems:
- The paragraph uses $a_1,\dots,a_d$ and $\nu$ before they are defined, without saying that $a_k\approx\nu$ are pairwise coprime.
- It omits the count that gives the result: about $n_0\nu$ elements cover a group of order about $N_0\nu^d$.

Fix: replace with:

```latex
\emph{Idea of the proof.} We blow up a seed $\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ into a subset of
$\Z_{N_0}\times\Z_M\cong\Z_{N_0M}$, where $M=a_1\cdots a_d$ is a product of pairwise coprime moduli
$a_k\approx\nu$. Each $l_j$ is replaced by $\{l_j\}\times X_j$, where $X_j\subset\Z_M$ is an arithmetic
progression of length about $\nu$ whose generator is $\equiv j^{k-1}\pmod{a_k}$ for each $k$. For the $d$
seed indices chosen to represent a residue $r$, these generators form a Vandermonde system that is
invertible mod $M$. The key step, Lemma~\ref{lem:box-cosets}, shows that then the $d$ progressions add up to
all of $\Z_M$. So about $n_0\nu$ elements cover a group of order about $N_0\nu^d$, which gives
$p_d(n)/n^d\gtrsim N_0/n_0^d$.
```

**16. [minor] 1545–1551, end of "*Lift.*".**

Problems:
- "Adding elements keeps this property" has an unclear referent.
- The last four lines interleave two cases, a parenthetical about the range of $n$, and the final bound.

Fix:
- Replace "Adding elements keeps this property" with "Adding elements of $\Z_{N_0M}$ to $S$ keeps every element a sum of $d$ distinct elements".
- Display the final bound:

```latex
\[
\frac{p_d(n)}{n^d}\ \ge\ N_0\Bigl(\frac1{n_0}-\frac{C_0+W_0}n\Bigr)^d\qquad(n\ge n_0(C_0+W_0)),
\]
```

- Put the parenthetical "(which implies …)" after the display as a separate sentence.

**17. [minor] 1463–1482, Subsection 7.1 "Computations".**

Problem: The itemised list of which results depend on a computer, and the repository links, are reproducibility material. Placing them under "Open problems and numerical evidence" makes a computer-assisted proof look like "evidence".

Fix: move the sloppypar block (1465–1482) to a short unnumbered section "Computations" immediately before `\appendix`. Keep only the "Simplices" paragraph (1484–1488) in Section 7, as `\paragraph{Numerical evidence.}`.

**18. [minor] 1306–1312, Theorem 6.1(c).**

Problem: Item (c) opens with "For hyperplanes ($j=d-1$) and $n>d$". It then adds a lower bound under a different hypothesis, and ends with "these lower bounds hold for all $n\ge d$", which partly contradicts the opening condition.

Fix: replace 1306 with `\item For hyperplanes ($j=d-1$): if $n>d$, then`. Replace 1311–1312 with:

```latex
If, moreover, $\Omega$ is a convex body of minimal width $W$, then for all $n\ge d$
$\lambda^{(d-1)}_\Omega(n)\ge W/(2\binom nd)$, and hence $n^d\lambda^{(d-1)}_\Omega(n)\ge d!\,W/2$.
```

**19. [minor] 1350–1351, "For $j=d-1$, Theorem~\ref{thm:flats}(c) is much stronger than Theorem~\ref{thm:flats}(b)".**

Problem: This is the natural place to make the exponent-versus-constant point explicit, and the sentence does not do it.

Fix:

```latex
For $j=d-1$, parts~(b) and~(c) have the same exponent $d$ but very different constants: (c) gives
$\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$ (the Main Theorem~(b)), whereas (b) gives $U_{d,d-1}=(2d)^d$
(both times $R_{d-1}(\Omega)$).
```

**20. [minor] 1356–1362, proof of (c), upper bound.**

Problems:
- The parenthetical "(the base points lie on a moment curve with distinct $x_k$, so any $d-1$ of them affinely span $\R^{d-2}$)" repeats the proof of Lemma 2.2.
- A five-term chain of (in)equalities runs inline across three lines.

Fix:
- Replace `By that lemma and its proof (the base points lie on a moment curve with distinct $x_k$, so any $d-1$ of them affinely span $\R^{d-2}$), $\mathcal H_{P_s}$` with `By the proof of that lemma, $\mathcal H_{P_s}$`.
- Display the chain:

```latex
\[
\lambda^{(d-1)}_\Omega(n)\le\lim_{s\to0}\rho_{\Omega,d-1}(\Psi(P_s))=r_0\lim_{s\to0}\rho_{\Omega',d-1}(P_s)
\le r_0R_{E_0}(\Omega')\sin\frac\pi{2N}=R_{o,E}(\Omega)\sin\frac\pi{2N}.
\]
```

**21. [minor] 1376–1379 and 1392–1394, Remark 6.2.**

Problems:
- The definition of $\beta_{d,j}$ is split from its sources, which come 15 lines later in a sentence fragment ("Sources: $j=1$, …").
- The digression on why the Gamma formula is not used at $j=1$ and $j=d-1$ interrupts the statement.

Fix: replace `where $\beta_{d,1}=\beta_{d,d-1}=1$ and … it is below Bang's constant $1$.` with the display below, and delete the "Sources:" paragraph (1392–1394).

```latex
where
\[
\beta_{d,j}=\begin{cases}
1, & j=1 \quad\text{(\cite[Theorem~3.1]{BL}, ellipsoid part)},\\[2pt]
\Gamma(\tfrac j2)\Gamma(\tfrac{d-j}2+1)/\Gamma(\tfrac d2), & 2\le j\le d-2 \quad\text{(\cite[Theorem~8.2]{AKP}, all weights $1$; for $j=2$, \cite[Corollary~8.3]{AKP}, extending~\cite{Moese})},\\[2pt]
1, & j=d-1 \quad\text{(Bang; Lemma~\ref{lem:bang})}.
\end{cases}
\]
(The Gamma expression is not used at the ends: for $j=1$ it exceeds $1$, which one central line with
$\rho=1$ shows is false, and for $j=d-1$, $d\ge4$, it is below $1$.)
```

**22. [minor] 1472–1475, the "Confirmation only" bullet.**

Problem: The bullet holds one 60-word sentence covering four checks.

Fix: replace from `For Proposition~\ref{prop:three},` to `none is used in the proof.` with:

```latex
For Proposition~\ref{prop:three} there are two further checks, neither used in the proof. First, an exact
enumeration of the vertices of the four pieces in the proof of Lemma~\ref{lem:sixarc} (without the
condition $t_i<\frac13$), with the sine products checked at them, confirms that each piece lies in the set
where its candidate arc works. Second, two independent exact branch-and-bound programs (the second also
with interval arithmetic) confirm the statement away from the equality cases.
```

**23. [minor] 1484–1488, simplices numerics.**

Problems:
- The paragraph does not say how the minimisation was done (method, number of starts), so "nothing below was found" cannot be weighed.
- For $d=3$ the value is now a theorem, so the run is only a sanity check, which the paragraph does not say.

Fix:
- Add the method and the number of starts in one clause, e.g. "(… from $N$ random starts; details in COMPUTATIONS.md)".
- Change "For Conjecture~\ref{conj:simplex} with $d=3,4$" to "For Conjecture~\ref{conj:simplex} with $d=4$, and as a check for $d=3$ (Theorem~\ref{thm:tetra}),".
- "against" → "compared with".

**24. [minor] 1442, Open problem 5 "Does $\lim_n n^d\lambda_d(n)$ exist?".**

Problem: This question is not about the structure of near-optimal configurations, yet it sits under that heading.

Fix: move the item to the end of "The conjectures" (after item 3) and renumber.

**25. [minor] 1448–1449, "The bound $\sigma_d\,d!\le1$ comes only from $p_d(n)\le\binom nd$. For $d=2$ this is strict for $n\ge5$".**

Problem: "This" could refer to either inequality.

Fix: "For $d=2$ this is strict for $n\ge5$" → "For $d=2$, $p_2(n)<\binom n2$ for $n\ge5$".

**26. [minor] 1455–1460, Open problem 7.**

Problems:
- "The bounds of~\eqref{eq:flats-bounds} are far apart" is not quantified.
- "There it is the case…" has an unclear referent.
- $j=d-1$ is listed although the problem is for $j\le d-2$.

Fix:
- After "far apart" add "(for $d=3$, $j=1$: $\sqrt2$ and $6\sqrt2$)". I checked: $((j+1)!\beta)^{1/(d-j)}=\sqrt2$ and $U_{3,1}=\sqrt2\cdot6$.
- Replace "holds for $j\in\{1,2,d-1\}$ ($\beta_{d,j}=1$)" with "holds for $j=1,2$ (and, by Bang, for $j=d-1$), where $\beta_{d,j}=1$,".
- Replace "There it is" with "For $3\le j\le d-2$ it is".

**27. [minor] 1419–1421, Open problem 2.**

Problem: A single sentence joins the reason the planar proof fails with the dimension count for the computer search.

Fix: split after "neither available for $d\ge3$." and begin the next sentence "The computer-assisted proof for $d=3$ searches a $9$-dimensional space; for $d=4$, the space of five facet hyperplanes up to rotation is $14$-dimensional, probably out of reach of the same method."

**28. [minor] 1528–1530, "As $\det V_J$ is invertible mod $M$, for any $y\in\Z^d$ every integer vector $z\equiv(\det V_J)^{-1}\adj(V_J)\,y\pmod M$ …".**

Problem: The adjugate formula is more than the argument needs.

Fix: replace from `As $\det V_J$` to `$\chi_J$ is onto.` with:

```latex
As $\gcd(\det V_J,M)=1$, $V_J$ is invertible mod $M$. So for an integer $w$ some $z\in\Z^d$ has
$V_Jz\equiv(w,\dots,w)\pmod M$; then $\chi_J(z)\equiv w\pmod{a_k}$ for every $k$, so $\chi_J(z)=w$ and
$\chi_J$ is onto.
```

**29. [minor] 1570–1571, "We have $n_0\ge2d$ (so that … applies), since $\mu\ge\dots$".**

Problem: The conclusion comes first, then its purpose, then its proof.

Fix:

```latex
As $N\ge1$, $\mu\ge(1+2\delta)\log(2N)\ge\log2$, so $n_0-d+1\ge\mu d^2/\delta\ge4\log2\cdot d^2\ge d+1$,
that is, $n_0\ge2d$. Hence $d/(n_0-d+1)\le1$, as Bernoulli's inequality below requires.
```

**30. [minor] 1576–1579.**

Problem: Suen's bound and the auxiliary inequality on $\delta$ are one inline chain with an "in particular" parenthetical.

Fix: display it:

```latex
\[
\Pr(\text{no }A_J)\le\exp\bigl(-\mu+\bar\Delta e^{2\bar\delta}\bigr)\le\exp\bigl(-\mu(1-\tfrac\delta2e^{2\delta})\bigr)
\le\exp(-\log(2N))=\frac1{2N},
\]
since $e^{2\delta}\le e^{1/2}<1.65$ gives
$(1+2\delta)(1-\frac\delta2e^{2\delta})\ge1+1.175\delta-1.65\delta^2\ge1$.
```

Also add at the start of the appendix "(the idea is sketched after Lemma~\ref{lem:B-random})".

**31. [minor] 1292–1296, "*Rescaling.*".**

Problem: The paragraph sits before Theorem 6.1, but it is used only in the proofs of (b) and (c), and in Appendix D. It delays the theorem.

Fix: move 1292–1296 unchanged to just after the proof of (a), i.e. after line 1325.

**32. [minor] 1288 and 1296, three radius symbols: $R_j(\Omega)$, $R_{o,E}(\Omega)$, and $R_{E_0}(\Omega')$ (from Lemma 2.1(iii)).**

Problem: The reader must check that $R_{E_0}=R_{0,E_0}$.

Fix: at 1296, replace `with $R_{E_0}$ as in Lemma~\ref{lem:B-lemma2-flats}(iii)` with:

```latex
where $R_{E_0}(\Omega')=R_{0,E_0}(\Omega')$ is as in Lemma~\ref{lem:B-lemma2-flats}(iii)
```

**33. [minor] 1371–1372, "\paragraph{The ball.} $R_j(\ball^d)=1$: …".**

Problem: A free-standing run-in paragraph proving a one-line fact that is used only in Remark 6.2.

Fix: delete the `\paragraph{The ball.}` heading. Begin Remark 6.2 with "For the ball, $R_j(\ball^d)=1$:" followed by the same proof.

**34. [minor] 1398–1406, Remark 6.3 "Ellipsoids".**

Problems:
- The body never says "ellipsoid".
- The reader is not told why relative width $\eps$ matches half-width $\eps$ in the ball.

Fix: replace `If $C=\Phi(\ball^d)$ for an invertible affine map $\Phi$, then` with:

```latex
Let $C=\Phi(\ball^d)$ be an ellipsoid ($\Phi$ invertible affine). As $\ball^d$ has width $2$ in every
direction, a slab of half-width $\eps$ in $\ball^d$ has relative width $\eps$. Then
```

**35. [minor] 1687–1690, "the $m$ charts obtained by $\mathcal S^i$ cover all directions up to sign".**

Problem: "Charts" is not defined as sets, and "obtained by $\mathcal S^i$" is ambiguous about direction.

Fix: replace from `A direction` to `up to sign.` with:

```latex
For $i=0,\dots,m-1$, \emph{chart} $i$ consists of the lines $\R\,\mathcal S^i(x',x_m)$ with
$(x',x_m)\in\R^{m-1}\times\R$, $x_m>0$ and $|x_h|\le x_m$ for $h<m$; the \emph{chart coordinate} of such a
line is $x'/x_m\in[-1,1]^{m-1}$. Here $\mathcal S$ is the cyclic shift of coordinates of $\R^m$. Every line
through $0$ lies in some chart: move a coordinate of largest absolute value to the last place and make it
positive.
```

**36. [cosmetic] 1693, "$\nu=(M^{j+1}-1)/2$".**

Problem: Appendix A uses $\nu$ for an integer $\equiv1\pmod{W_0}$, while here $\nu$ is a half-integer when $M$ is even, and $X$ consists of half-integers.

Fix: add "(a half-integer if $M$ is even)" after the definition, or rename it $\bar\nu$.

**37. [cosmetic] 1731, the heading "*$\sin\phi_*\le\vartheta_M$.*".**

Problem: $\phi_*$ was defined about 1400 lines earlier.

Fix: start the paragraph with "Recall $\phi_*=\max_{v\in\Sph^{m-1}}\min_{T\in\mathcal I}\angle(v,\R w_T)$ from Lemma~\ref{lem:B-lemma2-flats}(iii)."

**38. [cosmetic] 1631–1633, "from $(a^0,b^0)$ to $(a,b)=(a_i,b_i)$ … on which $a^2\ge\min_Qa^2$ and $b^2\ge\min_Qb^2$".**

Problem: Unindexed $a,b$ in the middle of indexed text.

Fix:

```latex
from $(a_i^0,b_i^0)$ to $(a_i,b_i)$, which lies in the projection of $Q$, has length at most
$\sqrt{h_{a_i}^2+h_{b_i}^2}$, and on which $a_i^2\ge\min_Qa_i^2$ and $b_i^2\ge\min_Qb_i^2$.
```

**39. [cosmetic] Letter clashes across this part:**
- $Q$ is an orthogonal matrix at 1292 and 1713, but a box at 1624.
- $T$ is a box side (1501), a triple (1642) and a transversal (1726).
- $j$ is the flat dimension in Sections 6 and D, but the seed index in Appendix A.

Fix: use $Q_0$ (or $U$) for the orthogonal matrix and $\tau$ for the triple in INF. In Appendix A, use $i$ or $q$ for the seed index if convenient.

**40. [cosmetic] 1516–1517 and 1522–1523.**

Problems:
- "Put $t_j=j$" introduces a symbol that is never needed.
- "A prime dividing $a_i$ and $a_j$, $i<j$" reuses $j$, the seed index.

Fix:
- Write "$u_j=(1,j,\dots,j^{d-1})$" and "$(V_J)_{ks}=j_s^{k-1}$", and delete "$t_j=j$ and".
- Replace "$a_i$ and $a_j$, $i<j$, divides $(j-i)W_0$ … divides $j-i\le d-1$" with "$a_k$ and $a_{k'}$, $k<k'$, divides $(k'-k)W_0$ … divides $k'-k\le d-1$".

Also: The appendix titles 1492, 1556 and 1584 read "Proof of Proposition 3.1(b)", "Proof of Lemma 3.3" and "Proof of Theorem 5.8", which are uninformative in a table of contents. Retitle them:
- "Blow-up of seeds: proof of Proposition~\ref{prop:B-blowup}(b)"
- "Random seeds: proof of Lemma~\ref{lem:B-random}"
- "The tetrahedron: proof of Theorem~\ref{thm:tetra}"
