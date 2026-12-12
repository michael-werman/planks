# Referee report R1: abstract and Section 1 (readability)

Source: `P1_intro.txt`; line numbers are those of the LaTeX source (`main_short.tex`). The rendering was checked in `W1_main_short.pdf`, pp. 1-6.

## 1. Overall verdict

The mathematics is sound. I re-derived every inequality in Section 1 and found no error. The reading experience is poor, though. Nearly every paragraph packs three to five claims into one sentence, together with parenthetical proofs and forward references to numbered results, so a non-specialist loses the thread around the "three questions" paragraph and has lost it for good by the Barrier Theorem. The intended story (Bang, then pencils and the zone theorem, then the conjectures, results, barrier and constructions) is present but hidden: the road map points to the wrong sections, the cluster idea is previewed three times, and Section 1.2 states its theorem after the material that depends on it.

**The three changes that would help most:**
1. **Rewrite the road map and fix its pointers** (issue 1). It currently sends the Barrier Theorem to Section 5 and flats to the Main Theorem. Cut the duplicate cluster previews (issue 9), and re-order Section 1.2 so that the Construction Theorem comes first (issue 6).
2. **Turn the overloaded statements into lists and move the proofs out of the introduction.** This covers Barrier Theorem (b) (issue 2), Main Theorem (b) (issue 8), the "By contraposition" paragraph (issue 3) and the Status paragraph (issue 7).
3. **Make Table 1 and the figures self-contained.** In the table, define κ_d, use one normalisation throughout, and fix the dangling `(π+o(1)) d log d` (issue 4). In the figures, fix the "s=" point labels in Figure 2 (issue 5) and remove the Lemma 2.2 parameters from the Figure 1 caption (issue 21).

## 2. Issues (most important first)

**1. [major] Lines 83-91, the road map ("We ask three questions. ... (the conjectures below, the Barrier Theorem, Section~\ref{sec:simplices})? ... (the Main Theorem~(b)--(d), Sections~\ref{sec:upper}, \ref{sec:pd} and~\ref{sec:flats})?")**
- **Problem:** The pointers are wrong.
  - The Barrier Theorem is proved in Section 4.3 (`sec:barrier`), not in Section 5.
  - Main Theorem (d) is in Section 5, which the list omits.
  - Flats (Section 6) are not part of the Main Theorem at all.
- Three questions, each with a parenthetical pointer, plus "answer the second question from above" (which reads like "the question above") and a two-clause "As ..., and ..., this reads as follows; ..." make this the hardest paragraph of the introduction.
- **Fix:** replace lines 83-91 (from "We ask three questions." through "...gives only $d!$ and $1/(d+1)$.") with:
```latex
We ask three questions.
\begin{enumerate}[label=(Q\arabic*)]
  \item How much better than Bang's bound $1/K$ must spanned hyperplanes do?
  \item Which configurations are extremal? In particular, can spanned hyperplanes beat the regular pencil of $K$
    hyperplanes by moving away from the centre?
  \item How do the answers depend on $d$ and $n$: as $n\to\infty$, for simplices ($n=d+1$), and for spanned flats
    of lower dimension?
\end{enumerate}
The Main Theorem~(a) answers (Q1) (Section~\ref{sec:lower}). For (Q2) we state two conjectures, prove the second for
$d\le3$ (Main Theorem~(d), Section~\ref{sec:simplices}), prove both in the limit for near-central configurations
(the Barrier Theorem, Section~\ref{sec:barrier}), and give upper bounds by constructions (Main Theorem~(b),~(c),
Sections~\ref{sec:upper} and~\ref{sec:pd}). Flats are treated in Section~\ref{sec:flats}.

We conjecture that, as $n\to\infty$ and for simplices, spanned hyperplanes do not beat the regular pencil. Since
$n^d\sin(\pi/(2K))\to\frac\pi2\,d!$ as $n\to\infty$, and $K=d+1$ for simplices, the conjectures read as follows.
(Bang's bound gives only $d!$ and $1/(d+1)$, respectively.)
```

**2. [major] Lines 167-171, Barrier Theorem (b) ("such that one of the following holds: at most $o(n_i^{d/2})$ ..., or at most $o(\sqrt{n_i})$ ..., or all their spanned hyperplanes pass within $\delta_i$ ...")**
- **Problem:** "One of the following holds" is followed by prose that joins three hypotheses with "or". Two of them share the subject "are farther than δ", and the third brings in a second parameter δ_i. Readers cannot tell where one hypothesis ends and the next begins.
- **Fix:** replace the whole `\item` on lines 167-171 with:
```latex
  \item Let $n_i\to\infty$ and $0\le\delta<1$, and let $P_i\subset\ball^d$ be $n_i$-point sets satisfying one of:
    \begin{enumerate}[label=(\roman*)]
      \item at most $o(n_i^{d/2})$ of their spanned hyperplanes are farther than $\delta$ from the centre;
      \item at most $o(\sqrt{n_i})$ of their points are farther than $\delta$ from the centre;
      \item all their spanned hyperplanes pass within $\delta_i$ of the centre, where $\limsup_i\delta_i\le\delta$.
    \end{enumerate}
    Then $\liminf_in_i^d\rho(P_i)\ge\frac\pi2\sqrt{1-\delta^2}\,d!$. In particular,
    $\liminf_in_i^d\rho(P_i)\ge\frac\pi2\,d!$ if, for every $\delta\in(0,1)$, one of (i)--(iii) holds.
```
  The proof at source line 856 can then say "Recall hypotheses (i)-(iii)".

