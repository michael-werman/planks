# Stability: what near-optimal configurations look like

Started 2026-12-04. Working notes for Paper I (`paper1/main_short.tex`, "Planks through points"). Nothing here is
in the paper. **Every statement marked "UNCHECKED (needs referee)" has a full proof below but has not been
refereed.** Statements marked "REFEREED (accept with fixes, 2026-12-04), fixes applied" passed a referee round on
2026-12-04 (reports in the session scratchpad, `referee9/verdicts/`); each such section lists the fixes and says which
proofs changed — changed proofs need a second look by the referee. Conjectures and heuristics are labelled as such. All computations are FLOATING POINT (not certificates);
commands are in Section 6.

Notation as in the paper: $\rho(P)$, $\lambda_d(n)$, $K=\binom nd$, $s_K:=\sin(\pi/(2K))$. For unit vectors
$u_1,\dots,u_k\in\mathbb R^d$ (normals of central hyperplanes $u_i^\perp$),
$\mathrm{cov}(U)=\max_{x\in S^{d-1}}\min_i|\langle x,u_i\rangle|$ is their covering radius (in $B^d$ and on
$S^{d-1}$ alike, by scaling). Angles between lines are in $[0,\pi/2]$; "directions mod $\pi$" live on
$\mathbb R/\pi\mathbb Z$. A *regular $K$-pencil* (of normals) is $q_j=\cos(j\pi/K)e_1+\sin(j\pi/K)e_2$,
$j=1,\dots,K$, for an orthonormal pair $e_1,e_2$; its hyperplanes contain the $(d-2)$-subspace $\{e_1,e_2\}^\perp$
(the *axis*). The *pencil distance* of $U=(u_1,\dots,u_K)$ is
$$D(U)=\min_{e_1,e_2,\ \sigma\in S_K}\ \max_j\ \angle(\mathbb Ru_{\sigma(j)},\mathbb Rq_j),$$
a minimum over a compact set; $D$ is continuous ($|D(U)-D(U')|\le\max_i\angle(\mathbb Ru_i,\mathbb Ru_i')$) and
$D(U)=0$ iff the lines $\mathbb Ru_i$ form a regular $K$-pencil.

## 0. Summary and literature

| # | Statement | Status |
|---|---|---|
| A1 | $d=2$: $K$ central lines with covering radius $\le(1+\eta)s_K$ have all gaps in $[\pi-(K-1)G_\eta,G_\eta]$ (sharp), directions within $\frac{K-1}2\Delta_\eta\le\frac\pi2\eta(1+o(1))$ of a regular pencil (sharp), discrepancy $\le\eta''/(1+\eta'')+1/K$ | REFEREED w/ fixes (proof changed) |
| A2 | all $d$: $\mathrm{cov}(U)\ge s_K$, $=$ iff pencil; $\mathrm{cov}(U)\le(1+\eta_0)s_K\Rightarrow D(U)\le\alpha$ (qualitative, $\eta_0=\eta_0(d,K,\alpha)$) | from [JP, Thm 1 equality case] ($d\ge3$), elementary ($d=2$); REFEREED w/ fixes (proof changed) |
| A3 | all $d$: normals within $\beta$ of a 2-plane and $\mathrm{cov}\le(1+\eta)s_K$ $\Rightarrow$ A1 for the traces with $(1+\eta)/\cos\beta$ | REFEREED w/ fixes (cosmetic) |
| A4 | $d=3$: rate in A2 is $\mathrm{cov}\ge s_K(1+c_K\lambda_{\min})$, $c_3\approx1.50$, $c_4\approx2.41$, $c_5\lesssim2.98$ | FLOATING POINT only |
| B1 | $d=2$, lines within $\delta$ of the centre, $k\varepsilon\le\frac\pi2(1+\eta)$: the $2k$ strip arcs on the circle are nearly equally spaced; directions have discrepancy $\le2\eta+O(\delta)+1/k+O(1/k^2)$ | REFEREED w/ fixes (proof changed) |
| B2 | fixed $n$, all $d$: spanned hyperplanes $\to$ centre and $\rho\to s_K$ $\Rightarrow$ limit is a regular $K$-pencil around a $(d-2)$-subspace $E$, all points $\to E$; compactness version; first-order structure = the clusters of Lemma lem:B-lemma2-flats | from [JP] and Cor. cor:barrier; REFEREED w/ fixes (proof changed) |
| B3 | $d=2$: near-central value is $\sin(G^*_n/2)$, $G^*_n=\inf_Q$ (largest gap of the directions of $Q$); Cor. cor:barrier(a) is sharp iff some $n$-set has $\binom n2$ equally spaced directions (in the limit) | REFEREED w/ fixes (proof changed) |
| B4 | $d=2$, $n=5,6,7$: no such set found; best $KG/\pi\approx1.0904,\,1.1236,\,1.1340$; non-concyclic clusters beat concyclic (additive-basis) ones | FLOATING POINT only |
| B5 | $d=2$: concurrent lines through a point at distance $a$ from the centre have $\liminf_K K\,\mathrm{cov}\ge\frac12J(a)\ge\frac\pi2+(2-\frac\pi2)a$, $a<1$ fixed ("translated pencils lose") | REFEREED w/ fixes (proof changed) |
| C1 | barrier: $o(n^d)$ hyperplanes beyond $\delta$ (every $\delta$) and $o(n^{d/2})$ beyond $1-c$ suffice for $\liminf n^d\rho\ge\frac\pi2d!$ | from [GKP, Cor 1.15]; REFEREED (accept), cosmetic fixes |
| D1 | heights: fraction of points at height $\ge c+\tau$ above a median $c$ is $\le\theta/(d(1-\theta))$, $\theta=\eta/((1+\eta)(1-2^{1-d})(1-\sqrt{1-\tau^2/4}))$; (comparison with Chebyshev depends on $\tau$) | REFEREED w/ fixes (proof changed) |
| D2 | for the regular pencil, Lemma lem:bang's inequality is an equality for every admissible $v$; the tilt-budget slack $\to0$ along sequences approaching it | REFEREED w/ fixes (proof changed) |

**Literature (looked up 2026-12-04, not from memory).**
- [JP] Z. Jiang, A. Polyanskii, *Proof of László Fejes Tóth's zone conjecture*, arXiv:1703.10550v2 (the paper's
  \cite{JP}). I read Theorem 1 in the arXiv v2 text: "The total width of any collection of zones $P_1,\dots,P_n$
  covering the unit $d$-sphere is at least $\pi$. For all $i$, let $2\alpha_i$ be the width of $P_i$, and let $\ell_i$
  be the line through the origin perpendicular to the central hyperplane of $P_i$. Equality holds if and only if after
  reordering the zones, $\ell_1,\dots,\ell_n$ are coplanar lines in clockwise order such that the angle between $\ell_i$
  and $\ell_{i+1}$ equals $\alpha_i+\alpha_{i+1}$ for all $i$ [cyclically]." The equality part is proved in
  Section 2 of v2 (via their Lemma 5). For $K$ equal zones of width $\pi/K$ this says: **equality iff the normals
  form a regular $K$-pencil.** (Published version: GAFA 27 (2017); theorem numbering there TODO verify ref.)
  This answers the question "are the equality cases of the zone theorem only regular pencils?" — yes, and it is in
  the paper's own reference.
- [GKP] A. Glazyrin, R. Karasev, A. Polyanskii, *Covering by planks and avoiding zeros of polynomials*,
  arXiv:2112.05382v5. Checked: Corollary 1.15 (segments covering $S^{d-1}$ have total width $\ge\pi$), Definition 1.14,
  and Theorem 1.3 (equality case of their Theorem 1.1 for a single polynomial). No stability statement.
- Stability: a short search (arXiv/web, 2026-12-04) found **no stability (near-equality) version of the zone theorem**;
  V. Verreault's survey (arXiv:2203.05540v2) has none either (it mentions a "stronger version of the zone conjecture"
  in its reference [81]: TODO verify ref, not read). So quantitative zone stability in $d\ge3$ is, as far as I could
  tell, open.

---

## 1. (a) Candidate statements

**(Z) Zone stability.** If $k$ central hyperplanes in $\mathbb R^d$ have covering radius $\le(1+\eta)\sin(\pi/(2k))$,
then after a rotation their normals are within $f(\eta)$ of a regular $k$-pencil, with $f(\eta)\to0$ as $\eta\to0$.
- *Qualitative form* ($f$ depending on $d,k$): **proved** (A2) from the [JP] equality case.
- *Quantitative form, $d=2$*: **proved** (A1), $f(\eta)=\frac{k-1}2\Delta_\eta\le\frac\pi2\eta/\sqrt{1-(1+\eta)^2s_k^2}$;
  sharp.
- *Quantitative form, $d\ge3$*: in-plane part proved (A3) once the normals are near a plane; the out-of-plane rate
  is **open**. Conjecture (Z$_q$), supported by FLOATING POINT (A4): $\mathrm{cov}(U)\ge s_k(1+c_k\lambda_{\min}(U))$
  for $\lambda_{\min}(U)$ small, where $\lambda_{\min}(U)$ is the smallest eigenvalue of $\frac1k\sum u_iu_i^{\mathsf T}$
  (for $d=3$ exactly the minimum over 2-planes $\Pi$ of the mean of $\sin^2\angle(u_i,\Pi)$); i.e. out-of-plane tilts are
  $O(\sqrt\eta)$ in r.m.s.
- *Uniformity in $k$* (needed for $n\to\infty$): **open**. A fraction of order $\eta$ of the hyperplanes can be
  arbitrary (take a regular pencil of $(1-\theta)k$ hyperplanes plus $\theta k$ arbitrary ones: covering radius
  $\le\sin(\pi/(2(1-\theta)k))\approx(1+\theta)s_k$). So for $k\to\infty$ the right form is: all but $O(\eta)k$ normals
  are near a great circle, and their directions have small discrepancy (proved for $d=2$, A1(iii)).

**(S) Spanned analogue.** If $P$ is near-optimal, then all but a vanishing fraction of its spanned hyperplanes form a
near-regular pencil, possibly translated.
- *Fixed $n$, near-central regime*: **proved** (B2): if all spanned hyperplanes are near the centre and $\rho$ is near
  $s_K$, then *all* $K$ spanned hyperplanes are near a regular pencil around a central $(d-2)$-flat $E$, and all points
  are near $E$; to first order the configuration is a cluster of Lemma lem:B-lemma2-flats with regular $w_F$-directions.
- *Fixed $n$, without near-centrality*: **false** in general. $d=2$, $n=3$: the inscribed equilateral triangle
  (regular directions, but lines at distance $\frac12$, not concurrent) and the boundary triangles of
  Remark rem:boundary (concurrent at a boundary point, directions $0,\pm\pi/6$, not regular) are optimal;
  $d=2$, $n=4$: the square beats every near-central configuration (Remark rem:square) and is not a pencil.
- *$n\to\infty$*: **open** (this is Open problem op:stability). Partial results: translated pencils are asymptotically
  worse (B5, $d=2$); a version of the conclusion with explicit counts implies Conjecture conj:asymp (C1). "Possibly
  translated" should be dropped for $n\to\infty$ (B5), "all but a vanishing fraction" cannot be dropped (adding
  $o(n)$ points, Section 4).

---

## 2. (b) What is proved

### 2.1 Planar zone stability (A1). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report A1):* attainment in (2) only when $\pi-(K-1)G_\eta\ge0$ (I1); placement of the
short/zero gap in the examples (I2); $G\ge\pi/K$, $r\ge s_K$, $\eta\ge0$ derived (I3); the $\max(m,K-m)$ step written
out (I4); (2) stated with the free constant $c$ and as a bound on $D(U)$ with $\sigma=\mathrm{id}$ (I5); Remark (i)
corrected (I6). **Proof changed** (goes back to the referee): the covering-radius paragraph (new line deriving
$r\ge s_K$), the example in (1), the attainment example and the $D(U)$ step in (2).

