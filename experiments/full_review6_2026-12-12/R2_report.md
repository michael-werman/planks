# Referee report R2: Sections 2 (geometric constructions) and 3 (additive bases)

Scope: source lines 328-585 of `P2_constructions_additive.txt`. Section 1 was read for context only. Line numbers below are source line numbers.

## 1. Overall verdict

The mathematics in these two sections is sound. I found no errors. I checked the $\Z_{56}$ table in Lemma 3.2 by exact integer computation: all 56 residues are covered, the 36 table entries are correct and distinct, and the 20 "$0+b$, $1+b$" residues are disjoint from them.

Readability is well below the standard of the results. The non-specialist reader gets lost in three places:

- **Lemma 2.1.** Its terms (base points, lifts, affine dependency, $L_w$, $\phi_*$, $R_{E_0}$) are defined in passing, after they are used, or only in surrounding prose. Item (iii) packs a whole second set-up into one sentence.
- **The opening of Section 2.2.** It states the moment-curve recipe, including $x_k=-\cot\theta_k$, before the idea behind it. The idea is that arguments add under multiplication and that partial fractions turn the affine dependency into a product. It only becomes visible after the displayed identity.
- **Section 3.** It starts with no recalled definitions (they are in Section 1.2, about five pages earlier) and no statement of what each result is for. The three hypotheses of Lemma 3.3 are then referred to by ordinal throughout.

The three changes that would help a reader most:

1. **Rewrite the first paragraph of Section 2.2** (issue 1) so that the mechanism comes before the formulas.
2. **Restructure the statements of Lemma 2.1 and Lemma 2.2** (issues 2-4): define the terms inside Lemma 2.1, display $\phi_*$ and $R_{E_0}$, and itemise the conclusions of Lemma 2.2.
3. **Give Section 3 a real opening** (issue 5) that recalls $p_d$, $\sigma_d$ and seeds and gives the role of each result. Label the hypotheses of Lemma 3.3 (H1)-(H3) (issue 7), and move the Remark after the proof of the Main Theorem (b) (issue 8).

## 2. Issues

### 1. [major] Section 2.2 introduces the construction before the idea behind it
- **Location:** lines 397-409, "To prescribe the directions of all the $w_F$ at once, we put the base points at $\eta(x_k,\dots,x_k^{d-2})$ … with $x_k=-\cot\theta_k$ …".
- **Problem:** $x_k=-\cot\theta_k$ and the lifts $1/(\mathrm i-x_k)$ are imposed without motivation. The underlying reason is never said in words: in $\mathbb C$, arguments add under multiplication, and partial fractions make $w_F$ a product. The reader can only reconstruct it after (2.1).
- **Fix:** replace lines 397-409 (from "By Lemma~\ref{lem:B-lemma2-flats}, the limiting hyperplane" to "spread evenly mod $\pi$.") by:

```latex
By Lemma~\ref{lem:B-lemma2-flats}, the limiting hyperplane of a $d$-subset $F$ of a cluster is determined by the
direction of one vector $w_F=\sum_{k\in F}c^F_ka_k\in\R^2$: the affine dependency $c^F$ of the base points of $F$,
applied to their lifts $a_k$. We want this direction to be a prescribed sum of angles, $-\sum_{k\in F}\theta_k$ mod
$\pi$, for all $\binom nd$ subsets $F$ at once. The idea is to identify $\R^2$ with $\mathbb C$, where arguments add
under multiplication, and to make each $w_F$ a product; partial fractions do this. If the base points lie on a scaled
moment curve, at $\eta(x_k,\dots,x_k^{d-2})$ with distinct reals $x_k$, then the affine dependencies of the base points
of $F$ are spanned by the divided-difference weights $c^F_k=1/\prod_{l\in F,\,l\ne k}(x_k-x_l)$ (see the proof of
Lemma~\ref{lem:B-moment}), and these are the coefficients of the partial-fraction expansion
$1/\prod_{k\in F}(z-x_k)=\sum_{k\in F}c^F_k/(z-x_k)$. Taking as lifts the values $a_k=1/(\mathrm i-x_k)$ at
$z=\mathrm i$ therefore makes $w_F$ a product, and choosing $x_k=-\cot\theta_k$, so that
$\mathrm i-x_k=\mathrm i+\cot\theta_k=e^{\mathrm i\theta_k}/\sin\theta_k$, gives
\begin{equation}\label{eq:pf}
  w_F=\sum_{k\in F}\frac{c^F_k}{\mathrm i-x_k}=\frac1{\prod_{k\in F}(\mathrm i-x_k)}
  =\Bigl(\prod_{k\in F}\sin\theta_k\Bigr)\,e^{-\mathrm i\sum_{k\in F}\theta_k}\qquad(0<\theta_k<\pi).
\end{equation}
So the direction of $w_F$ is $-\sum_{k\in F}\theta_k$ mod $\pi$, and good constructions come from angles whose
$d$-sums are spread evenly mod $\pi$. For $d=2$, \eqref{eq:pf} is the chord rule of Section~\ref{sec:intro-upper},
applied to the lifts, which lie on a circle through the centre.
```