**3. [major] Lines 178-183 ("By contraposition, for every $\eps_0>0$ there is $\eta_0$ ... with $n\pi^2\le24n^2\le24\binom nd^2$), and~(b) for $n\ge n_0(d,\eps_0)$, where (after decreasing $\eta_0$ if necessary) there are even at least $cn^{d/2}$ such hyperplanes, with $c=c(d,\eps_0)>0$.")**
- **Problem:** This is a new quantified statement with its proof inline: a Taylor bound, three inequalities, a split into bounded and large n, and a nested parenthesis. It is stated nowhere else, since Corollary 4.9 is different. It is also not a plain contraposition, because bounded n needs a separate compactness step.
- **Fix:**
  - Move the two sentences "By contraposition, ... with $c=c(d,\eps_0)>0$." verbatim into a new Remark after Corollary~\ref{cor:barrier}, with "By contraposition" changed to "From the Barrier Theorem".
  - In the introduction, replace "By contraposition, for every ... $c=c(d,\eps_0)>0$." with:
```latex
So to beat either conjecture by a fixed amount, some spanned hyperplane must stay a fixed distance away from the centre,
and for large $n$ at least $c\,n^{d/2}$ of them must (Remark~\ref{rem:contra}, Section~\ref{sec:barrier}).
```

**4. [major] Table 1, lines 207-224**
- **Problem (a), κ_d undefined:** κ_d appears in row 2 but is never defined; the caption says only "with κ_d as there".
- **Problem (b), mixed normalisations:** row 1 is n²λ_2, row 2 is n^dλ_d/d!, and the simplex rows are unnormalised. The caption has to explain "times 2!", and the reader has to rescale to compare rows 1 and 2.
- **Problem (c), dangling bound:** the second line of the row 2 upper bound, `(π+o(1)) d log d`, has no relation symbol. It reads as if it continued the chain `... ≤ π(d+1)^{d-1}/(2d!)`, which would be false for large d.
- **Fix:**
  - Row 1: `$n^2\lambda_2(n)$, $n\to\infty$ & $2\kappa_2\approx2.056$ \ ($2$) & $\frac{9\pi}7\approx4.04$ & $\ge\pi$\\` -> `$n^2\lambda_2(n)/2!$, $n\to\infty$ & $\kappa_2\approx1.028$ \ ($1$) & $\frac{9\pi}{14}\approx2.02$ & $\ge\frac\pi2$\\`
  - Row 2, upper bound: `\\ $(\pi+o(1))\,d\log d$\end{tabular}` -> `,\\ $\frac\pi{2\sigma_d\,d!}\le(\pi+o(1))\,d\log d$\end{tabular}`
  - Caption: "Row~1 is the case $d=2$ of row~2, times $2!$, with $\sigma_2\ge7/18$ (Lemma~\ref{lem:B-seed}); the large-$n$ lower bounds in rows~1 and~2 are Corollary~\ref{cor:bang-large-n}, with $\kappa_d$ as there, and that in row~3 is the Barrier Theorem~(b); and ``$(\pi+o(1))\,d\log d$'' is as $d\to\infty$." ->
```latex
Row~1 is the case $d=2$ of row~2, with $\sigma_2\ge7/18$ (Lemma~\ref{lem:B-seed}). The large-$n$ lower bounds in
rows~1 and~2 are Corollary~\ref{cor:bang-large-n}; $\kappa_d>1$ is the positive root of
$\kappa-1/\kappa=\frac{d-1}{6(2d-1)}$. The lower bound in row~3 is the Barrier Theorem~(b). The bound
$(\pi+o(1))\,d\log d$ is as $d\to\infty$.
```
  - The new caption text drops nothing: κ_2 = (1+√1297)/36 ≈ 1.0282, and the limit (1+√577)/24 agrees with Corollary 4.7.