**Theorem A1.** Let $K\ge2$, let $\ell_1,\dots,\ell_K$ be lines through the centre of $\mathbb R^2$ (repetitions
allowed), with directions $\varphi_1\le\dots\le\varphi_K$ in $[\varphi_1,\varphi_1+\pi)$ and cyclic gaps
$g_j=\varphi_{j+1}-\varphi_j$ ($\varphi_{K+1}=\varphi_1+\pi$), so $\sum g_j=\pi$. Let $r$ be their covering radius in
$B^2$, and suppose $r\le(1+\eta)s_K<1$. Put $G_\eta=2\arcsin((1+\eta)s_K)$ and $\Delta_\eta=G_\eta-\pi/K$. Then
$\eta\ge0$, $\Delta_\eta\ge0$, and
1. $\pi-(K-1)G_\eta\le g_j\le G_\eta$ for every $j$; when $\pi-(K-1)G_\eta\ge0$ both bounds are attained;
2. with $D_j:=\varphi_j-\varphi_1-(j-1)\pi/K$ there is $c\in\mathbb R$ with $|D_j-c|\le\frac{K-1}2\Delta_\eta$ for every
   $j$. Consequently, for the normals $u_j=e^{\mathrm i(\varphi_j+\pi/2)}$,
   $D(U)\le\frac{K-1}2\Delta_\eta\le\frac{\pi}{2}\eta/\sqrt{1-(1+\eta)^2s_K^2}$. When $\pi-(K-1)G_\eta\ge0$ the bound
   $\min_c\max_j|D_j-c|\le\frac{K-1}2\Delta_\eta$ is attained; when $\pi-(K-1)G_\eta<0$ it is not;
3. for every closed arc $J\subset\mathbb R/\pi\mathbb Z$ of length $L$, the number $N(J)$ of $j$ with
   $\varphi_j\in J$ satisfies $|N(J)/K-L/\pi|\le\eta''/(1+\eta'')+1/K$, where $1+\eta'':=KG_\eta/\pi$ and
   $\eta''\le\eta/\sqrt{1-(1+\eta)^2s_K^2}$.

*Proof.* Covering radius. For $x=te^{\mathrm i\psi}$, $0\le t\le1$, the distance to the line of direction
$\varphi$ is $t|\sin(\psi-\varphi)|=t\sin d(\psi,\varphi)$, with $d$ the distance in $\mathbb R/\pi\mathbb Z$
($\le\pi/2$). So $\min_j\mathrm{dist}(x,\ell_j)=t\sin d(\psi,\{\varphi_j\})\le\sin(G/2)$, $G=\max g_j$, with equality
at $t=1$, $\psi$ the midpoint of a largest gap. Hence $r=\sin(G/2)$. The $K$ gaps sum to $\pi$, so $G\ge\pi/K$ and
$r\ge s_K$; with $r\le(1+\eta)s_K$ this gives $\eta\ge0$. As $G/2\le\pi/2$ and $\sin$ is increasing on $[0,\pi/2]$,
$G\le G_\eta$; in particular $G_\eta\ge\pi/K$, i.e. $\Delta_\eta\ge0$.

(1) $g_j\le G\le G_\eta$, and $g_j=\pi-\sum_{i\ne j}g_i\ge\pi-(K-1)G_\eta$. Attainment, when
$g_*:=\pi-(K-1)G_\eta\ge0$: put the short gap first, $g_1=g_*$, $g_2=\dots=g_K=G_\eta$, i.e. $\varphi_2=\varphi_1+g_*$
and $\varphi_j=\varphi_2+(j-2)G_\eta$ ($2\le j\le K$). If $g_*=0$ this is the repeated direction $\varphi_2=\varphi_1$
(allowed); in all cases $g_K=G_\eta>0$, so $\varphi_K<\varphi_1+\pi$. All gaps are $\le G_\eta$ ($g_*\le G_\eta$ iff
$KG_\eta\ge\pi$, shown above), the largest is $G_\eta$ (as $K\ge2$), so $r=\sin(G_\eta/2)=(1+\eta)s_K$: admissible, with
a gap equal to each bound.