### 2. [major] Lemma 2.1 set-up: terms used but not defined in the lemma, and a cluttered parenthetical
- **Location:** lines 338-342, "Let $t_0,\dots,t_j\in\R^{j-1}$ affinely span … ($c$, and so $w$, is determined up to a nonzero factor, which affects neither $L_w$ nor $\phi_*$ below; for $j=1$, $c$ is a multiple of $(1,-1)$) …".
- **Problem:** Lemma 2.2 (lines 419-420) and Section 2.2 rely on "base points", "lifts" and "weights" being defined "in Lemma 2.1", but the lemma uses none of these words. "Lifts" appears only in the prose at line 335, and "affine dependency" is never defined. The parenthetical mixes a scaling remark, a forward reference to $\phi_*$ and the $j=1$ case.
- **Fix:** replace lines 338-342 by:

```latex
Let $1\le j\le d-1$ and $m=d-j+1$; write $\R^d=\R^{j-1}\times\R^m$ ($\R^0$ is a point) and $E_0=\R^{j-1}\times\{0\}$.
Let the \emph{base points} $t_0,\dots,t_j\in\R^{j-1}$ affinely span $\R^{j-1}$. Then their \emph{affine dependencies},
the vectors $c\in\R^{j+1}$ with $\sum_ic_i=0$ and $\sum_ic_it_i=0$, form a line; fix a nonzero $c$ on it (for $j=1$, a
multiple of $(1,-1)$). Let the \emph{lifts} $a_0,\dots,a_j\in\R^m$ satisfy $w:=\sum_ic_ia_i\ne0$, and for $s>0$ put
$y_i=(t_i,sa_i)$. (Rescaling $c$ rescales $w$, which changes nothing below.) Then:
```

### 3. [major] Lemma 2.1(iii) packs a second set-up, two definitions, a justification and a special case into one item
- **Location:** lines 347-354, "for $F$ in a finite nonempty set $\mathcal I$, let $t^F_i,c^F,a^F_i$ (independent of $s$) be as above, with the same $j$ and splitting, … a maximum of a continuous function on $\Sph^{m-1}$. For $j=d-1$, …".
- **Problem:** this is the sentence the whole construction rests on, and it is the hardest to parse. $\phi_*$ is used before it is defined ("here $\phi_*=\dots$"). The existence of the maximum is justified in the statement and again in the proof (lines 389-390). The angle to a line is defined only at line 329, and "largest gap" only in Section 1.2.
- **Fix:** replace lines 347-354 (the whole of item (iii)) by:

```latex
  \item Let $\mathcal I$ be a finite nonempty set and, for each $F\in\mathcal I$, let $t^F_i$, $c^F$, $a^F_i$ be data as
    above (same $j$, not depending on $s$), with $w_F=\sum_ic^F_ia^F_i\ne0$, and let $\mathcal M^F_s$ be the $j$-flat through
    the points $(t^F_i,sa^F_i)$. Let $\Omega\subset\R^d$ be nonempty and compact, and put
    \[
      R_{E_0}(\Omega)=\max_{x\in\Omega}\dist(x,E_0),\qquad
      \phi_*=\max_{v\in\Sph^{m-1}}\,\min_{F\in\mathcal I}\angle(v,\R w_F)\in[0,\tfrac\pi2],
    \]
    where $\angle(v,\R w_F)$ is the angle between $v$ and the line $\R w_F$. Then, as $s\to0$, the covering radius
    $\max_{x\in\Omega}\min_{F\in\mathcal I}\dist(x,\mathcal M^F_s)$ tends to a limit that is at most
    $R_{E_0}(\Omega)\sin\phi_*$, and equals $\sin\phi_*$ if $\Omega=\ball^d$. If $j=d-1$ (so $m=2$), then $\phi_*=G/2$,
    where $G$ is the largest gap of the directions of the $w_F$ mod $\pi$ (the length of the longest arc into which they
    cut $\R/\pi\Z$).
```

### 4. [major] Lemma 2.2 is one long statement that relies on notation defined only in the preceding prose
- **Location:** lines 412-422, "For $0<s\le1/\sqrt2$ the $y_k(s)$ are $n$ distinct points of $\ball^d$; … Any $d$ of them are affinely independent, and for each $d$-subset $F$, with weights $c^F_k$, base points … and lifts $a_k$ … in Lemma~\ref{lem:B-lemma2-flats}, the direction of $w_F$ is …".
- **Problem:** three separate conclusions share one paragraph. The middle one (also used in Section 6, line 1358) depends on $c^F_k$, which the lemma never defines. "Identify $\mathbb C$ with $\R^2$" repeats line 402. The reader cannot see at a glance what the lemma gives.
- **Fix:** replace lines 412-422 (the body of the lemma) by:

```latex
Let $d\ge2$, $n\ge d$, and let $\theta_1,\dots,\theta_n\in(0,\pi)$ be distinct; put $x_k=-\cot\theta_k$. Fix $\eta>0$
with $\eta^2|(x_k,\dots,x_k^{d-2})|^2<\frac12$ for every $k$, and for $s>0$ put
\[
  y_k(s)=\bigl(\eta\,(x_k,\dots,x_k^{d-2}),\,s/(\mathrm i-x_k)\bigr)\in\R^{d-2}\times\mathbb C=\R^d,\qquad k=1,\dots,n
\]
(for $d=2$, $y_k(s)=s/(\mathrm i-x_k)$). For $0<s\le1/\sqrt2$ let $P_s=\{y_1(s),\dots,y_n(s)\}$. Then:
\begin{enumerate}[label=(\alph*)]
  \item $P_s$ consists of $n$ distinct points of $\ball^d$, and any $d$ of them are affinely independent;
  \item for each $d$-subset $F$, the hyperplane through the $y_k(s)$, $k\in F$, is the flat $\mathcal M^F_s$ of
    Lemma~\ref{lem:B-lemma2-flats} with $j=d-1$, base points $\eta(x_k,\dots,x_k^{d-2})$, lifts $a_k=1/(\mathrm i-x_k)$ and
    affine dependency $c^F_k=1/\prod_{l\in F,\,l\ne k}(x_k-x_l)$ ($k\in F$), and the direction of $w_F$ is
    $-\sum_{k\in F}\theta_k$ mod $\pi$;
  \item if the sums $\sum_{k\in F}\theta_k$ over the $d$-subsets $F$ have largest gap $G$ mod $\pi$, then
    $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{enumerate}
```

Also update "By that lemma and its proof" at line 1356 to "By Lemma~\ref{lem:B-moment}(a),(b)".

### 5. [major] Section 3 opens with no recalled definitions, no roadmap and no reason for the blow-up
- **Location:** lines 470-471, "This section bounds $p_d(n)$ and $\sigma_d$ (mainly from below), using seeds (Section~\ref{sec:intro-upper}), and proves the Main Theorem~(b)."
- **Problem:** $p_d$, $\sigma_d$ and "seed" were defined in Section 1.2, about five pages earlier. The reader is not told why the blow-up is needed: a single seed bounds $p_d$ at one $n$ only, while the Main Theorem (b) concerns all large $n$. The reader is also not told how Lemma 3.2, Lemma 3.3 and Proposition 3.4 divide the work.
- **Fix:** replace lines 470-471 by:

```latex
Recall (Section~\ref{sec:intro-upper}) that, for $n>d$, $p_d(n)$ is the largest $N$ such that some $n$-subset of $\Z_N$
has every residue as a sum of $d$ distinct elements; such an $n_0$-subset of $\Z_{N_0}$ is a \emph{seed} $(n_0,N_0)$, and
$\sigma_d=\lim_np_d(n)/n^d$. By the Construction Theorem, lower bounds on $p_d(n)$ are upper bounds on $\lambda_d(n)$.
A seed bounds $p_d$ at a single $n$ only. The blow-up (Proposition~\ref{prop:B-blowup}(b)) turns it into good sets for
all large $n$, and so shows that $\sigma_d$ exists and equals $\sup_{n>d}p_d(n)/n^d$
(Proposition~\ref{prop:B-blowup}(c)). Each seed $(n_0,N_0)$ then gives $\sigma_d\ge N_0/n_0^d$. We use an explicit seed
for $d=2$ (Lemma~\ref{lem:B-seed}) and random seeds for large $d$ (Lemma~\ref{lem:B-random},
Proposition~\ref{prop:B-random}), and then prove the Main Theorem~(b).
```

### 6. [major] The lead-in to Section 2.1 uses symbols before they exist and does not say what the lemma does or why it allows general $j$
- **Location:** lines 334-335, "Lemma~\ref{lem:B-lemma2-flats} below, with $j=d-1$ and $E_0=\R^{d-2}\times\{0\}$, is the cluster picture …: the $(t_i,0)$ are the projections … we call the $a_i$ the lifts."
- **Problem:** $t_i$, $s$, $a_i$ and $E_0$ appear before the lemma defines them. The relation to the flat $E$ of Section 1.2 and to Figure 1 is not stated. The hyperplane reader is not told that general $j$ is there only for Section 6.
- **Fix:** replace lines 334-335 by:

```latex
Lemma~\ref{lem:B-lemma2-flats} makes the cluster picture of Section~\ref{sec:intro-upper} precise
(Figure~\ref{fig:d3}). A cluster point is $y_i=(t_i,sa_i)$: its projection onto the flat $E_0$ (the flat $E$ of
Section~\ref{sec:intro-upper}) is $(t_i,0)$, and its component $sa_i$ orthogonal to $E_0$ shrinks as $s\to0$. The lemma
shows that the flat through the $y_i$ tends to the flat spanned by $E_0$ and one vector $w$, the affine dependency of
the $t_i$ applied to the $a_i$, and it computes the limiting covering radius from the directions of these vectors.
For hyperplanes, $j=d-1$, $E_0=\R^{d-2}\times\{0\}$ and $w\in\R^2$; Section~\ref{sec:flats} uses general $j$.
```