**5. [major] Figure 2 (`figures/fig3_sums.pdf`), left panel: the points are labelled "s=0", "s=1", "s=2", "s=4"**
- **Problem:** The caption calls these values b_k, and s is the cluster scale parameter in Figure 1, Lemma 2.2 and the Table 1 caption. A reader who reads "s=2" as a scale gets lost.
- **Fix:**
  - Relabel the points "b=0", "b=1", "b=2", "b=4" in the figure script.
  - In the caption (line 129), change "the chord through $b$ and $b'$" -> "the chord through the points labelled $b$ and $b'$".

**6. [major] Section 1.2, lines 244-265: order of material**
- **Problem:** The seeds paragraph (lines 244-249) and the open question (lines 249-250, "We do not know whether other angles ... below $\pi/p_d(n)$") come *before* the Construction Theorem that links p_d(n) to λ_d(n). The λ_2(5) example then refers back to "the question above" across the theorem.
- **Fix:** re-order Section 1.2 as follows, with no text added beyond what is shown.
  1. The cluster paragraph, lines 229-241.
  2. "The following theorem is proved in Section~\ref{sec:hyperplanes}." followed by the Construction Theorem. Delete line 257.
  3. The seeds paragraph, lines 244-249, ending at "$\lim_nn^d\lambda_d(n)=\frac\pi2\,d!$."
  4. The λ_2(5) paragraph.
  5. The open question, reworded as:
```latex
We do not know whether, for some $n>d$, distinct angles whose $d$-sums are not equally spaced can give a largest
gap $G<\pi/p_d(n)$; the five points above are not on a circle, so they do not answer this.
```
     This replaces the final parenthesis on line 265.

**7. [major] Lines 185-196, "Status, flats and other bodies"**
- **Problem:** One paragraph mixes four topics: the open status of Conjecture 1, non-unique extremal triangles, the status for d≥4, and flats in general bodies.
- It also points to "the weaker form of Table 1" instead of stating the bound.
- It uses an undefined factor R_{d-1}(Ω) "defined in Section 6".
- It forward-references the Construction Theorem, which is not stated until Section 1.2.
- **Fix:** replace lines 185-196 with:
```latex
\paragraph{Status.} Conjecture~\ref{conj:asymp} is open even for $d=2$ ($\liminf_nn^2\lambda_2(n)\ge\pi$): we do
not know whether spanned hyperplanes far from the centre help for large $n$. For $d\ge4$, the lower bound of
Conjecture~\ref{conj:simplex} holds in the limit for near-central sequences of simplices (the Barrier Theorem~(a)) and
near the extremal pencil (Proposition~\ref{prop:window}); in general we know only
$\lambda_d(d+1)\ge\frac{46}{45}\cdot\frac1{d+1}$ (Main Theorem~(a)). Extremal configurations are not unique: for $d=2$,
$\rho=\frac12$ is reached by near-central triangles and by tiny triangles at a boundary point, both in the limit
(Corollary~\ref{cor:simplex}, Remark~\ref{rem:boundary}), and by the inscribed equilateral triangle.

\paragraph{Flats and other bodies.} Let $\Omega\subset\R^d$ be compact with nonempty interior and $1\le j\le d-1$.
The least covering radius in $\Omega$ of the $j$-flats through affinely independent $(j+1)$-subsets of $n$ points of
$\Omega$ has order $n^{-(j+1)/(d-j)}$ (Theorem~\ref{thm:flats}). For $j=d-1$, the upper bound
$\sin(\pi/(2p_d(n)))$ of the Construction Theorem below carries over to $\Omega$ up to a factor depending on $\Omega$,
and Bang's bound carries over to convex $\Omega$ (Section~\ref{sec:flats}; explicit constants for the ball
in~\eqref{eq:flats-bounds}, for ellipsoids in Remark~\ref{rem:ellipsoid}).
```
  - The new text also defines "spanned j-flat", which Section 1 never did (compare source line 1282).

**8. [major] Lines 142-143, Main Theorem (b)**
- **Problem:** One item packs the theorem, three further bounds and a parenthetical proof ("(as $p_d(d+1)=d+1$)").
- **Fix:**
  - Replace "$\limsup_{n\to\infty}n^d\lambda_d(n)\le\pi/(2\sigma_d)$, where $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$ (as $p_d(d+1)=d+1$),\n    $\pi/(2\sigma_2)\le9\pi/7$," with "$\limsup_{n\to\infty}n^d\lambda_d(n)\le\pi/(2\sigma_d)$. Moreover, $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$, $\pi/(2\sigma_2)\le9\pi/7$,".
  - On line 151, change "Part~(b) is proved at the end of Section~\ref{sec:pd};" to "Part~(b) is proved at the end of Section~\ref{sec:pd} (the bound $\frac\pi2(d+1)^{d-1}$ holds as $p_d(d+1)=d+1$);".