(2) For $j'<j$ put $m=j-j'\in[1,K-1]$. Then $D_j-D_{j'}=\sum_{j'\le i<j}(g_i-\pi/K)\le m\Delta_\eta$, and, as
$\sum_{j'\le i<j}g_i=\pi-\sum_{\text{other }K-m\text{ gaps}}\ge\pi-(K-m)G_\eta$,
$D_j-D_{j'}\ge-(K-m)\Delta_\eta$. So $|D_j-D_{j'}|\le\max(m,K-m)\Delta_\eta\le(K-1)\Delta_\eta$, all $D_j$ lie in an
interval of length $\le(K-1)\Delta_\eta$, and with $c$ its midpoint $|D_j-c|\le\frac{K-1}2\Delta_\eta$.
Pencil distance: choose the orthonormal pair $e_1,e_2$ of $\mathbb R^2$ with $e_1$ at angle
$\varphi_1+c+\pi/2-\pi/K$; then $q_j$ has angle $\varphi_1+c+(j-1)\pi/K+\pi/2$ and $u_j$ has angle
$\varphi_1+D_j+(j-1)\pi/K+\pi/2$, so with $\sigma=\mathrm{id}$, $\angle(\mathbb Ru_j,\mathbb Rq_j)\le|D_j-c|$ (the angle
between lines is at most the difference of any representatives of their directions). Hence
$D(U)\le\frac{K-1}2\Delta_\eta$.
Attainment when $g_*\ge0$: the example of (1) (short gap first) has $D_1=0$,
$D_2=g_*-\pi/K=(K-1)(\pi/K-G_\eta)=-(K-1)\Delta_\eta$ and $D_j=D_2+(j-2)\Delta_\eta$ for $j\ge2$; so the $D_j$ take the
values $0,-(K-1)\Delta_\eta,\dots,-\Delta_\eta$, with range exactly $(K-1)\Delta_\eta$, and $\min_c\max_j|D_j-c|=
\frac{K-1}2\Delta_\eta$. (The referee computed $D(U)$ itself for this example by brute force over $\sigma$ and the
rotation: it equals $\frac{K-1}2\Delta_\eta$ for $K=3,4,5$, $\eta=0.01,0.1$, FLOATING POINT; I do not claim this in
general.) Non-attainment when $g_*<0$: range $(K-1)\Delta_\eta$ needs a pair with $\max(m,K-m)=K-1$ and equality in
the corresponding bound, which in either case means $K-1$ consecutive gaps equal to $G_\eta$, of total
$(K-1)G_\eta>\pi$: impossible.
Bound for $\Delta_\eta$: $\arcsin$ is convex on $[0,1)$, so $\arcsin b-\arcsin a\le(b-a)/\sqrt{1-b^2}$ for
$0\le a\le b<1$; with $a=s_K$, $b=(1+\eta)s_K$, $\Delta_\eta\le2\eta s_K/\sqrt{1-(1+\eta)^2s_K^2}$, and
$(K-1)s_K\le Ks_K\le\pi/2$.

(3) Every half-open arc $[a,a+G)$, $G=\max g_j$, contains a direction: otherwise the last direction before $a$ and the
first one at or after $a+G$ are consecutive with gap $>G$. A closed arc of length $L$ contains $\lfloor L/G\rfloor$
disjoint half-open arcs of length $G$, so $N(J)\ge L/G-1\ge L/G_\eta-1$. Its complement is an open arc of length
$L'=\pi-L$, which contains $\lceil L'/G\rceil-1\ge L'/G_\eta-1$ disjoint half-open arcs of length $G$ (their total
length $(\lceil L'/G\rceil-1)G$ is $<L'$), so $N(J)\le K+1-(\pi-L)/G_\eta$. With $KG_\eta=\pi(1+\eta'')$:
$N(J)/K-L/\pi\ge-\frac{L}{\pi}\frac{\eta''}{1+\eta''}-\frac1K$ and
$N(J)/K-L/\pi\le(1-\frac L\pi)\frac{\eta''}{1+\eta''}+\frac1K$. Finally $\eta''=K\Delta_\eta/\pi\le\frac{2Ks_K}\pi
\eta/\sqrt{\cdot}\le\eta/\sqrt{1-(1+\eta)^2s_K^2}$. $\square$

*Remarks.* (i) In the example of (1) the short gap has relative deviation
$(\pi/K-g_*)/(\pi/K)=(K-1)\Delta_\eta/(\pi/K)=(K-1)\eta''$ exactly, and the example exists iff $(K-1)\eta''\le1$. So once
$K\eta''$ is of order 1, a single gap can be anywhere in $[0,\pi/K]$: individual gaps are not controlled uniformly in
$K$, but directions are (2) and their distribution is (3). (ii) Applied to the limits of near-central configurations
(Theorem B2), (1)–(3) hold for the limit directions with $\eta$ the excess of $\lim\rho$.

### 2.2 Zone stability in all dimensions, qualitative (A2). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report A2):* $d=2$ done by an elementary argument instead of [JP] (issue 1); the step from
JP's unoriented angles to a regular pencil written out (oriented gaps, choice of $e_1,e_2$; issue 2); the converse
replaced by a direct computation (issue 3); $\mathrm{cov}\ge s_K$ stated (issue 4). **Proof changed** (goes back to
the referee): the $d=2$ case, the equality-to-pencil step, the converse.

**Theorem A2.** Let $d\ge2$, $K\ge2$. (i) Every $U=(u_1,\dots,u_K)\in(S^{d-1})^K$ has $\mathrm{cov}(U)\ge s_K$, with
equality iff $D(U)=0$. (ii) For every $\alpha>0$ there is $\eta_0=\eta_0(d,K,\alpha)>0$ such that every $U$ with
$\mathrm{cov}(U)\le(1+\eta_0)s_K$ has $D(U)\le\alpha$.

*Proof.* Continuity: $|\,|\langle x,u\rangle|-|\langle x,u'\rangle|\,|\le|u-u'|$ for $|x|\le1$, and max/min of uniformly
close functions are close, so $\mathrm{cov}$ is 1-Lipschitz in $\max_i|u_i-u_i'|$.

(i), $d=2$. Let $\theta_i\in\mathbb R/\pi\mathbb Z$ be the direction of the line $u_i^\perp$, sorted, with cyclic gaps
$g_1,\dots,g_K$ summing to $\pi$, and $G=\max g_j$. For $x=e^{\mathrm i\psi}$, $|\langle x,u_i\rangle|=\sin d(\psi,\theta_i)$
($d$ the distance in $\mathbb R/\pi\mathbb Z$), so $\mathrm{cov}(U)=\max_\psi\sin d(\psi,\{\theta_i\})=\sin(G/2)$ (the
maximum is at the midpoint of a largest gap). As $G\ge\pi/K$, $\mathrm{cov}(U)\ge s_K$, with equality iff $G=\pi/K$,
iff all $K$ gaps equal $\pi/K$, iff (rotating by $\pi/2$) the directions of the $u_i$ are $\theta_1+\pi/2+j\pi/K$,
which is $D(U)=0$ (take $e_1$ at angle $\theta_1+\pi/2-\pi/K$, $e_2=\mathrm ie_1$, $\sigma$ the sorting permutation).

(i), $d\ge3$. The closed zones $Z_i=\{x\in S^{d-1}:|\langle x,u_i\rangle|\le\mathrm{cov}(U)\}$ (the
$\arcsin\mathrm{cov}(U)$-neighbourhood of the great sphere $u_i^\perp\cap S^{d-1}$, width $2\arcsin\mathrm{cov}(U)$)
cover $S^{d-1}$ by the definition of $\mathrm{cov}$. [JP, Thm 1] is stated for the unit sphere $S^{d'}\subset\mathbb R^{d'+1}$;
we use it with $d'=d-1\ge2$. It gives $2K\arcsin\mathrm{cov}(U)\ge\pi$, i.e. $\mathrm{cov}(U)\ge s_K$. If
$\mathrm{cov}(U)=s_K$ the total width is exactly $\pi$ with all half-widths $\alpha_i=\pi/(2K)$, and the equality part
of [JP, Thm 1] says: after reordering, the lines $\mathbb Ru_i$ lie in a common 2-plane $\Pi$, in clockwise order, with
the angle between consecutive lines $\ell_i,\ell_{i+1}$ (cyclically) equal to $\alpha_i+\alpha_{i+1}=\pi/K$. To get a
regular pencil, let $\phi_1\le\dots\le\phi_K$ in $[\phi_1,\phi_1+\pi)$ be the directions of these lines in $\Pi$ in that
order, with oriented cyclic gaps $\gamma_i\ge0$ summing to $\pi$. The (unoriented) angle between consecutive lines is
$\min(\gamma_i,\pi-\gamma_i)=\pi/K$, so $\gamma_i\in\{\pi/K,\pi-\pi/K\}$. For $K=2$ both values are $\pi/2$. For
$K\ge3$, if some $\gamma_i=\pi-\pi/K$ the other $K-1\ge2$ gaps sum to $\pi/K$ while each is $\ge\pi/K$: impossible.
So all oriented gaps are $\pi/K$; choosing $e_1\in\Pi$ at angle $\phi_1-\pi/K$ and $e_2\in\Pi$ orthogonal to it (in the
orientation of the $\phi$'s), $\mathbb Ru_{\sigma(j)}=\mathbb Rq_j$ for the ordering permutation $\sigma$, i.e. $D(U)=0$.

Converse ($D(U)=0\Rightarrow\mathrm{cov}(U)=s_K$, all $d$). Let the $u_i$ be $\pm q_j$, $q_j=\cos(j\pi/K)e_1+\sin(j\pi/K)e_2$,
and for $x\in S^{d-1}$ let $z$ be its orthogonal projection to $\Pi=\mathrm{span}(e_1,e_2)$. Then
$|\langle x,q_j\rangle|=|\langle z,q_j\rangle|$. If $z=|z|e(\psi)$, $|\langle z,q_j\rangle|=|z|\,|\cos(\psi-j\pi/K)|$. The
$K$ numbers $\psi-j\pi/K$ mod $\pi$ are equally spaced with gap $\pi/K$, and $|\cos y|=\sin\mathrm{dist}(y,\frac\pi2+\pi\mathbb Z)$.
The point $\pi/2$ lies in a gap of length $\pi/K$, so some $\psi-j\pi/K$ is within $\pi/(2K)$ of it, with equality
when $\pi/2$ is the midpoint of that gap (which happens for suitable $\psi$). Hence
$\min_j|\cos(\psi-j\pi/K)|\le\sin(\pi/(2K))$, with equality for those $\psi$. So
$\min_j|\langle x,q_j\rangle|\le|z|s_K\le s_K$, with equality for $x=e(\psi)\in\Pi$ at those $\psi$. Hence
$\mathrm{cov}(U)=s_K$.

(ii) Suppose it fails for some $\alpha$: there are $U^m$ with $\mathrm{cov}(U^m)\le(1+1/m)s_K$ and $D(U^m)>\alpha$. By
compactness a subsequence converges to some $U$; by continuity $\mathrm{cov}(U)\le s_K$, hence $=s_K$ by (i), hence
$D(U)=0$; but $D(U)=\lim D(U^m)\ge\alpha$ ($D$ is continuous, Notation). Contradiction. $\square$

### 2.3 In-plane quantitative bound in all dimensions (A3). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report A3):* $K\ge2$ stated (issue 3); homogeneity instead of "as in A1" (issue 4); a line on
the sign of $\eta'$ (issue 5); the "Together" paragraph now requires $\alpha$ small enough and keeps the exact $\eta'$
(issues 1, 2). **Proof changed** only cosmetically (homogeneity sentence; sign remark).

**Proposition A3.** Let $d\ge3$, $K\ge2$, let $\Pi$ be a 2-dimensional subspace, and let $u_1,\dots,u_K$ be unit vectors,
each making angle $\le\beta<\pi/2$ with $\Pi$ (so the orthogonal projections $\pi_\Pi u_i\ne0$). If
$\mathrm{cov}(U)\le(1+\eta)s_K$ and $(1+\eta)s_K<\cos\beta$, then the lines $\ell_i=\Pi\cap(\pi_\Pi u_i)^\perp$ of
$\Pi$ satisfy Theorem A1 with $1+\eta$ replaced by $1+\eta':=(1+\eta)/\cos\beta$.

*Proof.* For $x\in\Pi$, $|x|=1$: $|\langle x,u_i\rangle|=|\langle x,\pi_\Pi u_i\rangle|=|\pi_\Pi u_i|\,\mathrm{dist}_\Pi(x,\ell_i)\ge
\cos\beta\,\mathrm{dist}_\Pi(x,\ell_i)$. So $\max_{x\in\Pi\cap S}\min_i\mathrm{dist}_\Pi(x,\ell_i)\le\mathrm{cov}(U)/\cos\beta$.
For a central line $\ell$ and $t\ge0$, $\mathrm{dist}(tx,\ell)=t\,\mathrm{dist}(x,\ell)$, so the planar covering radius
of the $\ell_i$ in the disc $\Pi\cap B^d$ is attained on its boundary circle and is $\le(1+\eta)s_K/\cos\beta=(1+\eta')s_K<1$.
(If $\eta'<0$ this would contradict $r\ge s_K$ from A1, so in fact $\eta'\ge0$.) Apply Theorem A1. $\square$

Together: let $\alpha>0$ be small enough that $(1+\eta)s_K<\cos\alpha$ (e.g. $K=2$ needs $\alpha<\pi/4$ even at
$\eta=0$), and let $\mathrm{cov}(U)\le(1+\eta)s_K$ with $\eta\le\eta_0(d,K,\alpha)$. Then (A2) $D(U)\le\alpha$, so every
$u_i$ is within angle $\alpha$ of the plane $\Pi=\mathrm{span}(e_1,e_2)$ of a regular pencil, and (A3 with
$\beta=\alpha$) the traces in $\Pi$ satisfy A1 with the exact excess $\eta'=(1+\eta)/\cos\alpha-1$. (Note
$\eta'\ge\eta+\alpha^2/2$: the familiar approximation is a lower bound, so the exact expression must be used in upper
bounds.) Only the out-of-plane rate ($\alpha$ as a function of $\eta$) is not explicit here; see Sections 2.13–2.15.

### 2.4 Out-of-plane rate, $d=3$ (A4). FLOATING POINT

`zone_d3.py` minimises $\mathrm{cov}(U)$ over $K$ unit normals in $\mathbb R^3$ subject to
$\lambda_{\min}(\frac1K\sum u_iu_i^{\mathsf T})\ge\delta$ ($\lambda_{\min}=0$ iff pencil). $\mathrm{cov}$ is computed by
enumerating candidate maximisers (each $u_i$; $(u_i\pm u_j)/|\cdot|$; unit vectors orthogonal to $u_a-su_b$ and
$u_a-tu_c$), which contain a global maximiser (at a maximiser the active set has 1, 2 or $\ge3$ elements; these are
the corresponding critical points). Results (logs `log_zone_d3_K*.txt`):

| $K$ | excess $\mathrm{cov}/s_K-1$ divided by $\delta$, for $\delta=10^{-4},10^{-3},3\cdot10^{-3},10^{-2},3\cdot10^{-2}$ |
|---|---|
| 3 | 1.500, 1.499, 1.497, 1.489, 1.468 (random starts only) |
| 4 | 2.414, 2.414, 2.413, 2.410, 2.405 (random starts only) |
| 5 | 2.994, 2.974 (first two values only; run unfinished at the time of writing; the $\delta=0$ run gave excess $5\cdot10^{-5}$, so Nelder–Mead is not fully converged and these are upper bounds) |
| 6 | unreliable: the $\delta=0$ run gave excess $8\cdot10^{-4}$ instead of $0$; no ratio reported |

The ratio is constant as $\delta\to0$ and grows roughly linearly in $K$ ($c_3\approx1.50$, $c_4\approx2.41$, $c_5\lesssim2.98$): **excess $\approx c_K\,\lambda_{\min}$, linear in $\lambda_{\min}$, i.e. quadratic in
the out-of-plane angles.** Nothing below $s_K$ was found away from the pencil (consistent with [JP]). For
$\delta\ge0.1$ the minimum is a fixed non-planar configuration ($\mathrm{cov}=1/\sqrt3$ for $K=3$, i.e. orthonormal
normals; $0.44721=1/\sqrt5$ for $K=4$). If $c_K$ grows linearly in $K$ (HEURISTIC extrapolation from three values), then $\lambda_{\min}\lesssim\eta/(0.6K)$, i.e. r.m.s. tilts $\lesssim\sqrt{\eta/K}$, which would make zone stability uniform in $K$ in the r.m.s. sense. Heuristic (not a proof): tilting one normal of the regular pencil out of the
plane by $\alpha$ keeps the equator values but raises the value near the equator midpoints adjacent to it at
latitude $\approx\alpha/s_K$; balancing gives an increase of order $\alpha^2(1-s_K^2)/(4s_K)$, quadratic, as observed.

### 2.5 Planar near-central configurations, quantitative (B1). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report B1):* $\zeta$ replaced by the sharper $\zeta'$ that the proof of item 1 gives (I1, I3);
item 3 proved by an explicit halving reduction to the statement of A1(3) (I2); the closing summary corrected to
$2\eta+O(\delta)+1/k+O(1/k^2)$, with explicit constants (I1); the sentence "uses only that arcs covering a circle have
total length $\ge2\pi$" removed (I4); the op:stability sentence softened (I5). **Proof changed** (goes back to the
referee): item 1 (bound by $\zeta'$, new estimate of $\zeta'$), item 3 (reduction), and the summary computation.

**Theorem B1.** Let $d=2$, $0\le\delta$, $0<\varepsilon$, $\delta+\varepsilon<1$, and let $H_1,\dots,H_k$ ($k\ge1$) be lines
at distances $m_j\in[0,\delta]$ from the centre whose closed $\varepsilon$-strips cover the unit circle $S^1$ (e.g. lines
with covering radius $\le\varepsilon$ in $B^2$). Write $H_j=\{\langle x,u_j\rangle=m_j\}$, $u_j=e^{\mathrm i\nu_j}$, and let
$\theta_j=\nu_j+\pi/2$ (the direction of $H_j$). Put $w_*=\arccos(\delta-\varepsilon)-\arccos(\delta+\varepsilon)$,
$\zeta'=\frac12(\arcsin(\delta-\varepsilon)+\arcsin(\delta+\varepsilon))$, and define $\eta'$ by $kw_*=\pi(1+\eta')$. Then:
1. each strip meets $S^1$ in two arcs of length $\le w_*$, centred at $\nu_j\pm\psi_j$ with $0\le\pi/2-\psi_j\le\zeta'$,
   and $0\le\zeta'\le\delta/\sqrt{1-(\delta+\varepsilon)^2}$;
2. sorting the $2k$ centres around $S^1$, consecutive centres are at distance $\le w_*$, hence each such gap is in
   $[2\pi-(2k-1)w_*,\,w_*]$;
3. for every closed arc $J\subset\mathbb R/\pi\mathbb Z$ of length $L\le\pi$,
   $\bigl|\#\{j:\theta_j\in J\}/k-L/\pi\bigr|\le2\frac{\eta'}{1+\eta'}+\frac1k+\frac{2\zeta'}\pi$;
4. $w_*\le2\varepsilon/\sqrt{1-(\delta+\varepsilon)^2}$; so if $k\varepsilon\le\frac\pi2(1+\eta)$ then
   $1+\eta'\le(1+\eta)/\sqrt{1-(\delta+\varepsilon)^2}$.

*Proof.* (1) For $x=e^{\mathrm i(\nu_j+\psi)}$, $\langle x,u_j\rangle=\cos\psi$, so $x$ is in the strip iff
$\cos\psi\in[m_j-\varepsilon,m_j+\varepsilon]$; as $m_j-\varepsilon>-1$ and $m_j+\varepsilon<1$ this is
$|\psi|\in[\arccos(m_j+\varepsilon),\arccos(m_j-\varepsilon)]$: two arcs of length $f(m_j)$,
$f(\mu)=\arccos(\mu-\varepsilon)-\arccos(\mu+\varepsilon)$, centred at $\pm\psi_j$,
$\psi_j=\frac12(\arccos(m_j-\varepsilon)+\arccos(m_j+\varepsilon))=\frac\pi2-h(m_j)$,
$h(\mu):=\frac12(\arcsin(\mu-\varepsilon)+\arcsin(\mu+\varepsilon))$.
$f$ is nondecreasing on $[0,1-\varepsilon]$ ($f'(\mu)=(1-(\mu+\varepsilon)^2)^{-1/2}-(1-(\mu-\varepsilon)^2)^{-1/2}\ge0$
as $|\mu-\varepsilon|\le\mu+\varepsilon$), so $f(m_j)\le f(\delta)=w_*$. $h$ is increasing with $h(0)=0$ ($\arcsin$ is
odd), so $0\le h(m_j)\le h(\delta)=\zeta'$. For $0\le\mu\le\delta$,
$h'(\mu)=\frac12\bigl((1-(\mu-\varepsilon)^2)^{-1/2}+(1-(\mu+\varepsilon)^2)^{-1/2}\bigr)\le(1-(\delta+\varepsilon)^2)^{-1/2}$
(again $|\mu-\varepsilon|\le\mu+\varepsilon\le\delta+\varepsilon$), so by the mean value theorem
$\zeta'=h(\delta)-h(0)\le\delta/\sqrt{1-(\delta+\varepsilon)^2}$.
(2) Let $c,c'$ be consecutive centres (no centre in the open arc from $c$ to $c'$), at arc distance $\gamma$, and let
$x$ be the midpoint of that arc. Some arc of length $\le w_*$ contains $x$; its centre lies outside the open arc
$(c,c')$, so is at distance $\ge\gamma/2$ from $x$, while it is within $w_*/2$ of $x$. Hence $\gamma\le w_*$. The $2k$
gaps sum to $2\pi$, so each is $\ge2\pi-(2k-1)w_*$.
(3) *Step 1: discrepancy of the centres.* Claim: for every closed arc $J'\subset\mathbb R/2\pi\mathbb Z$ of length
$L'\le2\pi$, the number $N_C(J')$ of centres in it (with multiplicity) satisfies
$|N_C(J')/(2k)-L'/(2\pi)|\le\frac{\eta'}{1+\eta'}+\frac1{2k}=:D$. For $L'=2\pi$ it is trivial. Otherwise use the
halving map $h_2:\mathbb R/2\pi\mathbb Z\to\mathbb R/\pi\mathbb Z$, $c\mapsto c/2$ (well defined, and it maps an arc of
length $L'<2\pi$ bijectively onto an arc of length $L'/2$). The images of the $2k$ centres are $2k$ directions in
$\mathbb R/\pi\mathbb Z$, i.e. $2k\ge2$ central lines in $\mathbb R^2$, with largest gap $G'\le w_*/2$ by (2). As
$w_*<\pi$ (difference of two values of $\arccos$), $G'/2\le w_*/4<\pi/2$, and their covering radius is
$r'=\sin(G'/2)\le\sin(w_*/4)<1$ (proof of A1). Define $\eta$ by $(1+\eta)s_{2k}=\sin(w_*/4)$. Then A1 applies with
$K=2k$, $G_\eta=w_*/2$, and $1+\eta''=2kG_\eta/\pi=kw_*/\pi=1+\eta'$; A1(3) applied to $h_2(J')$ (length $L'/2$) gives
$|N_C(J')/(2k)-(L'/2)/\pi|\le D$, the claim.
*Step 2: from centres to directions.* Match the centre $\nu_j+\psi_j$ with $\theta_j=\nu_j+\pi/2$ and $\nu_j-\psi_j$
with $\theta_j+\pi=\nu_j-\pi/2$ (mod $2\pi$): matched points are within $\zeta'$ by (1). So the multiset
$\Theta=\{\theta_j,\theta_j+\pi\}\subset\mathbb R/2\pi\mathbb Z$ satisfies $N_\Theta(J')\le N_C(J'_{+\zeta'})$ and
$N_\Theta(J')\ge N_C(J'_{-\zeta'})$ (arcs enlarged/shrunk by $\zeta'$ at both ends; an arc shrunk to nothing has count
$0\le N_\Theta$, and the bound then holds trivially), giving $|N_\Theta(J')/(2k)-L'/(2\pi)|\le D+\zeta'/\pi$. For
$J\subset\mathbb R/\pi\mathbb Z$ of length $L<\pi$ take $J'$ one lift (length $L$); $\theta_j\bmod\pi\in J$ iff exactly
one of $\theta_j,\theta_j+\pi$ lies in $J'$, so $\#\{j:\theta_j\in J\}=N_\Theta(J')$ and
$|\#/k-L/\pi|=2|N_\Theta(J')/(2k)-L/(2\pi)|\le2D+2\zeta'/\pi$; $L=\pi$ is trivial.
(4) Mean value theorem: $w_*=2\varepsilon/\sqrt{1-y^2}$ for some $y\in(\delta-\varepsilon,\delta+\varepsilon)$, and
$|y|<\delta+\varepsilon$. $\square$

*Explicit summary.* Let $k\varepsilon\le\frac\pi2(1+\eta)$, $\eta\ge0$, $x:=\delta+\varepsilon$. By (4),
$\frac{\eta'}{1+\eta'}=1-\frac1{1+\eta'}\le1-\frac{\sqrt{1-x^2}}{1+\eta}\le\frac{\eta+x^2}{1+\eta}\le\eta+x^2$ (using
$\sqrt{1-x^2}\ge1-x^2$), so (3) and (1) give
$$\text{discrepancy}\ \le\ 2\eta+2(\delta+\varepsilon)^2+\frac{2\delta}{\pi\sqrt{1-(\delta+\varepsilon)^2}}+\frac1k
\ =\ 2\eta+O(\delta)+\frac1k+O(\varepsilon^2),$$
and $\varepsilon\le\pi(1+\eta)/(2k)$, so $O(\varepsilon^2)=O(1/k^2)$ for bounded $\eta$. So **planar configurations with
all lines within $\delta$ of the centre and $k\varepsilon\le\frac\pi2(1+\eta)$ have equidistributed directions.** This
holds for every $k$. It controls the *discrepancy* of the directions (not the pencil distance $D(U)$, which for large
$k$ is not the right measure, A1 Remark (i)), and only for families in which *all* lines are within $\delta$ of the
centre; it is a $d=2$ partial answer to Open problem op:stability inside that regime.

### 2.6 Fixed $n$, near-central, all $d$ (B2). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report B2):* Remark (iii) replaced (it was false; issue 1); the converse in (e) now rescales the
base points into $B^d$ (issue 2); subsequence with a constant independence pattern (issue 3); the zone bound for
$K-1$ hyperplanes now quoted from A2(i), which covers $d=2$ elementarily (issue 4); the bound in (c) simplified
(issue 5); [GS] marked unverified (issue 6). **Proof changed** (goes back to the referee): (a)/(b) (subsequence of
constant pattern; A2(i) in place of [JP]), (c) (the bound), the converse sentence in (e).


**Theorem B2.** Let $d\ge2$, $n>d$, $K=\binom nd$, and let $P_i=\{p^i_1,\dots,p^i_n\}\subset B^d$ be $n$-point sets whose
spanned hyperplanes all pass within $\delta_i$ of the centre, $\delta_i\to0$, with $\rho(P_i)\to s_K$. Then:
- (a) for all large $i$ every $d$-subset $F$ is independent and the $K$ hyperplanes $H^i_F$ are distinct;
- (b) along any subsequence on which the normals $u^i_F$ (oriented so the offsets $m^i_F\ge0$) and the points converge,
  the limits $L_F=u_F^\perp$ are $K$ distinct central hyperplanes forming a **regular $K$-pencil** around a
  $(d-2)$-dimensional subspace $E$;
- (c) every limit point $p_k=\lim p^i_k$ lies in $E$. Consequently, for the whole sequence,
  $D((u^i_F)_F)\to0$ and $\min_E\max_k\mathrm{dist}(p^i_k,E)\to0$ (min over $(d-2)$-subspaces);
- (d) (compactness form) for every $\alpha>0$ there are $\delta_0,\eta_0>0$ (depending on $d,n,\alpha$) such that if
  $P\subset B^d$, $|P|=n$, all spanned hyperplanes are within $\delta_0$ of the centre and
  $\rho(P)\le(1+\eta_0)s_K$, then the $K$ spanned hyperplanes are distinct, their normals have $D\le\alpha$, and all
  points of $P$ lie within $\alpha$ of some $(d-2)$-subspace;
- (e) (first-order structure, converse of Lemma lem:B-lemma2-flats) in the setting of (b), write
  $p^i_k=t^i_k+s_ia^i_k$ with $t^i_k\in E$, $a^i_k\in E^\perp$, $s_i=\max_k|p^i_k-t^i_k|$ (so $\max_k|a^i_k|=1$,
  $s_i>0$, $s_i\to0$), pass to a subsequence with $a^i_k\to a_k$, and suppose for every $F$ that (H1) the limit points
  $p_k$, $k\in F$, affinely span $E$, with (unique up to scale) affine dependency $c^F$, and (H2)
  $w_F:=\sum_{k\in F}c^F_ka_k\ne0$. Then $L_F=E\oplus\mathbb Rw_F$, and the directions of the $w_F$ in the plane
  $E^\perp$ have all gaps exactly $\pi/K$ mod $\pi$. Conversely, any data $t_k\in E\cap B^d$, $a_k\in E^\perp$ satisfying
  (H1), (H2) and the regularity of the $w_F$-directions give sequences with $\rho\to s_K$: replace $t_k$ by $\lambda t_k$
  for a fixed $\lambda\in(0,1)$ (this changes neither the dependencies $c^F$ nor the $w_F$) and apply
  Lemma lem:B-lemma2-flats(iii) to the points $\lambda t_k+sa_k\in B^d$ ($s$ small).

*Proof.* (a), (b). Orient $H^i_F=\{\langle x,u^i_F\rangle=m^i_F\}$ with $0\le m^i_F\le\delta_i$. There are finitely many
patterns (which $d$-subsets are independent); pass to a subsequence on which the pattern is constant. Along a further
subsequence where the normals of the independent $F$ converge, $\mathrm{dist}(x,H^i_F)=|\langle x,u^i_F\rangle-m^i_F|\to|\langle x,u_F\rangle|$
uniformly on $B^d$ (error $\le|u^i_F-u_F|+\delta_i$); so $\rho(P_i)$ converges to the covering radius of the limit
family $\{L_F\}$ (max over $B^d$ of min over finitely many uniformly convergent functions), which is therefore $s_K$.
If (a) failed for infinitely many $i$, then along those $i$ the family $\mathcal H_{P_i}$ has at most $K-1$ members;
labelling them by $K-1$ slots (repeating if fewer) and passing to a convergent subsequence, the limit is a family of
$\le K-1$ central hyperplanes with covering radius $s_K<s_{K-1}$, contradicting A2(i) (every family of $K-1$ central hyperplanes has covering radius
$\ge s_{K-1}$; for $d\ge3$ this is [JP, Thm 1], for $d=2$ the elementary argument in A2). Likewise, if two limits $L_F=L_{F'}$ coincided, the limit family would have $\le K-1$
distinct members with covering radius $s_K$: same contradiction. So the $L_F$ are $K$ distinct central hyperplanes with
covering radius $s_K$, and by Theorem A2 (equality part, from [JP]) they form a regular pencil; its hyperplanes contain
the common $(d-2)$-subspace $E$.
(c) $p^i_k\in H^i_F$ for $F\ni k$, i.e. $\langle p^i_k,u^i_F\rangle=m^i_F$, so
$\mathrm{dist}(p_k,L_F)=|\langle p_k,u_F\rangle|\le|p_k-p^i_k|+|\langle p^i_k,u_F-u^i_F\rangle|+m^i_F\le|p_k-p^i_k|+|u_F-u^i_F|+\delta_i\to0$:
$p_k\in L_F$ for all $F\ni k$. There are $\binom{n-1}{d-1}\ge2$ such $F$ (as $1\le d-1\le n-2$), whose limits are
distinct members of the pencil; two distinct hyperplanes containing $E$ meet exactly in $E$. So $p_k\in E$. The
"whole sequence" statements follow by applying this to every subsequence (both quantities are continuous and vanish
in the limit).
(d) If not, for some $\alpha$ there are $P_i$ with $\delta_0=\eta_0=1/i$ violating the conclusion. Corollary
cor:barrier(a) gives $\liminf\rho(P_i)\ge s_K$, and $\rho(P_i)\le(1+1/i)s_K$, so $\rho(P_i)\to s_K$; by (a)–(c) the
conclusion holds for large $i$ along every subsequence, a contradiction.
(e) For large $i$ the $t^i_k$ ($k\in F$) still affinely span $E$ (an open condition), so their affine dependencies
form a line, spanned by a unit $c^{F,i}$; every limit of $c^{F,i}$ is a unit dependency of the $p_k$ ($k\in F$), hence
$\pm c^F/|c^F|$; normalise $|c^F|=1$ and choose signs so that $c^{F,i}\to c^F$. Since $\sum_kc^{F,i}_k=0$ and
$\sum_kc^{F,i}_kt^i_k=0$, the vector $\sum_kc^{F,i}_kp^i_k=s_iw^i_F$, $w^i_F:=\sum_kc^{F,i}_ka^i_k$, is a
zero-weight affine combination of points of $H^i_F$, hence parallel to $H^i_F$: $\langle w^i_F,u^i_F\rangle=0$. In the
limit $\langle w_F,u_F\rangle=0$, so $w_F\in L_F$. By (b) $E\subset L_F$, and $w_F\in E^\perp\setminus\{0\}$, so the
$(d-1)$-space $E\oplus\mathbb Rw_F$ equals $L_F$. The normal of $L_F$ in $E^\perp$ is $w_F$ rotated by $\pi/2$, and the
normals form a regular pencil, so the directions of the $w_F$ have all gaps $\pi/K$. ($s_i>0$: if all points lay in
$E$, a $(d-2)$-subspace, every $d$-subset would be dependent, contradicting (a).) $\square$

*Remarks.* (i) (e) says: **near-central configurations approaching the barrier value are, to first order, exactly the
clusters of Lemma lem:B-lemma2-flats** (base points in $E$, small lifts in $E^\perp$), and the barrier is reached iff
the $K$ vectors $w_F=\sum c^F_ka_k$ have regular directions. The moment-curve construction (Lemma lem:B-moment) is the
case $t_k=\eta(x_k,\dots,x_k^{d-2})$, $a_k=1/(\mathrm i-x_k)$, $w_F\propto e^{-\mathrm i\sum_F\theta_k}$, where
regularity becomes "the $d$-fold sums form a perfect restricted basis" (possible for $n=d+1$: the $d$-fold sums are
$S-\theta_k$; for $d=2$ the paper cites [GS, Thm 5] for impossibility when $n\ge5$: TODO verify ref. The B3 referee
confirmed by exact brute force that no perfect restricted 2-basis exists for $n=5,\dots,10$). (ii) (H1)–(H2) can fail (points collapsing at several scales); then
(e) says nothing, and I could not prove the structure without them for $d\ge3$. For $d=2$ they are not needed (B3).
(iii) For $d=3$, $n=4$: $E$ is a line and each $F$ has three points, so (H1) for all $F$ holds iff no three of the four
limit points coincide. (My earlier version, "iff at most two of the four limit points are the centre", was false. The
referee's counterexample, FLOATING POINT: four points collapsing to $(0.5,0,0)\in E$ along
$p_k=(0.5+0.3sx_k,\ s^2\mathrm{Re}\frac1{\mathrm i-x_k},\ s^2\mathrm{Im}\frac1{\mathrm i-x_k})$, $x_k=-\cot\theta_k$,
$\theta_k=(2k+1)\pi/8$, has spanned planes within $5.5\cdot10^{-3}$ of the centre at $s=0.01$ and
$\rho\to\sin(\pi/8)$, while (H1) fails for every $F$.) So collapse of several points to one off-centre point of $E$ is
compatible with the hypotheses of B2; this is the multi-scale case of Section 2.12, item 3.

### 2.7 The planar near-central value (B3). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report B3):* the facts borrowed from B2 and A1 (limit of $\rho$, covering radius of central
lines, points tend to the centre) and the chord rule are now proved inline (issue 1); "translated into $B^2$" dropped,
$sQ$ used (issue 2); liminf via a subsequence (issue 3); continuity of the largest gap proved, and the limit tuple taken
after a further subsequence (issues 4, 5); "attained in the limit" (issue 6); [GS] marked TODO verify ref (issue 7).
**Proof changed** (goes back to the referee): all of (1) and (2) are rewritten with the inlined arguments.

For a finite $Q\subset\mathbb R^2$ with $n$ distinct points let $G(Q)$ be the largest gap mod $\pi$ of the multiset of the
$\binom n2$ directions of the lines through two points of $Q$, and $G^*_n=\inf_QG(Q)$. Trivially $G^*_n\ge\pi/K$
($K$ points on a circle of length $\pi$).

**Theorem B3.** Let $d=2$, $n\ge3$, $K=\binom n2$.
1. If $P_i$ are $n$-point sets in $B^2$ whose spanned lines all pass within $\delta_i\to0$ of the centre, then
   $\liminf\rho(P_i)\ge\sin(G^*_n/2)$; and for every $Q$ ($n$ distinct points), $P_s=sQ$ (which lies in $B^2$ for small
   $s>0$) has $\rho(P_s)\to\sin(G(Q)/2)$ as $s\to0$. So $\sin(G^*_n/2)$ is the optimal limit value for near-central
   planar configurations.
2. $G^*_n=\pi/K$ iff some $n$-point set $Q$ has its $K$ line directions equally spaced mod $\pi$. If $\rho(P_i)\to s_K$
   in 1., then every subsequence of $Q_i:=(P_i-p^i_1)/\mathrm{diam}(P_i)$ has a further subsequence converging to a $Q$
   with $n$ distinct points and equally spaced directions, and $\max_k|p^i_k|\to0$.
3. $n=3$: such $Q$ exist (equilateral triangles); $n=4$: they exist (four points at angles $2\pi s/6$,
   $s\in\{0,1,2,4\}$, on a circle; Figure fig:sums of the paper).

*Facts used.* (F1) Central lines with directions $\theta_1,\dots,\theta_K$ and largest cyclic gap $G$ have covering
radius $\sin(G/2)$ in $B^2$ (A1, proof; A1 refereed). (F2) $G(\theta)=2\max_{x\in\mathbb R/\pi\mathbb Z}\min_k
\mathrm{dist}(x,\theta_k)$ (the maximum is at the midpoint of a largest gap); each $\mathrm{dist}(x,\theta_k)$ is
1-Lipschitz in $\theta_k$, so $G$ is 2-Lipschitz for the sup-distance on $(\mathbb R/\pi\mathbb Z)^K$, in particular
continuous. (F3) If lines $H^i_e=\{\langle x,u^i_e\rangle=m^i_e\}$ ($|u^i_e|=1$, $0\le m^i_e\le\delta_i\to0$; $e$ in a
finite index set) have $u^i_e\to u_e$, then
$|\,|\langle x,u^i_e\rangle-m^i_e|-|\langle x,u_e\rangle|\,|\le|u^i_e-u_e|+\delta_i$ on $B^2$, so the functions
$x\mapsto\min_e\mathrm{dist}(x,H^i_e)$ converge uniformly on $B^2$ to $\min_e\mathrm{dist}(x,u_e^\perp)$, and their
maxima over $B^2$ converge. (F4) Two lines with offsets $|m|,|m'|\le\delta$ meeting at line-angle $\theta\in(0,\pi/2]$
meet at a point $p$ with $|p|\le\delta/\sin(\theta/2)$: rotate so that the normals are
$(\cos\frac\theta2,\pm\sin\frac\theta2)$ (after possibly replacing one normal and offset by their negatives); then
$p_1\cos\frac\theta2=\frac{m+m'}2$, $p_2\sin\frac\theta2=\frac{m-m'}2$, and $|p|^2$ is a convex function of $(m,m')$ on
$[-\delta,\delta]^2$, maximal at a vertex, where it is $\delta^2/\cos^2\frac\theta2$ or $\delta^2/\sin^2\frac\theta2$;
the latter is larger as $\theta\le\pi/2$. (F5) Chord rule: $e^{\mathrm ib}-e^{\mathrm ia}=2\mathrm i\sin\frac{b-a}2
e^{\mathrm i(a+b)/2}$, so the chord through $e^{\mathrm ia},e^{\mathrm ib}$ has direction $\frac{a+b}2+\frac\pi2$ mod $\pi$.

*Proof.* (1) Pass to a subsequence along which $\rho(P_i)\to\liminf\rho(P_i)$. Let $Q_i=(P_i-p^i_1)/\mathrm{diam}(P_i)$:
$n$ distinct points (if two points of $P_i$ coincided, $P_i$ would not be an $n$-point set), the same line directions
as $P_i$ (labelled by pairs), so $G(Q_i)\ge G^*_n$. Pass to a further subsequence along which the $K$ normals
$u^i_{kl}$ of the spanned lines (oriented with offsets in $[0,\delta_i]$) converge to $u_{kl}$. Their directions
converge, so by (F2) $G(Q_i)\to\bar G$, the largest gap of the limit tuple, and $\bar G\ge G^*_n$. $\rho(P_i)$ is the
max over $B^2$ of the min over pairs of the distance to the spanned line (repeated lines do not change the min), so by
(F3) and (F1) $\rho(P_i)\to\sin(\bar G/2)\ge\sin(G^*_n/2)$. For $sQ$: the line through $sq_k,sq_l$ has the direction of
$q_kq_l$ and passes within $s\max|q|$ of the centre, so by (F3) and (F1) $\rho(sQ)\to\sin(G(Q)/2)$.
(2) "If": $G^*_n\le G(Q)=\pi/K\le G^*_n$. "Only if": let $Q_i$ be a minimising sequence, normalised by translation and
scaling to $q^i_1=0$, diameter 1 (this does not change directions). Pass to a subsequence with $Q_i\to Q$ (compactness)
and with the direction tuples converging ($(\mathbb R/\pi\mathbb Z)^K$ is compact; directions of pairs that collide in
the limit need not converge without this). By (F2) the limit tuple has largest gap $\lim G(Q_i)=G^*_n$. If two points
of $Q$ coincide, $q_k=q_l$, pick $m$ with $|q_m-q_k|\ge\frac12$ (it exists: otherwise all distances in $Q$ would be
$<1$ by the triangle inequality, while $\mathrm{diam}\,Q=1$ by continuity). The directions of $q^i_kq^i_m$ and
$q^i_lq^i_m$ both converge to the direction of $q_mq_k$ (the points converge and $|q_m-q_k|>0$), so the limit tuple
has a repeated entry, at most $K-1$ distinct values, and largest gap $\ge\pi/(K-1)>\pi/K$. So if $G^*_n=\pi/K$, the
points of $Q$ are distinct, the directions of $Q$ are the limits, and $G(Q)=\pi/K$.
Second claim. Let $\rho(P_i)\to s_K$ and take any subsequence. Apply the argument of (1) to it (without the first
step): along a further subsequence $\rho(P_i)\to\sin(\bar G/2)$, so $\bar G=\pi/K$, i.e. the limit tuple of the $Q_i$ is
equally spaced; the collision argument just given (with this $Q_i$, diameter 1, $q^i_1=0$) shows that a limit $Q$ of a
further subsequence has distinct points, so its directions are the limit tuple. Points to the centre: the limit
directions are $K$ distinct values spaced $\pi/K$, so two spanned lines through $p^i_k$ (e.g. those through
$p^i_l$ and $p^i_m$, $l\ne m$, which exist as $n\ge3$) eventually meet at line-angle $\ge\pi/(2K)$, and by (F4)
$|p^i_k|\le\delta_i/\sin(\pi/(4K))\to0$. As every subsequence has a further subsequence along which
$\max_k|p^i_k|\to0$, this holds for the whole sequence.
(3) Equilateral: directions $0,\pi/3,2\pi/3$. Four points $e^{\mathrm i\pi s/3}$, $s\in\{0,1,2,4\}$: by (F5) the chord
directions are $\frac\pi6(s+s')+\frac\pi2$; the six pair sums $1,2,4,3,5,6$ are all residues mod 6, so the directions are
equally spaced with gap $\pi/6=\pi/K$. $\square$

So **Corollary cor:barrier(a) is attained in the limit ($\delta_i\to0$, $\rho\to s_K$) by near-central configurations
for $(d,n)=(2,n)$ iff an $n$-point set with $\binom n2$ equally spaced directions exists** (it cannot be attained by a
single configuration with all lines through the centre: then all points are collinear and $\rho=1$). For concyclic $Q$
this is a perfect restricted 2-basis of $\mathbb Z_{K}$ (via F5); the paper cites [GS, Thm 5] for its impossibility for
$n\ge5$ (TODO verify ref); the referee's exact brute force over subsets of $\mathbb Z_K$ found none for $n=5,\dots,10$
(and found $\{0,1,2\}$, $\{0,1,2,4\}$ for $n=3,4$). For general $Q$ I could not prove non-existence. Idea for $n=5$ (not
carried out): such a $Q$ has no three collinear points, so lies on a unique non-degenerate conic; for an ellipse,
parabola or hyperbola the chord directions are a projective image of sums (resp. products) of parameters, which turns
existence into an explicit algebraic system.

### 2.8 Planar clusters, $n=5,6,7$ (B4). FLOATING POINT

`directions_d2.py` (multistart Nelder–Mead, 60 starts) and `polish_d2.py` (SLSQP on the epigraph form) give:

| $n$ | $K$ | best $KG(Q)/\pi$ found, general $Q$ | best concyclic ($=K/p_2(n)$ if optimal) |
|---|---|---|---|
| 3 | 3 | 1.000000 | 1.000000 |
| 4 | 6 | 1.000000 | 1.000000 |
| 5 | 10 | **1.0903881** (7 active gaps) | 1.111111 ($=10/9$) |
| 6 | 15 | **1.1236102** (9 active gaps) | 1.153846 ($=15/13$) |
| 7 | 21 | 1.1340454 (local; search not converged) | 1.235295 |

Two observations (both FLOATING POINT, upper bounds only for $G^*_n$): (i) no $Q$ with equally spaced directions was
found for $n=5,6,7$; so presumably $G^*_n>\pi/K$ and Corollary cor:barrier(a) is **not sharp** for $d=2$, $n\ge5$:
near-central configurations then stay a fixed factor above $s_K$ (Conjecture B4). (ii) **Non-concyclic clusters beat
all concyclic ones** for $n=5,6,7$; for $n=5$ this gives, via B3(1), $\lambda_2(5)\le\sin(1.0903881\,\pi/20)
\approx0.170442$, below the Construction Theorem's $\sin(\pi/18)\approx0.173648$ (if $p_2(5)=9$, which the concyclic
search suggests; not checked against the literature). So for $d=2$ "other angles" (other clusters) do better than
additive bases — a FLOATING POINT answer to the question raised after Main Theorem (b) for fixed $n$; whether this
persists asymptotically (i.e. beats $\sigma_2$) is open. The best $n=5$ set (normalised $q_1=0$, $q_2=(1,0)$):
$(0.68680786,0.11168895)$, $(0.13416662,-0.47724809)$, $(0.61920652,-0.87359838)$. An exact certificate would need
exact arithmetic (not done).

### 2.9 Translated pencils lose, $d=2$ (B5). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report B5):* "worse by at least the factor" (I2); the liminf clause proved, with $a$ fixed (I3);
"second derivative $\le0$" and concavity on $[0,1]$ by continuity (I4); the false monotonicity sentence removed and
replaced by the referee's computation of $J$ (I1); caveats added to "Relevance" (I5). **Proof changed** (goes back to
the referee): the concavity step and the new liminf paragraph.


**Proposition B5.** Let $0\le a\le a_0<1$, $q\in B^2$ with $|q|=a$, and let $\ell_1,\dots,\ell_K$ be lines through $q$
with covering radius $r$ in $B^2$. Let $m_0=\sqrt{1-a_0^2}$, $L=a+a^2/(2m_0)$, $\tau=\pi r/(2m_0)$. If
$r\le m_0/4$ and $L\tau\le m_0/2$, then
$$2Kr\,(1+\epsilon(r))\ \ge\ \int_0^\pi M(\varphi)\,d\varphi\ =\ \int_0^\pi\sqrt{1-a^2\sin^2\psi}\,d\psi+2a\ \ge\ \pi+(4-\pi)a,$$
where $M(\varphi)=\sqrt{1-a^2\sin^2(\varphi-\varphi_q)}+a|\cos(\varphi-\varphi_q)|$ and
$1+\epsilon(r)=(1+4L\tau/m_0)/\sqrt{1-4r^2/m_0^2}$ (it depends on $a,a_0,r$). In particular, for fixed $a\in[0,1)$ and
families of $K$ concurrent lines through points $q_K$ with $|q_K|=a$, of covering radius $r_K$, $K\to\infty$:
$\liminf Kr_K\ge\frac12J(a)\ge\frac\pi2+(2-\frac\pi2)a$, where $J(a)=\int_0^\pi M$: a pencil through a point at distance
$a$ from the centre is asymptotically worse than the central pencil by **at least** the factor $1+(\frac4\pi-1)a$ (and
by at least $J(a)/\pi$).

*Proof.* For a direction $\varphi\in\mathbb R/\pi\mathbb Z$ the chord of $B^2$ through $q$ in direction $\varphi$ has
endpoints $q+s_\pm e(\varphi)$ with $s_\pm=-a\cos\psi\pm\sqrt{1-a^2\sin^2\psi}$, $\psi=\varphi-\varphi_q$ (solve
$|q+se|=1$); the farther endpoint $x_\varphi$ is at distance $M(\varphi)=\max|s_\pm|$ from $q$. Its distance to
$\ell_j$ (direction $\theta_j$) is $M(\varphi)\sin d(\varphi,\theta_j)$. So $I_j=\{\varphi:M(\varphi)\sin
d(\varphi,\theta_j)\le r\}$ (closed) cover $\mathbb R/\pi\mathbb Z$, and $\int_0^\pi M\le\sum_j\int_{I_j}M$.
$M\ge\sqrt{1-a^2}\ge m_0$, and $M$ is $L$-Lipschitz ($|\frac d{d\psi}\sqrt{1-a^2\sin^2\psi}|=\frac{a^2|\sin\psi\cos\psi|}{\sqrt{1-a^2\sin^2\psi}}\le\frac{a^2}{2m_0}$,
and $a|\cos\psi|$ is $a$-Lipschitz). Fix $j$, let $T=\max\{d(\varphi,\theta_j):\varphi\in I_j\}$, attained at $\varphi^*$.
As $\sin T\ge2T/\pi$ and $M(\varphi^*)\sin T\le r$: $T\le\tau$. Then $M(\varphi^*)\ge M(\theta_j)-L\tau=:m-L\tau\ge m_0/2>0$, so
$\sin T\le r/(m-L\tau)\le2r/m_0\le\frac12$ and $T\le\arcsin(r/(m-L\tau))$. On $I_j\subset[\theta_j-T,\theta_j+T]$,
$M\le m+L\tau$, so, using $\arcsin x\le x/\sqrt{1-x^2}$,
$\int_{I_j}M\le2(m+L\tau)\arcsin\frac r{m-L\tau}\le2r\frac{m+L\tau}{m-L\tau}\frac1{\sqrt{1-4r^2/m_0^2}}\le2r(1+\epsilon(r))$,
since $\frac{m+L\tau}{m-L\tau}=1+\frac{2L\tau}{m-L\tau}\le1+\frac{4L\tau}{m_0}$. Summing over $j$ gives the first
inequality. The integral: $\int_0^\pi a|\cos\psi|d\psi=2a$. Let $g(a)=\int_0^\pi\sqrt{1-a^2\sin^2\psi}\,d\psi+2a-\pi$.
For fixed $\psi$, $a\mapsto h:=\sqrt{1-a^2\sin^2\psi}$ is concave on $[0,1)$ (second derivative
$-\sin^2\psi/h-a^2\sin^4\psi/h^3\le0$) and continuous on $[0,1]$, hence concave on $[0,1]$; so $g$ is concave,
$g(0)=0$ and $g(1)=2+2-\pi$; hence $g(a)\ge(4-\pi)a$.
Liminf. Take $a_0=a$. If $r_K\ge c>0$ along a subsequence, $Kr_K\to\infty$ there. Otherwise $r_K\to0$ along the
subsequence considered, so eventually $r_K\le m_0/4$ and $L\tau=L\pi r_K/(2m_0)\le m_0/2$, and $\epsilon(r_K)\to0$ ($a,a_0$
fixed); the display gives $Kr_K\ge J(a)/(2(1+\epsilon(r_K)))\to J(a)/2$. So every subsequence has $\liminf\ge J(a)/2$.
$\square$

*About $J$* (referee's computation, FLOATING POINT, mpmath 30 digits): $J(a)=\int_0^\pi\sqrt{1-a^2\sin^2\psi}\,d\psi+2a$
is concave but **not monotone**: $J(0)=\pi$, maximum $\approx4.15667$ at $a\approx0.83786$, $J(1)=4$, and $J(a)>4$ on
$(0.5615,1)$. The linear bound $\pi+(4-\pi)a$ is strict for $0<a<1$. The referee also found (FLOATING POINT, $K=1000$,
$a=0,0.3,0.7,0.9$) that directions with density proportional to $M$ give $Kr\approx J(a)/2$, so $J/\pi$ is probably the
sharp asymptotic factor (not proved: needs an upper-bound construction with error terms).

Relevance: a shrinking cluster at a point $q$ (Lemma lem:B-lemma2-flats(iii) with $o=q$; in $d=2$ the limit flats are
lines through $q$) has limit lines through $q$, so B5 bounds its limit value below, provided (a) the limit value is the
covering radius of the limit lines, which needs Lemma lem:B-lemma2-flats(ii) (uniform convergence on $B^2$) and the
continuity of max-min under uniform convergence, and (b) $|q|\le a_0<1$ and the smallness conditions hold, or the
asymptotic form is used. Boundary points ($a=1$) are **not** covered (the error term needs $a_0<1$), and $J$ shows that
for $a\in(0.5615,1)$ the lower bound $J(a)/2$ exceeds the value $J(1)/2=2$ the formula gives at the boundary.
So the sentence "the boundary triangles of Remark rem:boundary are an accident of small $K$" remains a HEURISTIC; B5
proves it only for pencils through points at distance $\le a_0<1$.

### 2.10 A sharper barrier (C1). REFEREED (accept, 2026-12-04), cosmetic fixes applied

*Fixes applied (referee report C1, all cosmetic, no proof change):* counting convention stated; (A) needed only for small
$\delta$; "implies Conjecture conj:asymp" replaced by "gives the lower bound in conj:asymp", with the conditions.


**Proposition C1.** Let $d\ge2$, $n_i\to\infty$, $P_i\subset B^d$ with $n_i$ points. Hyperplanes are counted as distinct
members of $\mathcal H_{P_i}$ (counting $d$-subsets instead only strengthens the hypotheses). Suppose (A) for every
sufficiently small $\delta>0$ at most $o(n_i^d)$ spanned hyperplanes of $P_i$ are at distance $>\delta$ from the centre, and (B) for some $c\in(0,1)$
at most $o(n_i^{d/2})$ are at distance $>1-c$. Then $\liminf_in_i^d\rho(P_i)\ge\frac\pi2d!$. Condition (B) holds if at
most $o(\sqrt{n_i})$ points of $P_i$ have norm $>1-c$.

*Proof.* Let $\varepsilon_i=\rho(P_i)$, $C_*=\liminf n_i^d\varepsilon_i$, assumed finite; pass to a subsequence with
$n_i^d\varepsilon_i\to C_*$, so $\varepsilon_i\le(C_*+1)n_i^{-d}\to0$. Fix $\delta\in(0,1-c)$; for large $i$,
$\varepsilon_i<\min(c,1-\delta)$. As in the proof of Proposition prop:nearcentral: slabs with $m-\varepsilon\ge1$ meet
$S^{d-1}$ in at most a point and may be discarded; every other slab meets $S^{d-1}$ in a spherical segment of width
$w(m)$, where $w(m)=f(m)$ for $m\le1-\varepsilon$, $f$ is nondecreasing on $[0,1-\varepsilon]$, and
$w(m)\le2\arcsin\sqrt\varepsilon$ for all $m$. Split the remaining slabs into near ($m\le\delta$), middle
($\delta<m\le1-c$) and far ($m>1-c$), with counts $k_1\le K_i$, $k_2=o(n_i^d)$ by (A), $k_3=o(n_i^{d/2})$ by (B). As
$\delta<1-c\le1-\varepsilon_i$, near widths are $\le f(\delta)$ and middle widths $\le f(1-c)$. By [GKP, Cor 1.15],
$\pi\le K_if(\delta)+k_2f(1-c)+k_3\cdot2\arcsin\sqrt{\varepsilon_i}$. By the mean value theorem
$f(\mu)\le2\varepsilon/\sqrt{1-(\mu+\varepsilon)^2}$ for $\mu+\varepsilon<1$; so the middle term is
$o(n_i^d)\cdot O(n_i^{-d})=o(1)$ (as $1-c+\varepsilon_i\le1-c/2$ eventually), and the far term is
$\le\pi k_3\sqrt{\varepsilon_i}=o(n_i^{d/2})O(n_i^{-d/2})=o(1)$ ($2\arcsin y\le\pi y$). Hence
$2K_i\varepsilon_i\ge(\pi-o(1))\sqrt{1-(\delta+\varepsilon_i)^2}$, and with $n_i^d/K_i\to d!$,
$C_*\ge\frac\pi2d!\sqrt{1-\delta^2}$. Let $\delta\to0$. For the last claim: a hyperplane at distance $>1-c$ contains
only points of norm $>1-c$, so it is spanned by $d$ of them: at most $\binom{a_i}d=o(n_i^{d/2})$ if $a_i=o(\sqrt{n_i})$. $\square$

Compared with Corollary cor:barrier(b) (which needs $o(n^{d/2})$ hyperplanes beyond $\delta$), C1 needs only a
**vanishing fraction** beyond $\delta$; the $n^{d/2}$ count is needed only for nearly tangent hyperplanes. So the
conclusion of Open problem op:stability ("apart from a vanishing fraction, tend to a pencil through the centre"),
together with "few nearly tangent hyperplanes", **gives the lower bound in Conjecture conj:asymp**, provided (i) the
conclusion gives (A) for every small fixed $\delta$ (i.e. the convergence of the non-exceptional hyperplanes is
uniform over them), and (ii) it is applied to sets with $\rho(P_i)=\lambda_d(n_i)(1+o(1))$; the upper bound must come
from elsewhere.

### 2.11 Heights near Bang's bound (D1, D2). REFEREED (accept with fixes, 2026-12-04), fixes applied

*Fixes applied (referee report D):* D1: the interval fact proved inline (1); the equation reference made explicit (2);
two false commentary claims removed and corrected (6, 7); the $1+\frac1{600}$ bound cited (5). D2: restated as an
identity for the pencil family with a maximising $v$ (3), $\mathrm{cov}=s_K$ proved (4), and the "Consequence" now
rests on a proved limit statement D2(iii) (8). **Proofs changed** (go back to the referee): D1 (inline interval fact),
D2 (restatement, (i) and (iii) new).


Setting of Lemma lem:heights: $d\ge2$, $n>d$, $P\subset B^d$, $\varepsilon=\rho(P)$, $K\varepsilon\le1+\eta$, $v$ from
Lemma lem:tilt (either sign), $t_p=\langle p,v\rangle$. Let $c$ be a median of the $t_p$ ($\ge n/2$ heights on each side,
inclusive), $g(\tau)=1-\sqrt{1-\tau^2/4}\ \ge\tau^2/8$ for $0<\tau\le2$, and
$\theta(\tau)=\dfrac{\eta}{(1+\eta)(1-2^{1-d})\,g(\tau)}$.

**Proposition D1.** For $0<\tau\le2$, $\beta_+=\frac1n\#\{p:t_p\ge c+\tau\}$ satisfies
$(1-2^{1-d})\,(1-(1-\beta_+)^d)\,g(\tau)\le\eta/(1+\eta)$; hence, if $\theta(\tau)<1$,
$\beta_+\le\frac{\theta}{d(1-\theta)}$ and $\beta_+\le\frac1d\log\frac1{1-\theta}$. The same holds for
$\beta_-=\frac1n\#\{p:t_p\le c-\tau\}$. So all but a fraction $\frac{2\theta}{d(1-\theta)}$ of the points lie in the slab
$\{|\langle x,v\rangle-c|<\tau\}$.

*Proof.* $A=\{t_p\le c\}$ ($|A|\ge n/2$), $B=\{t_p\ge c+\tau\}$, $|B|=m=\beta_+n$, disjoint. If an independent $F$ meets
both, then all $t_p$, $p\in F$, lie in an interval of length $2\sin\psi_{H(F)}$: with $H=H(F)=\{\langle x,u_H\rangle=m_H\}$,
$\psi=\psi_H$, write $v=\cos\psi\,u_H+\sin\psi\,w$ with $w\perp u_H$ a unit vector; each $p\in F$ is $m_Hu_H+y$ with
$y\perp u_H$, $|y|\le\sqrt{1-m_H^2}\le1$, so $t_p=m_H\cos\psi+\sin\psi\langle y,w\rangle\in[m_H\cos\psi-\sin\psi,\,
m_H\cos\psi+\sin\psi]$. As two of these heights differ by $\ge\tau$, $\sin\psi\ge\tau/2$ and
$\kappa_{H(F)}=1-\cos\psi\ge g(\tau)$. A dependent $F$ counts $1\ge g(\tau)$ in \eqref{eq:alld-tilt} (the paper's
display in the proof of Lemma lem:heights: \eqref{eq:tilt} of Lemma lem:tilt combined with $K-1/\varepsilon\le
\eta K/(1+\eta)$, which follows from $K\varepsilon\le1+\eta$). So $g(\tau)N_{AB}\le\eta K/(1+\eta)$, $N_{AB}$ the number of $d$-subsets meeting $A$ and $B$.
With $C(x)=\binom xd$ and Pascal's rule, $N_{AB}=[C(n)-C(n-m)]-[C(n-|A|)-C(n-|A|-m)]
=\sum_{j=1}^m\bigl[\binom{n-j}{d-1}-\binom{n-|A|-j}{d-1}\bigr]$. As $n-|A|-j\le(n-j)/2$ and
$\binom{y'}{d-1}\le(y'/y)^{d-1}\binom y{d-1}$ for $0\le y'\le y$, each bracket is $\ge(1-2^{1-d})\binom{n-j}{d-1}$, so
$N_{AB}\ge(1-2^{1-d})[C(n)-C(n-m)]\ge(1-2^{1-d})K[1-(1-m/n)^d]$ (as $\binom{n-m}d/\binom nd\le(1-m/n)^d$). This is the
first claim. Then $1-(1-\beta)^d\ge1-e^{-d\beta}\ge\frac{d\beta}{1+d\beta}$ gives both bounds. For $\beta_-$ use $-v$. $\square$

Comparison (commentary, not part of D1): Chebyshev with Lemma lem:heights gives a fraction
$\le\frac{4\eta}{(1+\eta)\tau^2}$ outside $\{|t-m_0|<\tau\}$ ($m_0$ the mean). For small $\eta$ the ratio of the D1 bound to
this is $\approx\tau^2/(2d(1-2^{1-d})g(\tau))$. For small $\tau$ ($g\approx\tau^2/8$) this is $\approx4/(d(1-2^{1-d}))$: D1 is better by a
factor $\approx d/4$ for large $d$ and worse for $d\le4$; for $\tau$ near 2 the ratio is smaller (referee, FLOATING POINT:
$0.889$ for $d=3$, $0.571$ for $d=4$ at $\tau=2$), so the comparison depends on $\tau$; and the two slabs have different
centres (median $c$ versus mean $m_0$), so it is only heuristic. The gain comes from using the *range* of each $d$-subset
(one outlier forces a tilt $\ge g(\tau)$) instead of its variance. Tails remain quadratic in $1/\tau$ for small $\tau$:
the method uses only the tilt budget, which a set of $\beta n$ outliers at height $\tau$ with $\beta\approx\eta/(d\tau^2)$
does not violate.

Range of relevance. $K\rho(P)\ge1+\frac1{600}$ always (Proposition prop:alld = Main Theorem (a) of the paper), so
$\eta\ge\frac1{600}$. Lemma lem:heights is vacuous for $\eta\ge\frac13$ (population variance of numbers in $[-1,1]$ is
$\le1$). D1 is **not** restricted that way: $\theta(\tau)<1$ iff $\eta/(1+\eta)<(1-2^{1-d})g(\tau)$, and $g(2)=1$, so for
$\tau$ near 2 every $\eta<2^{d-1}-1$ is allowed. Example (referee, FLOATING POINT): $\eta=\frac\pi2-1$, $d=20$, $\tau=1.6$
($g=0.4$, $\theta\approx0.909$): at most $\approx24\%$ of the points have $|t_p-c|\ge1.6$. This is weak but not vacuous at
the conjectured value. (An earlier version of these notes claimed the opposite; that was wrong.)

**Lemma D2.** Let $d\ge2$, $K\ge2$, and let $q_1,\dots,q_K$ be the normals of a regular $K$-pencil in the plane
$\Pi=\mathrm{span}(e_1,e_2)$. Then
- (i) $\mathrm{cov}(q_1,\dots,q_K)=s_K$, so the closed $s_K$-slabs around the hyperplanes $q_j^\perp$ cover $B^d$;
- (ii) $\max_{|v|=1}\sum_j|\langle q_j,v\rangle|=1/s_K$, and the maximisers are exactly the unit $v=e(\varphi)\in\Pi$
  with $\varphi\equiv\frac{\pi}{2K}+\frac\pi2\pmod{\pi/K}$ (in the parametrisation of the proof). So for the family
  $\{q_j^\perp\}$ with $\varepsilon=s_K$, the inequality $\sum_j|\langle q_j,v\rangle|\ge1/\varepsilon$ of Lemma lem:bang
  holds only for maximising $v$, and then with equality, and the tilts $\kappa_j=1-|\langle q_j,v\rangle|$ satisfy the
  identity $\sum_j\kappa_j=K-1/s_K$ (the analogue of \eqref{eq:tilt} with $A_{\rm dep}=0$, with equality);
- (iii) let $P_r$ be $n$-point sets in $B^d$, $K=\binom nd$, all of whose $d$-subsets $F$ are independent, such that
  $\rho(P_r)\to s_K$ and, for a bijection $F\mapsto j(F)$, the normals $u^r_F\to\pm q_{j(F)}$. Then for any $v_r$ as in
  Lemma lem:tilt, the slack of \eqref{eq:tilt}, $\bigl(K-1/\rho(P_r)\bigr)-\sum_F\kappa_{H(F)}$, tends to $0$.
  (Such sequences exist, e.g. $d=2$: $P_s=sQ$, $s\to0$, with $Q$ an equilateral triangle, or the four points of B3(3);
  by B3(1) $\rho\to s_K$, and the normals converge to a regular pencil.)

*Proof.* (i) is the converse part of A2(i) (proved there, all $d$). (ii) Write $v=z+z'$ with $z\in\Pi$, $z'\perp\Pi$;
$\sum_j|\langle q_j,v\rangle|=\sum_j|\langle q_j,z\rangle|=|z|\,S(z/|z|)$ ($z\ne0$), with $S(e(\varphi))=
\sum_j|\cos(\varphi-j\pi/K)|$. The angles $\varphi+\frac\pi2-\frac{j\pi}K$ mod $\pi$ form $\{\beta+i\pi/K:0\le i<K\}
\subset[0,\pi)$ with $\beta\in[0,\pi/K)$, and $|\cos x|=|\sin(x+\pi/2)|$, so
$S=\sum_{i}\sin(\beta+i\pi/K)=\mathrm{Im}\bigl(e^{\mathrm i\beta}\frac{1-e^{\mathrm i\pi}}{1-e^{\mathrm i\pi/K}}\bigr)
=\mathrm{Im}\frac{\mathrm ie^{\mathrm i(\beta-\pi/(2K))}}{\sin(\pi/(2K))}=\frac{\cos(\beta-\pi/(2K))}{\sin(\pi/(2K))}$
(using $1-e^{\mathrm i\pi/K}=-2\mathrm i\sin\frac\pi{2K}e^{\mathrm i\pi/(2K)}$), with maximum $1/s_K$ exactly at
$\beta=\pi/(2K)$. So the sum is $\le|z|/s_K\le1/s_K$, with equality iff $|z|=1$ (i.e. $v\in\Pi$) and $\beta=\pi/(2K)$.
Hence a unit $v$ has $\sum_j|\langle q_j,v\rangle|\ge1/s_K$ iff it is such a maximiser, and then
$\sum_j\kappa_j=K-\sum_j|\langle q_j,v\rangle|=K-1/s_K$.
(iii) All $F$ are independent, so $A_{\rm dep}=0$ and the slack equals $\sum_F|\langle u^r_F,v_r\rangle|-1/\rho(P_r)\ge0$
by the choice of $v_r$ in Lemma lem:tilt. And $\sum_F|\langle u^r_F,v_r\rangle|\le\sum_F|\langle q_{j(F)},v_r\rangle|+
\sum_F|u^r_F\mp q_{j(F)}|\le1/s_K+o(1)$ by (ii). As $1/\rho(P_r)\to1/s_K$, the slack tends to $0$. $\square$

Consequence (commentary): by D2(iii), any argument using only Bang's sign lemma and the tilt budget is asymptotically
tight on sequences approaching a regular pencil with $\rho\to s_K$, so it cannot detect the zone-theorem optimum or its
structure. Stability at the conjectured value must come from the zone theorem / [GKP] side (Sections 2.1–2.10).

### 2.12 What I could not prove (open)
1. A quantitative out-of-plane rate in A2 for $d\ge3$ (conjecture Z$_q$: tilts $O(\sqrt\eta)$; FLOATING POINT A4).
   Possible route: a quantitative version of [JP, Lemma 5] in their equality argument, or a stability form of the
   one-dimensional lemma behind [GKP, Thm 1.3] (if a trigonometric polynomial of degree $n$ with $|T|\le T(0)$ has a
   zero within $(1+\eta)\pi/(2n)$ of $0$, then $T$ is close to $T(0)\cos nt$).
2. Zone stability uniform in $K$ for $d\ge3$ ("all but $O(\eta)K$ normals near a great circle, with small
   discrepancy"); B1 does this for $d=2$ only.
3. B2 without (H1)–(H2) for $d\ge3$ (multi-scale collapse of the points).
4. Non-existence of $n$-point planar sets with equally spaced directions for $n\ge5$ (B3/B4).
5. Anything in the regime of Open problem op:stability with far hyperplanes, beyond C1 and B5.

---

## 3. (c) The unified picture

**Candidate principle (P).** *Near the optimum, coverings of $B^d$ by $K$ equal slabs whose middle hyperplanes are
(nearly) central look like regular pencils: the zone theorem is rigid.* Precisely, the zone theorem has a unique
equality case, the regular pencil ([JP], **proved**), and it is stable: qualitatively in all $d$ (A2, **proved**),
quantitatively in $d=2$ (A1, B1, **proved**), quantitatively in $d\ge3$ (Z$_q$, **conjectural**, FLOATING POINT A4).

Under (P) the four parts of the paper are one phenomenon:

1. **Zone theorem (2).** Lower bound $\sin(\pi/(2k))$ for $k$ central hyperplanes ([JP]); equality exactly for the
   regular pencil ([JP], **proved**, quoted in A2); near-equality forces near-pencils (A1, A2, A3: **proved**; rate in
   $d\ge3$ **conjectural**).
2. **Near-central barrier (3).** Corollary cor:barrier says configurations with hyperplanes tending to the centre obey
   the zone bound in the limit. With (P) one gets the *structure* of the equality cases: for fixed $n$, a configuration
   approaching the barrier is a near-regular pencil of all $K$ spanned hyperplanes around a central $(d-2)$-flat $E$,
   with all points near $E$ (B2(a)–(d), **proved**); quantitatively and uniformly in $n$ for $d=2$ (B1, **proved**).
   The barrier itself extends to configurations with a vanishing fraction of non-central hyperplanes and few nearly
   tangent ones (C1, **proved**).
3. **Moment-curve construction (1).** B2(e) (**proved**, under (H1)–(H2)) is the converse of Lemma lem:B-lemma2-flats:
   every near-central configuration approaching the barrier is, to first order, a cluster near $E$ with lifts $a_k$,
   and its hyperplanes are $E\oplus\mathbb Rw_F$; the barrier value is reached iff the directions of the
   $w_F=\sum c^F_ka_k$ are regular. The moment curve is the choice of base points and lifts that turns $w_F$ into
   $e^{-\mathrm i\sum_F\theta_k}$, so regularity becomes "perfect restricted additive basis" and the near-optimal value
   becomes $\sin(\pi/(2p_d(n)))$. Additive bases are therefore the arithmetic shadow of (P) *within one family of
   clusters*; B4 (FLOATING POINT) shows that for $d=2$, fixed $n\ge5$, other clusters do better than this family, so the
   additive-basis reduction is a construction, not a consequence of (P).
4. **Simplex conjecture (4).** For $n=d+1$, $K=d+1$ and a perfect basis exists, so the barrier value
   $\sin(\pi/(2(d+1)))$ is attained in the limit by the extremal pencil (Corollary cor:simplex). Conjecture conj:simplex
   says nothing beats it. Proposition prop:window is a *local* instance of (P) for $d=3$ with a quantitative
   neighbourhood that also allows offsets (**proved** in the paper); B2(d) is the qualitative version in all $d$ for
   near-central simplices: near-central simplices with $\rho\le(1+\eta_0)s_{d+1}$ are near the extremal pencil
   (**proved**). Combining (P) with prop:window-type estimates for offsets is how one could hope to prove
   conj:simplex for $d=3$ near the centre with explicit constants (**conjectural**). But (P) cannot be the whole story
   for simplices: for $d=2$ two of the three equality cases (equilateral triangle, boundary triangles) are *not* near
   central pencils (Section 4), so a global proof must also handle far hyperplanes.
5. **Asymptotics (Conjecture conj:asymp, Open problem op:stability).** (P) plus "near-optimal configurations are
   near-central in the sense of C1(A)–(B)" would give conj:asymp (C1, **proved** implication); the near-centrality
   itself is **open**. B5 (**proved**, $d=2$, refereed) shows that translating the pencil to a point at distance $a<1$ costs at least a factor $1+(\frac4\pi-1)a$, which
   supports dropping "possibly translated" for $n\to\infty$.
6. **Bang side.** D2 (**proved**) shows why the tilt-budget method (Main Theorem (a)) is structurally blind to (P): the
   regular pencil is an equality case of Bang's sign lemma. So the $1+\frac1{600}$ argument and the barrier argument
   live on different sides of the picture; D1 is the stability statement on the Bang side, useful only far from the
   conjectured value.

---

## 4. (d) Test cases where the picture could fail

1. **The square** ($d=2$, $n=4$, Remark rem:square): $\rho=h\approx0.2527<s_6\approx0.2588$, lines in two parallel
   pairs plus the diagonals: not near any pencil, and better than every near-central configuration (B3:
   $\sin(G^*_4/2)=s_6$). So (S) is **false for fixed $n$** without near-centrality, and the near-central hypothesis in
   B1–B3 cannot be removed. On the asymptotic scale it is poor ($n^2\rho\approx4.044>\pi$).
2. **Triangles** ($d=2$, $n=3$): three optimal shapes; only the central cluster is a central pencil. The equilateral
   triangle has regular directions but offsets $\frac12$ ("translated" in the sense of offsets, not concurrent); the
   boundary triangles converge to a *non-regular* pencil through a boundary point. Any spanned stability statement for
   fixed $n$ must allow these; B5 suggests (HEURISTIC; B5 does not cover boundary points) they are small-$K$ accidents.
3. **Planar clusters $n=5,6,7$** (B4, FLOATING POINT): no cluster with equally spaced directions found; the best
   clusters are not concyclic and beat the additive-basis clusters. If $G^*_n>\pi/K$, then for these $n$ the
   near-central value is strictly above the barrier, and near-optimal configurations (for fixed $n$) need not be
   near a *regular* pencil at all — only near the optimal cluster's direction set (largest gap $\approx1.09\pi/K$
   for $n=5$, with 7 of 10 gaps equal). So (S) with "regular" fails for fixed $n\ge5$ even within the near-central
   regime (the conclusion of B2 is then vacuous because its hypothesis $\rho\to s_K$ is never met).
   Asymptotically ($n\to\infty$) the question is whether the best clusters have largest gap $(1+o(1))\pi/K$, which is
   the question $\sigma_2=\frac12$ generalised to non-concyclic clusters; open.
4. **Far hyperplanes.** Adding $m=o(n)$ arbitrary points to a near-optimal $P_n$ does not increase $\rho$ and changes
   $n^d$ by a factor $(1+m/n)^d\to1$, but creates $\approx(dm/n)K$ arbitrary hyperplanes. So "apart from a vanishing
   fraction" is necessary in (S), and statements like "all but $o(n^{d/2})$ hyperplanes are near the centre" are
   false for near-optimal sequences (for $d\ge3$ even one added point creates $\binom n{d-1}\gg n^{d/2}$). (Caveat: this
   shows near-optimality is preserved only relative to $\liminf_nn^d\lambda_d(n)$ if $\lim$ exists; Open problem
   op:limit.) This is why C1 is phrased with $o(n^d)$ at distance $>\delta$.
5. **Nearly tangent hyperplanes / boundary clusters.** A slab at distance $\approx1-\varepsilon$ covers a segment of width
   up to $2\arcsin\sqrt\varepsilon\gg\varepsilon$. Configurations with many tiny clusters at boundary points could in
   principle exploit this; C1(B) excludes them by hypothesis, and B5 shows a single pencil through a point at distance
   $a\le a_0<1$ loses at least the factor $J(a)/\pi$ (boundary points $a=1$ are not covered by B5), but mixtures are not
   controlled. This is the most likely place for (S)/conj:asymp to fail, if they fail.
6. **Degenerate clusters in $d\ge3$.** Points collapsing at several scales (B2(e) hypotheses (H1)–(H2) failing), e.g.
   a tetrahedron shrinking to the centre with a nondegenerate shape: then the limit planes are parallel to the facets
   and not a pencil, so by [JP] such a sequence cannot approach $s_4$ (it is covered by B2(b)); but sequences mixing
   scales are not analysed.

---

## 5. Suggestions for the paper

- **Worth adding (in my view): Proposition C1** as a strengthening of Corollary cor:barrier(b) (three-line change to
  its proof), and a **reformulation of Open problem op:stability** along these lines:
  > *Stability.* Let $P_n$ be $n$-point sets with $n^d\rho(P_n)\to\liminf_mm^d\lambda_d(m)$. (i) For every $\delta>0$,
  > are all but $o(n^d)$ spanned hyperplanes within $\delta$ of the centre, and, for some $c>0$, all but $o(n^{d/2})$
  > within $1-c$? By [C1] a positive answer implies Conjecture conj:asymp. (ii) If so, do the normals of all but $o(n^d)$
  > spanned hyperplanes approach a great circle, with equidistributed directions? For $d=2$ (ii) follows from (i)
  > [B1]; for $d\ge3$ it is a uniform-in-$k$ stability version of the zone theorem, whose equality case is the regular
  > pencil [JP, Thm 1].
- **Also worth a remark:** the equality case of [JP, Theorem 1] (regular pencils are the only equality cases for equal
  zones), and its consequence B2 for fixed $n$ (near-central configurations approaching the barrier are near-regular
  pencils around a central $(d-2)$-flat with all points near it; to first order the clusters of
  Lemma lem:B-lemma2-flats). It makes "the moment-curve construction is the natural one" precise.
- **Check before use:** B3/B4 (for $d=2$, the barrier is sharp for fixed $n$ iff an $n$-set with equally spaced
  directions exists; FLOATING POINT: none for $n=5,6,7$, and non-concyclic clusters beat additive bases for $n=5,6,7$,
  e.g. $\lambda_2(5)\le0.17045$). If confirmed with exact arithmetic this answers, for fixed $n$, the paper's question
  whether other angles do better; it does not affect $\sigma_2$ or Main Theorem (b).
- Not worth adding: D1 (small gain, only for $\eta<1/3$, irrelevant at the conjectured value); D2 is a one-line remark
  explaining why the tilt-budget method cannot reach $\pi/2$ (the paper already notes the planar study's version).

## 6. Files and commands (all FLOATING POINT)

- `zone_d3.py` — A4. Commands: `python3 zone_d3.py 3 3 10 > log_zone_d3_K3.txt`, `python3 zone_d3.py 4 4 8 >
  log_zone_d3_K4.txt` (these two with random starts only, the first version of the script), `python3 zone_d3.py 5 5 8
  > log_zone_d3_K5.txt`, `python3 zone_d3.py 6 6 8 > log_zone_d3_K6.txt` (current version: alternating random starts
  and perturbed pencils). K=3: 47 s; K=4: several minutes; the K=5 and K=6 runs were stopped by hand after about 40 minutes (partial logs kept), so A4 for K=5,6 is incomplete; rerun the same commands to complete it.
- `directions_d2.py` — B4 search. Commands: `python3 directions_d2.py 3 7 12 > log_directions_d2.txt`,
  `python3 directions_d2.py 5 7 60 > log_directions_d2_60.txt`.
- `polish_d2.py` — B4 polishing. Commands:
  `python3 polish_d2.py 5 0.67895 -0.2794 -0.51627 0.28057 -0.20448 -0.0283 0.78583 0.36615 0.42805 1.11148`,
  `python3 polish_d2.py 6 0.1557 -0.07004 0.51674 0.11521 0.60597 2.23252 -0.78475 0.30886 -0.47088 -0.1251 -0.90701 0.93354`,
  `python3 polish_d2.py 7 0.68926 -0.18599 0.18311 -0.30639 -0.46688 0.6132 0.73933 -0.8563 0.01363 -0.9069 -0.6035 -0.74539 0.51156 0.16349`
  (outputs quoted in Section 2.8).
- Python 3, numpy 2.5.3, scipy 1.18.1; no seeds other than those in the scripts.