### 7. [major] The hypotheses of Lemma 3.3 are referred to by ordinal six times, and the role of $n_0^2\le N$ is not explained
- **Location:** lines 525-526 (statement); 529-532 ("the first hypothesis … the second … $n_0^2\le N$ finish the proof"); 539-540, 544, 548, 554, 556, 558 (Prop. 3.4); 571 and 574 (Remark).
- **Problem:** "the first/second/other two hypotheses" forces the reader back to an inline list. The sketch does not say what $n_0^2\le N$ is for: it makes the $x_i$ distinct with probability $>\frac12$. "A sum of $d$ distinct $x_i$" is also ambiguous while the $x_i$ may coincide; the appendix means distinct indices.
- **Fix:** replace lines 525-526 by:

```latex
Let $d\ge3$ and $0<\delta\le\frac14$, and let $n_0,N$ be positive integers such that, with $\mu:=\binom{n_0}d/N$,
\[
  \text{(H1)}\ \ \mu\ge(1+2\delta)\log(2N),\qquad
  \text{(H2)}\ \ \mu d^2\le\delta(n_0-d+1),\qquad
  \text{(H3)}\ \ n_0^2\le N.
\]
Then $\Z_N$ contains a seed $(n_0,N)$ (for this $d$).
```

Then replace lines 529-532 by:

```latex
\emph{Idea of the proof} (details in Appendix~\ref{app:random}). Choose $x_1,\dots,x_{n_0}\in\Z_N$ independently and
uniformly. A fixed residue has on average $\mu$ representations as a sum of $x_i$ over $d$ distinct indices. By Suen's
inequality~\cite{Suen,Janson}, it has none with probability at most $1/(2N)$: (H1) makes $\mu$ large, and (H2) makes
the dependence between overlapping $d$-sets negligible. By the union bound, every residue is represented with
probability at least $\frac12$, and by (H3) the $x_i$ are distinct with probability more than $\frac12$.
```

Finally, make these substitutions elsewhere:
- "the first hypothesis of Lemma~\ref{lem:B-random}" becomes "(H1)" (lines 539, 544-545).
- "the other two hypotheses" becomes "(H2) and (H3)" (line 540).
- "$N$ is large: $n_0^2\le N$" becomes "(H3)" (line 554).
- "and the second hypothesis" becomes "and (H2)" (line 556).
- "So all three hypotheses hold" becomes "So (H1)-(H3) hold" (line 558).
- "the second hypothesis of Lemma~\ref{lem:B-random}" becomes "(H2)" (lines 571, 574).

### 8. [major] The Remark relies on the Main Theorem (b) before its proof, and its key sentences are unclear
- **Location:** lines 568-577, "Removing it with random seeds would need …", "$\sigma_d\,d!\gtrsim\binom{n_0}d\frac{d!}{n_0^d}/\mu$", "by the Main Theorem~(b), every lower bound …".
- **Problem:** the Remark comes before the proof of the Main Theorem (b), yet its conclusion is a corollary of that proof. Its main message ("the loss is in the seeds") is buried at the end. "Removing it" has no clear antecedent. "$\sigma_d\,d!\gtrsim$" reads as a claimed lower bound when it means "the method gives only".
- **Fix:** move the Remark after the proof of the Main Theorem (b), and replace its body (lines 569-576) by:

```latex
The factor $2$ in Proposition~\ref{prop:B-random} is why the Main Theorem~(b) has $\pi$ in place of $\frac\pi2$. It is a
loss in the seeds, not in the geometry: every lower bound $\sigma_d\ge c>0$, from random or explicit bases, gives
$\limsup_nn^d\lambda_d(n)\le\pi/(2c)$, and $\sigma_d=1/d!$ would give the conjectured value $\frac\pi2\,d!$ as the
upper bound. Heuristically, the factor arises as follows in the method of Lemma~\ref{lem:B-random}. As
$\mu\gtrsim\log N\approx d\log(n_0/d)$, (H2) forces $n_0\ge d^{3+o(1)}$, so $\mu\gtrsim(2+o(1))\,d\log d$, and the method
gives only $\sigma_d\,d!\gtrsim\binom{n_0}d\frac{d!}{n_0^d}\big/\mu\approx e^{-d^2/(2n_0)}/\mu$. To remove the factor
$2$ with random seeds one would need $n_0=d^{2+o(1)}$ with $n_0/d^2\to\infty$, so that $\mu\approx d\log d$ while
$e^{-d^2/(2n_0)}\to1$, together with a sharper concentration argument in place of (H2).
```

### 9. [minor] The proof of the Main Theorem (b) packs four arguments into one paragraph
- **Location:** lines 580-584, "By Proposition~\ref{prop:B-blowup}(c) and~(a), $\sigma_d\ge p_d(d+1)/(d+1)^d=(d+1)^{1-d}>0$ (as $d+1\le p_d(d+1)\le\binom{d+1}d=d+1$) and $n^d/p_d(n)\to1/\sigma_d$, so …".
- **Problem:** the general reduction and the three lower bounds on $\sigma_d$ are interleaved, with a parenthetical in the middle. The parallel structure of the three bounds in the statement is lost.
- **Fix:** replace lines 580-584 by:

```latex
By the Construction Theorem and $\sin x\le x$,
\[
  n^d\lambda_d(n)\le\frac\pi2\cdot\frac{n^d}{p_d(n)}\qquad(n>d),
\]
and $n^d/p_d(n)\to1/\sigma_d$ by Proposition~\ref{prop:B-blowup}(c), as $\sigma_d>0$ by the first item below. So
$\limsup_nn^d\lambda_d(n)\le\pi/(2\sigma_d)$, and it remains to bound $\sigma_d$ from below.
\begin{itemize}
  \item All $d$: $d+1\le p_d(d+1)\le\binom{d+1}d=d+1$ by Proposition~\ref{prop:B-blowup}(a), so
    $\sigma_d\ge p_d(d+1)/(d+1)^d=(d+1)^{1-d}$ by Proposition~\ref{prop:B-blowup}(c), and
    $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$.
  \item $d=2$: $\sigma_2\ge7/18$ by Lemma~\ref{lem:B-seed}, so $\pi/(2\sigma_2)\le9\pi/7$.
  \item $d\to\infty$: by Proposition~\ref{prop:B-random}, $1/(\sigma_d\,d!)\le(2+o(1))\,d\log d$, as
    $1/(1+o(1))=1+o(1)$; so $\pi/(2\sigma_d)\le(\pi+o(1))\,d!\,d\log d$.
\end{itemize}
```

### 10. [minor] Lemma 2.1(ii) defines its objects after using them, and $L_w$ is written two ways
- **Location:** lines 345-346, "as $s\to0$, $\dist(\cdot,\mathcal M_s)\to\dist(\cdot,L_w)$ … where $\mathcal M_s$ is the $j$-flat of the $y_i$ and $L_w=E_0\oplus\R(0,w)$"; and line 386, "$L_{w_F}=\R^{j-1}\times\R w_F$".
- **Problem:** the reader meets $\mathcal M_s$ and $L_w$ before their definitions. The proof switches to a second notation for the same subspace without comment.
- **Fix:** replace lines 345-346 by:

```latex
  \item let $\mathcal M_s$ be the $j$-flat through the $y_i$, and $L_w=\R^{j-1}\times\R w$, the $j$-dimensional
    subspace spanned by $E_0$ and $(0,w)$; then $\dist(\cdot,\mathcal M_s)\to\dist(\cdot,L_w)$ as $s\to0$, uniformly on
    bounded sets;
```

### 11. [minor] Section 2 uses the direction of $w_F$, while Section 1.2 uses the normal direction
- **Location:** line 408, "So the direction of each $w_F$ is, mod $\pi$, minus a sum of $d$ chosen angles"; Section 1.2, line 236, "normal direction $\frac\pi2-\sum_{k\in F}\theta_k$".
- **Problem:** a reader comparing the two finds an unexplained offset of $\pi/2$. The Figure 1 caption ("traces in $E^\perp$") adds a third viewpoint.
- **Fix:** after "$-\sum_{k\in F}\theta_k$ mod $\pi$" in the new paragraph of issue 1 (or at line 409), insert:

```latex
(the limiting hyperplane meets $E_0^\perp$ in the line $\R w_F$, so its normal direction there is
$\frac\pi2-\sum_{k\in F}\theta_k$, as in Section~\ref{sec:intro-upper})
```

### 12. [minor] The proof of Lemma 2.2 applies Lemma 2.1 before checking its hypothesis, and (2.1) is proved in two places
- **Location:** lines 427-437, "Fix a $d$-subset … and apply Lemma~\ref{lem:B-lemma2-flats} with … weights $c^F_{k_i}$ in the role of the $c_i$ … By partial fractions … $c^F$ is an affine dependency …".
- **Problem:** the reader is told to apply Lemma 2.1 with $c^F$ before learning that $c^F$ is the affine dependency it requires. The second equality of (2.1) is proved in the prose before the lemma and the first in the proof. "$\max_k|x_k|$" should be over $k\in F$.
- **Fix:**
  - Reorder the proof. Write "Fix a $d$-subset $F=\{k_0,\dots,k_{d-1}\}$." and then give the partial-fraction paragraph (lines 430-435), with "$\max_k|x_k|$" changed to "$\max_{k\in F}|x_k|$".
  - Then insert: "So Lemma~\ref{lem:B-lemma2-flats} applies with $j=d-1$, $E_0=\R^{d-2}\times\{0\}$, base points $t^F_i=\eta(x_{k_i},\dots,x_{k_i}^{d-2})$, lifts $a^F_i=a_{k_i}$ and $c_i=c^F_{k_i}$ ($0\le i\le d-1$)."
  - Continue with "As the $x_k$ are real, …".
  - In the paragraph before the lemma, refer to the proof for the first equality, as the issue 1 rewrite does.

### 13. [minor] The statement of Corollary 2.3 is one long sentence with three parentheticals
- **Location:** lines 454-455, "there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre, and with …".
- **Fix:** replace lines 454-455 by:

```latex
For every $d\ge2$ there are affinely independent $(d+1)$-point sets $P_s\subset\ball^d$, $0<s\le1/\sqrt2$, such that,
as $s\to0$, every spanned hyperplane of $P_s$ passes within a distance $\delta(s)\to0$ of the centre and
$\rho(P_s)\to\sin(\pi/(2(d+1)))$. Hence $\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
```

### 14. [minor] The independence argument in the proof of Corollary 2.3 is told backwards, and the relation to the Construction Theorem is not stated
- **Location:** lines 463-465, "For small $s$, $P_s$ does not lie in a hyperplane $H_0$: … So $P_s$ is affinely independent for small $s$, hence for all $s$, as the invertible linear map …".
- **Problem:** the reduction to small $s$ comes last, after the reader has wondered why "small $s$" suffices. The reader may also wonder why the corollary is needed at all, since the bound is the case $n=d+1$ of the Construction Theorem ($p_d(d+1)=d+1$). The new content is that the sets are near-central simplices.
- **Fix:**
  - Replace lines 463-465 by:

```latex
Finally, $P_s$ is affinely independent. As the invertible linear map $(u,v)\mapsto(u,(s'/s)v)$ of $\R^{d-2}\times\R^2$
sends $y_k(s)$ to $y_k(s')$, it suffices to check this for one $s$. If $P_s$ lay in a hyperplane $H_0$, then, as any $d$
of its points are affinely independent (Lemma~\ref{lem:B-moment}), $H_0$ would be its only spanned hyperplane, and
$\rho(P_s)=1+\dist(0,H_0)\ge1$; this fails for small $s$, as $\rho(P_s)\to\sin(\pi/(2(d+1)))<1$.
```

  - Before the corollary, add: "The bound in Corollary~\ref{cor:simplex} is also the case $n=d+1$ of the Construction Theorem, as $p_d(d+1)=d+1$; the corollary adds that it is reached by near-central simplices."

### 15. [minor] Proposition 3.1 has no title, names seed elements it never uses, and the seed notation hides $d$
- **Location:** line 473, "\begin{proposition}\label{prop:B-blowup}"; lines 477-479, "If the set $\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ is a seed $(n_0,N_0)$ with $n_0\ge d$"; line 526, "(for this $d$)".
- **Problem:** the lemmas in these sections have titles but this proposition does not. The names $l_j$ are used only in Appendix A. "Seed $(n_0,N_0)$" depends on $d$, which first surfaces as an afterthought in Lemma 3.3.
- **Fix:**
  - Use `\begin{proposition}[Basic facts and blow-up]\label{prop:B-blowup}`.
  - Replace lines 477-479 by: `\item \emph{Blow-up of a seed.} If $n_0\ge d$ and $\Z_{N_0}$ contains a seed $(n_0,N_0)$, then $\liminf_{n\to\infty}p_d(n)/n^d\ge N_0/n_0^d$.`
  - In Appendix A, start with "Let $\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ be the seed."
  - In the definition of a seed (Section 1.2, or the new opening of issue 5), say once that a seed is relative to $d$.

### 16. [minor] Part (b), the key new tool of Section 3, is deferred with no indication of how it works
- **Location:** line 492, "(b) is proved in Appendix~\ref{app:blowup}."
- **Problem:** the proposition the section depends on gets no intuition in the main text. A single sentence would show why the ratio $N_0/n_0^d$ survives.
- **Fix:** replace line 492 by:

```latex
(b) is proved in Appendix~\ref{app:blowup}. The idea: each seed element $l_j$ is replaced by about $\nu$ elements
$(l_j,x)$ of $\Z_{N_0}\times\Z_M\cong\Z_{N_0M}$ with $M\ge\nu^d$, so that about $n_0\nu$ elements cover a cyclic group of
order at least $N_0\nu^d$; the ratio is $N_0/n_0^d$.
```

### 17. [minor] The attribution for Lemma 3.2 is split between the title and an awkward sentence after the proof
- **Location:** line 499, "[A seed in $\Z_{56}$, after Haanp\"a\"a]"; lines 521-522, "The set $\mathcal A_{56}$ is Haanp\"a\"a's example with $12$ elements~\cite[Table~4]{Haanpaa}, where $p_2(12)=56$ is shown~\cite[Table~1]{Haanpaa}."
- **Problem:** "where … is shown" is unidiomatic. The reader learns the source and the optimality ($p_2(12)=56$) only after the proof.
- **Fix:** delete lines 521-522, and insert before line 499:

```latex
Haanp\"a\"a~\cite[Table~4]{Haanpaa} gives a $12$-element subset $\mathcal A_{56}$ of $\Z_{56}$ whose sums of two
distinct elements cover $\Z_{56}$, and shows that no larger modulus is possible, that is,
$p_2(12)=56$~\cite[Table~1]{Haanpaa}. For completeness we verify the covering.
```

### 18. [minor] The first sentence of the proof of Lemma 3.2 is hard to parse
- **Location:** lines 505-506, "The residues $b$ with $b\in\mathcal A_{56}\setminus\{0\}$ and $b+1$ with $b\in\mathcal A_{56}\setminus\{0,1\}$ are the sums $0+b$ and $1+b$ ($20$ residues, as $44=0+44=1+43$); the other $36$ residues … are listed by $a$, as $b\mapsto r$:".
- **Fix:** replace it by:

```latex
The sums $0+b$ ($b\in\mathcal A_{56}\setminus\{0\}$) and $1+b$ ($b\in\mathcal A_{56}\setminus\{0,1\}$) give
$11+10-1=20$ residues, as only $44=0+44=1+43$ occurs twice. Each of the other $36$ residues is $r\equiv a+b\pmod{56}$ for
some $a<b$ in $\mathcal A_{56}$ with $a\ge12$; the table lists, for each such $a$, the pairs $b\mapsto r$:
```

### 19. [minor] The hypothesis $d\ge3$ in Lemma 3.3 is not explained
- **Location:** line 525, "Let $d\ge3$ and $0<\delta\le\frac14$".
- **Problem:** nothing in the sketch or in Appendix C (lines 1564-1583) appears to use $d\ge3$; for example, the bound $n_0\ge2d$ holds for all $d\ge1$. A reader will look for the reason.
- **Fix:** either add a clause saying where $d\ge3$ is used, or, if it is not used, consider dropping it. That would strengthen the statement, so it is the author's call.

### 20. [minor] In the proof of Proposition 3.4, Step 1 carries a cluttered parenthetical and Step 2 runs three sub-steps into one paragraph
- **Location:** line 543, "Let $\delta=1/\log d$ (so $\delta\le\frac14$ and $1+2\delta\le\frac32$ for $d\ge55$; the other hypotheses are verified in Step~2 for all sufficiently large $d$), $n_0=\dots$, and $N\ge1$ the largest integer with …"; lines 548-558, where "\emph{(i)}", "\emph{(ii)}" and "\emph{(iii)}" are run in.
- **Fix:**
  - Replace the opening of Step 1 (line 543 to "the first hypothesis of Lemma~\ref{lem:B-random}." on line 545) by:

```latex
Let $d\ge55$, $\delta=1/\log d$ (so $\delta\le\frac14$ and $1+2\delta\le\frac32$) and $n_0=\lceil d^3(\log d)^3\rceil$,
and let $N\ge1$ be the largest integer satisfying (H1), that is, with $\mu:=\binom{n_0}d/N\ge(1+2\delta)\log(2N)$.
```

  - Start a new paragraph before "\emph{(ii)" (line 554) and before "\emph{(iii)" (line 556).

### 21. [minor] "Closer to 1" justifications are vague
- **Location:** line 557, "(the other factors are closer to $1$)"; line 563, "with the same $o(1)$, as $1-\frac{d^2}{2n_0}$ is closer to $1$".
- **Fix:**
  - Line 557: replace with ", since $1+2\delta=1+O(1/\log d)$, $1+\frac1N\le1+d^{-6}$ and $\log4=O(1)$,".
  - Line 563: replace with "with the same $o(1)$, as $d^2/(2n_0)=O(1/(d(\log d)^3))$."

### 22. [minor] Step 3 of the proof of Proposition 3.4 is a four-link inequality chain set inline
- **Location:** lines 560-563, "$\sigma_d\,d!\ge N\,d!/n_0^d=\binom{n_0}d\frac{d!}{n_0^d}\big/\mu\ge\dots$".
- **Fix:** replace lines 560-563 by:

```latex
\emph{Step 3 (bound on $\sigma_d$).} Thus $p_d(n_0)\ge N$, and $n_0>d$. By Proposition~\ref{prop:B-blowup}(c), and as
$\binom{n_0}d\,d!/n_0^d=\prod_{i<d}(1-i/n_0)\ge1-d^2/(2n_0)$,
\[
  \sigma_d\,d!\ge\frac{N\,d!}{n_0^d}=\binom{n_0}d\frac{d!}{n_0^d}\Big/\mu\ge\Bigl(1-\frac{d^2}{2n_0}\Bigr)\Big/\mu
  \ge\frac{1+o(1)}{2d\log d},
\]
with the same $o(1)$, as $d^2/(2n_0)=O(1/(d(\log d)^3))$.
```

### 23. [minor] The proof of Proposition 3.1(a) hides its key counting step in a long parenthetical
- **Location:** lines 486-489, "its sums of $d$ distinct elements are all integers from … (starting from $\{0,\dots,d-1\}$, raise the largest element step by step …), and there are $d(n-d)+1\ge n$ of them, as $(d-1)(n-d-1)\ge0$".
- **Fix:** replace it by:

```latex
For $N=n$, $\{0,\dots,n-1\}$ works. Its sums of $d$ distinct elements are all integers from $d(d-1)/2$ to
$d(d-1)/2+d(n-d)$: starting from $\{0,\dots,d-1\}$, raise the largest element step by step to $n-1$, then the second
largest to $n-2$, and so on, each step raising the sum by $1$. These are $d(n-d)+1\ge n$ consecutive integers, as
$d(n-d)+1-n=(d-1)(n-d-1)\ge0$, so they cover every residue mod $n$.
```