**9. [major] Lines 88-89, 108-110 and 229-237: the cluster idea is previewed three times**
- **Problem:** The three places are "points clustered near a flat give nearly a pencil, and additive bases spread its directions evenly", "Our constructions put the points near a $(d-2)$-flat ... a covering problem in $\Z_N$", and Section 1.2 itself. Each partial preview adds forward references without adding understanding.
- **Fix:**
  - The rewrite in issue 1 deletes the line 88-89 sentence.
  - Replace lines 108-110 ("Our constructions put ... (Section~\ref{sec:intro-upper}). For $n>d$, let") with:
```latex
The upper bounds come from point sets whose spanned hyperplanes nearly form a pencil with normal directions given
by sums of $d$ out of $n$ chosen angles (Section~\ref{sec:intro-upper}); spreading these sums evenly is a covering
problem in $\Z_N$. For $n>d$, let
```
  - Move the references to Figures 1 and 2 into Section 1.2, where the figures are explained.

**10. [minor] Line 81, the subsection title "Pencils, two conjectures, and results"**
- **Problem:** Pencils are introduced *before* this subsection (lines 71-79), so the title misdescribes its content.
- **Fix:** `\subsection{Pencils, two conjectures, and results}` -> `\subsection{Two conjectures and the results}`

**11. [major] Lines 314-327, Contributions**
- **Problem:** Two sentences of four and five lines each, with nested parentheses.
- "Apart from what [FM] may contain, ... for $d\ge3$" is ambiguous: does "for d≥3" qualify only the Main Theorem, or the Construction Theorem and Lemma 2.2 as well? And why is the [FM] hedge needed at all for d≥3, when [FM] is about lines?
- "exists and is positive": positivity is immediate from p_d(d+1)=d+1, so it is not a contribution.
- The status of the full (non-cluster) λ_2(3)=1/2 (Proposition 5.2) is not stated anywhere.
- **Fix:** replace lines 314-324 (up to "answer~\cite[Problem~B.16]{Bajnok})."), adjusting the fourth item if my reading of the d≥3 qualifier is wrong:
```latex
\paragraph{Contributions.} To our knowledge the following are new:
\begin{itemize}
  \item the improvement of Bang's bound (Main Theorem~(a), i.e.\ Proposition~\ref{prop:alld}, and
    Corollary~\ref{cor:bang-large-n});
  \item the value of $\lambda_3(4)$ (Theorem~\ref{thm:tetra}) and the bound near the extremal pencil
    (Proposition~\ref{prop:window});
  \item the order of magnitude for flats (Theorem~\ref{thm:flats});
  \item for $d\ge3$, the moment-curve construction for hyperplanes (Lemma~\ref{lem:B-moment}), the Construction
    Theorem and the Main Theorem~(b) and~(c) (for $d=2$ they may be in~\cite{FM});
  \item for restricted additive bases, the existence of the limiting density $\sigma_d$, by the blow-up of seeds
    (Proposition~\ref{prop:B-blowup}(b); we found no analogue for $\Z_N$ with distinct summands);
  \item the bound $|A|^d/(d!\,N)\le(2+o(1))\,d\log d$ from random seeds and the blow-up (Lemma~\ref{lem:B-random},
    Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)), the first bound of polynomial order in $d$ that we
    know of. It holds only for $N=p_d(n)$, for all large $n$, and as $d\to\infty$, so it does not
    answer~\cite[Problem~B.16]{Bajnok}.
\end{itemize}
```
  - Add one clause on whether Proposition~\ref{prop:three} (λ_2(3)=1/2 over all triangles) is new.

**12. [minor] Lines 23-35, Abstract**
- (a) "with $\lambda_d(n)$ the infimum of the half-width needed": the infimum over what?
- (b) "for all $n>d\ge2$, so for $n>d$ Bang's bound is never sharp" repeats "n>d".
- (c) The zone theorem is named without its authors, although GKP are named two lines later.
- (d) "the optimal order of magnitude for spanned lower-dimensional flats and for other bodies": the order of magnitude of what?
- **Fix:**
  - (a) "points of $\ball^d$, with $\lambda_d(n)$ the infimum of the half-width needed." -> "points of $\ball^d$; $\lambda_d(n)$ is the infimum, over all $n$-point sets, of the half-width needed."
  - (b) "so for $n>d$ Bang's bound is never sharp" -> "so Bang's bound is never sharp"
  - (c) "whose optimum is given by the zone theorem." -> "whose optimum is given by the zone theorem of Jiang and Polyanskii."
  - (d) "We also determine the optimal order of magnitude for spanned lower-dimensional flats and for other bodies." -> "We also determine the order of magnitude of the least covering radius by spanned $j$-flats, $1\le j\le d-1$, in any compact body with nonempty interior."
  - Also "makes the limiting directions of the spanned hyperplanes prescribed sums of angles" -> "makes the limiting normal directions of the spanned hyperplanes prescribed sums of angles".

**13. [minor] Lines 45-47 ("to the nearest hyperplane through $d$ of them be? This is a plank problem (a \emph{plank}, ... half their distance) with each plank centred on a hyperplane through $d$ of the points.")**
- **Problem:** "Through d of them" is wrong for dependent d-subsets: infinitely many hyperplanes pass through those, so the question as posed has answer 0 whenever d≥3 and three points are collinear. A definition is also parenthesised in the middle of a sentence.
- **Fix:**
```latex
Choose $n$ points in the unit ball $\ball^d$. How small can the largest distance from a point of the ball to the
nearest hyperplane spanned by $d$ of them be? A \emph{plank}, or \emph{slab}, is the closed region between two parallel
hyperplanes; its \emph{half-width} is half their distance. So this is a plank problem in which each plank is centred on
a hyperplane spanned by $d$ of the points.
```

**14. [minor] Lines 51-56, the covering radius ("The \emph{covering radius in} a compact $\Omega$ of affine subspaces $H_1,\dots,H_k$ is ...; for $\Omega=\ball^d$ it is their \emph{covering radius}. For $P\subset\ball^d$ let [display]")**
- **Problem:** "In a compact Ω" splits "radius ... of". The Ω-version is used only in the Status paragraph and Section 6. ρ(P) is then defined from scratch, although it is just the covering radius of H_P.
- **Fix:**
```latex
For affine subspaces $H_1,\dots,H_k$ and compact $\Omega\subset\R^d$, the \emph{covering radius} of
$H_1,\dots,H_k$ \emph{in} $\Omega$ is $\max_{x\in\Omega}\min_i\dist(x,H_i)$; for $\Omega=\ball^d$ we call it simply
their \emph{covering radius}. For $P\subset\ball^d$, let $\rho(P)$ be the covering radius of $\mathcal H_P$ (the
\emph{spanned hyperplanes}),
```
  The display follows unchanged. Also consider moving "the other $d$-subsets are \emph{dependent}" to Section 4.2, where the term is first used (source line 626).

**15. [minor] Lines 61-64 ("Planks covering a disc have total width at least its diameter (Tarski ..., with Moese's proof ...), and planks covering a convex body at least its minimal width, the least distance between two parallel supporting hyperplanes, $2$ for $\ball^d$ (Bang ...); see ... and the survey ...")**
- **Problem:** One sentence holds two theorems, a definition, an evaluation and four citations.
- **Fix:**
```latex
Planks covering a disc have total width at least its diameter (Tarski~\cite[Theorem~A]{Tarski}, with Moese's
proof~\cite{Moese}). Bang~\cite{Bang50,Bang} extended this to convex bodies: planks covering a convex body have total
width at least its minimal width, the least distance between two parallel supporting hyperplanes, which is $2$ for
$\ball^d$. See~\cite{Ball} for relative widths in symmetric bodies, and the survey~\cite{Verreault}.
```

**16. [minor] Lines 65-67 ("As at most $K$ hyperplanes are spanned, $K\lambda_d(n)\ge1$ (\emph{Bang's bound}); as $K\sim n^d/d!$ for fixed $d$, we normalise by $n^d$, and Bang's bound gives $n^d\lambda_d(n)\ge d!$.")**
- **Problem:** Two "as" clauses in one sentence. The second inequality also needs K ≤ n^d/d!, not just K ∼ n^d/d!.
- **Fix:**
```latex
As at most $K$ hyperplanes are spanned, $K\lambda_d(n)\ge1$; we call this \emph{Bang's bound}. Since
$K\le n^d/d!$, with $K\sim n^d/d!$ for fixed $d$, we normalise by $n^d$; Bang's bound then gives
$n^d\lambda_d(n)\ge d!$.
```

**17. [minor] Lines 69-71 ("Spanned hyperplanes are all parallel only if the points lie in a hyperplane: replacing ...")**
- **Problem:** If the points lie in a hyperplane, there is exactly one spanned hyperplane, so "all parallel" is vacuous there. Stated positively, the sentence is easier to follow.
- **Fix:** "Spanned hyperplanes are all parallel only if the points lie in a hyperplane:" -> "Unless the points lie in a hyperplane, some two spanned hyperplanes meet:"

**18. [minor] Lines 71-77, pencils and central hyperplanes**
- **Problem:** "Central" is defined after "pencil", even though the pencil definition already uses "through the centre". "Total width at least π" should say *angular* width, since the zone's width was just given as an angle. For d=2 a "(d−2)-flat through the centre" is the centre itself, which a non-specialist will not see at once.
- **Fix:**
  - Move the sentence "A hyperplane, or a slab, is \emph{central} if it, or its middle hyperplane, passes through the centre." to just before "The natural alternative".
  - Change "hyperplanes through a common $(d-2)$-flat through the centre." to "central hyperplanes through a common $(d-2)$-flat (for $d=2$, lines through the centre)."
  - Change "Zones covering the sphere have total width at least $\pi$" to "Zones covering the sphere have total angular width at least $\pi$".