### 24. [minor] The proof of Lemma 2.1(i) introduces six symbols ($\Lambda,T,C,\kappa,\mu,B_s$) without saying what they are for
- **Location:** lines 359-368.
- **Problem:** (i) alone has a two-line proof. $B_s$ exists because (ii) needs a parametrisation of the direction space that is continuous in $s\ge0$, but the reader is not told this.
- **Fix:** start the proof of (i) with:

```latex
We parametrise the direction space of the affine hull of the $y_i$ by an injective linear map $B_s$ that depends
continuously on $s\ge0$; this proves (i), and is the tool for (ii).
```

### 25. [minor] The vector $c$ has three names, and two index conventions clash
- **Location:** lines 339-340 ("affine dependencies … spanned by some $c$"), 400-401 ("divided-difference weights … which we take as $c^F$"), 419 ("with weights $c^F_k$"), 429 ("weights $c^F_{k_i}$ in the role of the $c_i$").
- **Problem:** "affine dependency", "weights" and "divided-difference weights" all denote $c$. Lemma 2.1 indexes it by $i=0,\dots,j$ and Lemma 2.2 by $k\in F$.
- **Fix:** use "affine dependency $c^F$" throughout. Keep "divided-difference weights" only once, as the name of the formula. In the proof of Lemma 2.2 write "$c_i=c^F_{k_i}$" instead of "weights $c^F_{k_i}$ in the role of the $c_i$". Issues 2 and 4 already do this.

### 26. [cosmetic] The angle notation is defined far from its uses, with the wrong reference point
- **Location:** lines 329-330, "the angle between $x$ and a line through the centre is the smaller of the two angles".
- **Problem:** $\angle(x,y)$ is also used in Sections 4 and 5 (source lines 819, 1164), so it belongs in the Notation paragraph of Section 1. In $\R^m$ the relevant point is the origin, not "the centre".
- **Fix:** move the sentence to the Notation paragraph (line 49). Write "the angle between $x$ and a line through the origin, $\angle(x,\R u)$, is $\min(\angle(x,u),\angle(x,-u))\in[0,\frac\pi2]$". Replace lines 329-330 with a two-sentence roadmap:

```latex
This section proves the Construction Theorem and Corollary~\ref{cor:simplex}. Section~\ref{sec:clusters} shows that
the flats spanned by a cluster shrinking towards a flat $E_0$ tend to flats containing $E_0$, and computes their
covering radius; Section~\ref{sec:hyperplanes} puts the points on a moment curve so that the limiting hyperplanes have
prescribed directions.
```

### 27. [cosmetic] Symbols are reused with different meanings
- **Location:** line 364, "$\mu=s\kappa$" (versus $\mu$ in Section 3 and $\kappa_d$ in Table 1); lines 374 and 385, "$|x|\le R$" and "$x=(z_1,z_2)$" (versus $R_{E_0}$, and the reals $x_k$ of Lemma 2.2).
- **Fix:** in the proof of Lemma 2.1, rename $\kappa\to\gamma$, $\mu\to\tau$ and $R\to r$.

### 28. [cosmetic] "The $j$-flat of the $y_i$" is unidiomatic
- **Location:** lines 345-346, 349.
- **Fix:** "the $j$-flat through the $y_i$" (the rewrites of issues 3 and 10 do this).

### 29. [cosmetic] The title of Lemma 2.1 repeats the subsection title
- **Location:** line 332 (`\subsection{Clusters shrinking towards a flat}`) and line 337 (`\begin{lemma}[Clusters shrinking towards a flat]`).
- **Fix:** rename the subsection to `\subsection{Clusters}`, or change the lemma title to `[Limits of cluster flats]`.

### 30. [cosmetic] The proof of the Construction Theorem leaves a small step for the reader
- **Location:** lines 447-448, "These are distinct points of $(0,\pi)$".
- **Fix:** "These are distinct points of $(0,\pi)$, as $0\le b_k\le N-1$ and $0<\theta_0<\pi/N$".

### 31. [cosmetic] "(repetitions do not affect $\rho$)" is cryptic
- **Location:** line 439.
- **Fix:** "(different $F$ may give the same hyperplane, which does not affect $\rho$)".

### 32. [cosmetic] The proof of Lemma 2.1(ii) has clutter and an undefined $R$
- **Location:** lines 373-374, "$\norm{I-\Pi_0}\le1$ (operator norm) and $|y_0-p|=s|a_0|$, for $|x|\le R$".
- **Fix:** write "Let $r>0$. As $\norm{I-\Pi_0}\le1$ in operator norm and $|y_0-p|=s|a_0|$, for $|x|\le r$ we have". Then use $r$ in the display.

### 33. [cosmetic] The last two sentences of the proof of Lemma 2.1(iii) carry three claims each
- **Location:** lines 389-392, "For $\Omega=\ball^d$, $R_{E_0}(\Omega)=1$, and the bound is attained at … ; this maximum exists, as … For $j=d-1$, … which is $G/2$: a point in a gap of length $g$ is within $g/2$ …".
- **Fix:** split after "attaining $\phi_*$". Start a new sentence: "This maximum exists, as … is continuous on $\Sph^{m-1}$." Start "For $j=d-1$" as a new paragraph, "Finally, let $j=d-1$."