**19. [minor] K versus binomial(n,d) (lines 59, 91, 103, 166, 181, 233)**
- **Problem:** K is defined on line 59, but the prose alternates between K and `\binom nd`, sometimes within one sentence (line 91: "$n^d\sin(\pi/(2\binom nd))$ ... and $K=d+1$").
- **Fix:** Use K in running prose (lines 91, 103, 233) and `\binom nd` only in the displayed statements (theorems and conjectures). Issue 1 already applies this to line 91.

**20. [minor] Lines 101-106 ("We call the regular pencil of $d+1$ hyperplanes the \emph{extremal pencil} (extremal, as a limit of simplices, for $d=2,3$, and conjecturally for all $d$). Why only ...? ... For $d\ge3$ the inscribed regular simplex, extremal for $d=2$, is not extremal: ...")**
- **Problem:**
  - The name is justified by results not yet stated, and the term is not needed until line 191.
  - The regular-simplex remark answers a different question from "Why only n→∞ and n=d+1?", yet it sits in the same paragraph without a topic sentence.
  - "(Corollary~\ref{cor:simplex})" refers to a result the reader will meet only as Main Theorem (c).
- **Fix:**
  - Move the "extremal pencil" sentence to the Status paragraph, before "near the extremal pencil".
  - Start a new paragraph: "For $d\ge3$ the inscribed regular simplex" -> "\par One might guess that the inscribed regular simplex is extremal. This holds for $d=2$ but fails for $d\ge3$:". Then continue with "the antipode of a vertex is at distance $1-1/d\ge2/d$ from the hyperplane of the opposite facet and $2/d$ from the others".
  - Change "(Corollary~\ref{cor:simplex})" to "(Main Theorem~(c) below)".

**21. [minor] Figure 1 caption, lines 118-123 ("Corollary~\ref{cor:simplex} for $d=3$: Lemma~\ref{lem:B-moment} with $\theta_k=(k-\frac12)\pi/4$ and $\eta=\frac14$. ... $\lim_{s\to0}\rho(P_s)$")**
- **Problem:** On page 3 the reader knows none of Lemma 2.2, η, s or P_s.
- **Fix:** replace the first sentence with:
```latex
Four points $P_s$ in $\ball^3$, at scale $s$, near a line $E$ through the centre (the construction of
Lemma~\ref{lem:B-moment} with $\theta_k=(k-\frac12)\pi/4$; the parameter $\eta=\frac14$).
```
  Keep the rest of the caption.

**22. [minor] Lines 150-157, the commentary after the Main Theorem**
- **Problem:** The commentary runs (a), (b), (c), (d), Table, and then returns to (a) ("Even $K\lambda_d(n)>1$ is not automatic"). In "(d) is ... in Section~\ref{sec:simplices} (proof in Appendix~\ref{app:tetra})", it is unclear which proof sits in the appendix.
- **Fix:**
  - Move lines 155-157 ("Even $K\lambda_d(n)>1$ ... (Remark~\ref{rem:square}).") to directly after "Corollary~\ref{cor:bang-large-n} improves it.".
  - Change "and (d) is Proposition~\ref{prop:three} and Theorem~\ref{thm:tetra} (computer-assisted), in Section~\ref{sec:simplices} (proof in Appendix~\ref{app:tetra})." to "and (d) is Proposition~\ref{prop:three} and the computer-assisted Theorem~\ref{thm:tetra}, in Section~\ref{sec:simplices}; the computation for Theorem~\ref{thm:tetra} is in Appendix~\ref{app:tetra}."

**23. [minor] Lines 159-160 ("The conjectured bounds hold for \emph{near-central} sequences of point sets, whose spanned hyperplanes all tend to the centre.")**
- **Problem:** The non-restrictive "whose" makes the definition read as a claim about all point sets. Nothing says why this is a "barrier", or a barrier to what.
- **Fix:**
```latex
A sequence of point sets is \emph{near-central} if all its spanned hyperplanes tend to the centre. The conjectured
bounds hold for near-central sequences. This is a barrier for constructions: the clusters of
Section~\ref{sec:intro-upper} are near-central, so they cannot disprove the conjectures.
```

**24. [minor] Lines 175-178 ("Part~(a) follows from the zone theorem by compactness; we derive both parts from ... So near-central configurations cannot beat either conjectured bound in the limit (for $(d+1)$-point configurations, and as $n\to\infty$, respectively).")**
- **Problem:** "Part (a) follows from X; we derive both parts from Y" reads as a contradiction. "Either conjectured bound ... respectively" lists the cases in the reverse order of Conjectures 1 and 2.
- **Fix:**
  - "Part~(a) follows from" -> "Part~(a) also follows from"
  - "(for $(d+1)$-point configurations, and as $n\to\infty$, respectively)" -> "(as $n\to\infty$, and for $(d+1)$-point configurations, respectively)"

**25. [minor] Lines 229-231, the definition of a cluster ("Suppose the points lie close to a $(d-2)$-flat $E$ through the centre, at a distance small compared with the spacing of their orthogonal projections onto $E$ (which are in general position in $E$), or, for $d=2$, simply near the centre. We call such point sets \emph{clusters} near $E$")**
- **Problem:** A definition is buried in a supposition with a parenthesis and a d=2 exception.
- **Fix:**
```latex
Let $E$ be a $(d-2)$-flat through the centre. A \emph{cluster} near $E$ is a point set whose orthogonal projections
onto $E$ are in general position in $E$, and whose distances from $E$ are small compared with the spacing of these
projections (Figure~\ref{fig:d3}). For $d=2$, $E$ is the centre and a cluster is simply a set of points near the
centre.
```

**26. [minor] Lines 235-241 and the Figure 2 caption: "direction" versus "normal direction", and which circle**
- **Problem:**
  - The construction is stated through the *normal* direction π/2 − Σθ_k. The chord rule and the Figure 2 caption use the *direction* (α+β)/2 + π/2 of the line. The reader has to reconcile the shift by π/2 and the sign alone.
  - "Our construction" does not name Lemma 2.2.
  - Figure 2 shows a circle *about* the centre, while Lemma 2.2 uses a circle *through* the centre (line 240). Nothing tells the reader that the figure is not the lemma's configuration.
- **Fix:**
  - "Our construction makes" -> "Our construction (Lemma~\ref{lem:B-moment}) makes"
  - In the Figure 2 caption, after "on a circle about the centre", add "(the chord rule holds on any circle; Lemma~\ref{lem:B-moment} uses a circle through the centre)".

**27. [minor] Line 257, "It is proved in Section~\ref{sec:hyperplanes}."**
- **Problem:** This sentence stands alone as an orphan paragraph after the theorem.
- **Fix:** Delete it and put "The following is proved in Section~\ref{sec:hyperplanes}." before `\begin{thmK}` (see issue 6).

**28. [minor] Lines 261-265, the λ_2(5) example ("has covering radius at most $0.1705$, checked in exact rational arithmetic (\href{...}{\nolinkurl{certificates/...}})")**
- **Problem:** "Covering radius" of a point set is not defined; the defined quantity is ρ(P). Because of `hidelinks`, the printed text shows only a relative path, with no repository, so a reader of the PDF or a print copy cannot find the certificate.
- **Fix:**
  - "has covering radius at most $0.1705$" -> "has $\rho\le0.1705$"
  - Print the repository URL and commit, for example in a footnote or the data-availability statement, in addition to the relative path.

**29. [minor] Lines 274-286, the Frankl-Maehara paragraph**
- **Problem:**
  - It has no paragraph heading, unlike the other related-work paragraphs.
  - "The review states ... and states a conjecture" repeats "states".
  - "The cluster value sin(π/12) for n=4" uses an undefined phrase.
  - The final sentence restates the values just quoted.
- **Fix:**
  - Add `\paragraph{Frankl and Maehara.}` before line 274.
  - "and bounds for $\rho^{\mathrm{FM}}_2(n)$, and states a conjecture" -> "and bounds for $\rho^{\mathrm{FM}}_2(n)$, and a conjecture"
  - "We could not obtain~\cite{FM}, but attribute to it the cluster case of $\lambda_2(3)=\frac12$ and the cluster value $\sin(\pi/12)$ for $n=4$, which appear to be in it, and possibly the planar bound" -> "We could not obtain~\cite{FM}; we credit to it the values of $\rho^{\mathrm{FM}}_2(3)$ and $\rho^{\mathrm{FM}}_2(4)$ above, and possibly the planar bound"

**30. [minor] Lines 274, 293 and 306: "According to its zbMATH review" appears three times**
- **Problem:** The repetition is distracting. At line 293 its scope is also unclear: does it cover Bakaev-Yehudayoff as well as Hunter?
- **Fix:** Give a single footnote at the first occurrence: "For~\cite{FM}, \cite{Hunter} and~\cite{Jia} we rely on their zbMATH reviews." Then delete the other two occurrences, and say which applies to Bakaev-Yehudayoff.

**31. [minor] Lines 300-307, "Additive bases and covering codes"**
- **Problem:**
  - "Cover an interval $[0,n]$" reuses n, which means the number of points everywhere else.
  - The quantity |A|^d/(d!N) appears without motivation.
  - "For the bases $A$ of order $d$ of $\Z_N$ that we found in the literature, the known bounds" is convoluted.
- **Fix:**
  - "$[0,n]$" -> "$[0,m]$"
  - Replace "For the bases $A$ of order $d$ of $\Z_N$ that we found in the literature, the known bounds on $|A|^d/(d!\,N)$ are exponential in $d$:" with:
```latex
For an additive basis $A$ of order $d$ of $\Z_N$, the relevant quantity is $|A|^d/(d!\,N)$ (for $|A|=n$ and
$N=p_d(n)$ it tends to the factor $1/(\sigma_d\,d!)$ in the Main Theorem~(b)); the bounds on it that we found in the
literature are exponential in $d$:
```

**32. [minor] Line 298 ("Theorem~\ref{thm:flats}(a) is the elementary volume form of such bounds.")**
- **Problem:** "Volume form" is a technical term with a different meaning in geometry.
- **Fix:** -> "Theorem~\ref{thm:flats}(a) is an elementary volume bound of this kind."

**33. [cosmetic] Lines 241-242 ("For parallel chords and equal sums of angles on conics, see~\cite[Proposition~2.2]{Pilatte}.")**
- **Problem:** This is a related-work aside that interrupts the explanation of the construction.
- **Fix:** Move it to the end of the "Planks and directions" paragraph.

**34. [cosmetic, but must be done before submission] Lines 268-270, 287-288 and 309: author TODO comments**
- **Problem:** The source contains comments such as "% TODO (author): Theorem A of the long version ... whether to tell the editor", "obtain [FM] ...", and "% TODO verify ref: ... the parity-check analogy is ours". The one on line 309 sits mid-sentence. Journals and arXiv expose the source.
- **Fix:** Resolve the comments and delete them.

**35. [cosmetic] `macros.tex`, lines 15-17**
- **Problem:** The comment "Named main results (Theorems A and B)" and the environments `thmA` and `thmB` are stale: they are unused, and the paper now uses `thmM`, `thmNC` and `thmK`, which are defined in `main_short.tex`.
- **Fix:** Delete lines 15-17 of `macros.tex`.

**36. [cosmetic] Throughout: "the Main Theorem~(a)", "the Barrier Theorem~(b)"**
- **Problem:** With an article, the reference reads as "the [Main Theorem (a)]".
- **Fix:** Use "Main Theorem~(a)" without the article, or "part~(a) of the Main Theorem", consistently. This affects lines 83, 87, 190, 247 and 296-319.

**37. [cosmetic] Hyphenation and wording**
- **Fix:**
  - Line 302: "non-negative" -> "nonnegative", to match "nonempty" on line 192.
  - Line 105: "from the opposite facet hyperplane" -> "from the hyperplane of the opposite facet", if issue 20 is not adopted.
  - Line 65: "with equality for parallel, equally spaced slabs" -> "and $\eps=1/k$ suffices for $k$ parallel, equally spaced slabs". "Equality" has no antecedent inequality in that clause.

**38. [cosmetic] Line 183, "where (after decreasing $\eta_0$ if necessary) there are even at least"**
- **Problem:** If issue 3 is not adopted, this nested parenthesis inside a parenthetical proof is the densest point of the introduction.
- **Fix:** At minimum, split the sentence at "and~(b) for": "... $24\binom nd^2$). In the second case, for $n\ge n_0(d,\eps_0)$, (b) gives even at least $cn^{d/2}$ such hyperplanes, with $c=c(d,\eps_0)>0$, after decreasing $\eta_0$ if necessary."

## Mathematical checks (no errors found)

- **Section 1 bounds:**
  - Bang normalisation, using K ≤ n^d/d!.
  - Zone bound sin(π/(2k)).
  - Regular-simplex distances: 1−1/d and 2/d, so ρ ≥ 2/d > π/(2(d+1)).
  - p_d(d+1) = d+1, which gives π/(2σ_d) ≤ (π/2)(d+1)^{d−1}.
  - σ_2 ≥ 7/18, which gives 9π/7.
  - (π+o(1)) d! d log d is consistent with the abstract's factor (2+o(1)) d log d.
- **The inequality chain at line 182:** n^d ≥ (n/(n−1)) d! K, and nπ² ≤ 24K² implies n^d sin(π/(2K)) ≥ (π/2) d!.
- **Concrete examples:** the pair sums in Figure 2 ({0,1,2,4} mod 6) and in the λ_2(5) example ({0,1,2,4,7} mod 9); sin(π/18) ≈ 0.1736; the Figure 1 angles (3-sums ≡ −θ_k mod π, with gaps π/4).
- **Table 1 values:** κ_2 = (1+√1297)/36 ≈ 1.028, and its limit (1+√577)/24 ≈ 1.043.
- **Frankl-Maehara:** the supremum is the covering radius of the central lines.

The only content problems are the wrong section pointers on lines 86-88 (issue 1), the mislabelled points in Figure 2 (issue 5), and the imprecise "hyperplane through d of them" on lines 45-47 (issue 13).
