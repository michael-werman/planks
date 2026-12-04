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
| A2 | all $d$: $\mathrm{cov}(U)\ge s_K$, $=$ iff pencil; $\mathrm{cov}(U)\le(1+\eta_0)s_K\Rightarrow D(U)\le\alpha$ (qualitative, $\eta_0=\eta_0(d,K,\alpha)$) | from [JP, Thm 1 equality case] ($d\ge3$), elementary ($d=2$); REFEREED round 10 (2026-12-04): accept w/ fixes, applied (proof changed: $d\ge3$ equality step, repeated zones); REFEREED round 11 (2026-12-04): accept (cosmetic), applied |
| A3 | all $d$: normals within $\beta$ of a 2-plane and $\mathrm{cov}\le(1+\eta)s_K$ $\Rightarrow$ A1 for the traces with $(1+\eta)/\cos\beta$ | REFEREED w/ fixes (cosmetic) |
| A4 | $d=3$: rate in A2 is $\mathrm{cov}\ge s_K(1+c_K\lambda_{\min})$, $c_3\approx1.50$, $c_4\approx2.41$, $c_5\lesssim2.98$ | FLOATING POINT only; locally (central planes, $d=3$, near the pencil) proved for every $c<c_K=\mu_K/s_K$, and $c_K$ is the supremum, not itself admissible (FLOATING POINT); Claim after E3, REFEREED round 11 |
| B1 | $d=2$, lines within $\delta$ of the centre, $k\varepsilon\le\frac\pi2(1+\eta)$: the $2k$ strip arcs on the circle are nearly equally spaced; directions have discrepancy $\le2\eta+O(\delta)+1/k+O(1/k^2)$ | REFEREED w/ fixes (proof changed) |
| B2 | fixed $n$, all $d$: spanned hyperplanes $\to$ centre and $\rho\to s_K$ $\Rightarrow$ limit is a regular $K$-pencil around a $(d-2)$-subspace $E$, all points $\to E$; compactness version; first-order structure = the clusters of Lemma lem:B-lemma2-flats | from [JP] and Cor. cor:barrier; REFEREED round 10 (2026-12-04): accept (cosmetic), applied (no proof changed in substance) |
| B3 | $d=2$: near-central value is $\sin(G^*_n/2)$, $G^*_n=\inf_Q$ (largest gap of the directions of $Q$); Cor. cor:barrier(a) is sharp iff some $n$-set has $\binom n2$ equally spaced directions (in the limit) | REFEREED w/ fixes (proof changed) |
| B4 | $d=2$, $n=5,6,7$: no such set found; best $KG/\pi\approx1.0904,\,1.1236,\,1.1340$; non-concyclic clusters beat concyclic (additive-basis) ones | FLOATING POINT only |
| B5 | $d=2$: concurrent lines through a point at distance $a$ from the centre have $\liminf_K K\,\mathrm{cov}\ge\frac12J(a)\ge\frac\pi2+(2-\frac\pi2)a$, $a<1$ fixed ("translated pencils lose") | REFEREED w/ fixes (proof changed) |
| C1 | barrier: $o(n^d)$ hyperplanes beyond $\delta$ (every $\delta$) and $o(n^{d/2})$ beyond $1-c$ suffice for $\liminf n^d\rho\ge\frac\pi2d!$ | from [GKP, Cor 1.15]; REFEREED (accept), cosmetic fixes |
| D1 | heights: fraction of points at height $\ge c+\tau$ above a median $c$ is $\le\theta/(d(1-\theta))$, $\theta=\eta/((1+\eta)(1-2^{1-d})(1-\sqrt{1-\tau^2/4}))$; (comparison with Chebyshev depends on $\tau$) | REFEREED w/ fixes (proof changed) |
| E1 | near a regular pencil, with offsets: $R=\max_{k\in\mathbb Z_{2K}}F_k$ (explicit two-plane formula); central case $\mathrm{cov}=\sin(\frac12\max\omega_k)$, $\sum\omega_k\ge\pi$ | REFEREED round 10 (2026-12-04): E0, E1, E1′ accept (cosmetic), applied (no proof changed in substance) |
| E2–E3 | expansion $R=s+\max_k(\ell_k+q_k)+O(|p|^3)$; local rigidity $R-s\ge c(|B|+|C|+|A|^2)$ in the slice; sharp tilt constant $\mu_K=\cos\frac\pi{2K}\sin\frac{2\pi}K$ ($c_K=\sin\frac{2\pi}K\cot\frac\pi{2K}$, explains A4 locally) | REFEREED round 10 (2026-12-04): slice lemma accept, E2 accept, E3 accept w/ fixes, applied; REFEREED round 11 (2026-12-04): E3 steps 3 and 4(b) accept (smallness conditions made explicit), Claim ($\min\mathrm{cov}$ at fixed $\lambda_{\min}$) accept w/ fixes, applied (set made precise, overclaim removed) |
| E4–E5 | prop:window for all $K\ge3$ ($M+\alpha\le\frac{s_K}2(1-\tan^2\frac\pi{2K})$), with an explicit quantitative lower bound | REFEREED round 10 (2026-12-04): E4 accept, E5 accept w/ fixes, applied (K=4 constants re-rounded; FP check redone on the sphere; no proof changed in substance) |
| E6 | tetrahedra near the extremal pencil: explicit bound (E5), mixed rigidity; needles attain $\mathrm{dist}^2$, fixed-base clusters are linear | REFEREED round 10 (2026-12-04): accept w/ fixes, applied; REFEREED round 11 (2026-12-04): new parts (dist, (D1), (D2), $\mathrm{dist}\asymp t$ for needles, 3(b) with exact script) accept / accept w/ fixes, applied |
| D2 | for the regular pencil, Lemma lem:bang's inequality is an equality for every admissible $v$; the tilt-budget slack $\to0$ along sequences approaching it | REFEREED w/ fixes (proof changed) |

**Literature (looked up 2026-12-04, not from memory).**
- [JP] Z. Jiang, A. Polyanskii, *Proof of László Fejes Tóth's zone conjecture*, arXiv:1703.10550v2 (the paper's
  \cite{JP}). I read Theorem 1 in the arXiv v2 text: "The total width of any collection of zones $P_1,\dots,P_n$
  covering the unit $d$-sphere is at least $\pi$. For all $i$, let $2\alpha_i$ be the width of $P_i$, and let $\ell_i$
  be the line through the origin perpendicular to the central hyperplane of $P_i$. Equality holds if and only if after
  reordering the zones, $\ell_1,\dots,\ell_n$ are coplanar lines in clockwise order such that the angle between $\ell_i$
  and $\ell_{i+1}$ equals to $\alpha_i+\alpha_{i+1}$ for all $i\in[n]$ under the convention that $\ell_{n+1}=\ell_1$ and
  $\alpha_{n+1}=\alpha_1$." (Quotation corrected in round 10: earlier versions had my insertion "[cyclically]".) The equality part is proved in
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

### 2.2 Zone stability in all dimensions, qualitative (A2). REFEREED round 11 (2026-12-04): accept (cosmetic), fixes applied

*Round-11 fixes (referee11/verdicts/A2.md, all cosmetic; no proof changed in substance):* C1: $\mathrm{cov}(U)>0$ stated.
C2: why distinct zones correspond to distinct lines (as $\mathrm{cov}<1$). C3: relabelling in $d=2$ justified by the
permutation invariance of $\mathrm{cov}$ and $D$. C4: the convention $S^{d'}\subset\mathbb R^{d'+1}$, $d'\ge2$, marked as taken
from the quotation (TODO verify ref).
*Round 10:* accept with fixes, fixes applied (below).
*Round-10 fixes (referee10/verdicts/A2.md):* F1: from the equality case of [JP] only **coplanarity** is used, and the
rest is reduced to the planar case; the quotation of [JP] now uses the source's own cyclic convention instead of my
"[cyclically]". F2: repeated zones and $\mathrm{cov}=1$ handled. C1: range of the index and the use of "$D=0$ iff
regular pencil" made explicit. C2: spherical distance to a great sphere stated. C3: A2 does not depend on A1 or on
lem:B-lemma2-flats. **Proof changed in substance:** the equality step for $d\ge3$ (now: coplanarity + planar case;
the oriented-gap argument of round 9 is gone) and the repeated-zones line.
*Round-9 fixes (still in force):* $d=2$ elementary; converse by direct computation; $\mathrm{cov}\ge s_K$ stated.

**Theorem A2.** Let $d\ge2$, $K\ge2$. (i) Every $U=(u_1,\dots,u_K)\in(S^{d-1})^K$ has $\mathrm{cov}(U)\ge s_K$, with
equality iff $D(U)=0$. (ii) For every $\alpha>0$ there is $\eta_0=\eta_0(d,K,\alpha)>0$ such that every $U$ with
$\mathrm{cov}(U)\le(1+\eta_0)s_K$ has $D(U)\le\alpha$.

(A2 uses only [JP, Thm 1] and the Notation; it does not depend on Theorem A1 or on Lemma lem:B-lemma2-flats.)

*Proof.* Continuity: $|\,|\langle x,u\rangle|-|\langle x,u'\rangle|\,|\le|u-u'|$ for $|x|\le1$, and max/min of uniformly
close functions are close, so $\mathrm{cov}$ is 1-Lipschitz in $\max_i|u_i-u_i'|$.

(i), $d=2$. Let $\theta_1\le\dots\le\theta_K$ in $[\theta_1,\theta_1+\pi)$ be the directions of the lines $u_i^\perp$
(relabel the $u_i$ in this order, which changes neither $\mathrm{cov}$ nor $D$, as $D$ includes the minimum over
labellings $\sigma$; repetitions allowed), with cyclic gaps $g_1,\dots,g_K$ summing to $\pi$, and
$G=\max g_j$. For $x=e^{\mathrm i\psi}$, $|\langle x,u_i\rangle|=\sin d(\psi,\theta_i)$ ($d$ the distance in
$\mathbb R/\pi\mathbb Z$), so $\mathrm{cov}(U)=\max_\psi\sin d(\psi,\{\theta_i\})=\sin(G/2)$ (the maximum is at the midpoint
of a largest gap). As $G\ge\pi/K$, $\mathrm{cov}(U)\ge s_K$, with equality iff $G=\pi/K$, iff all $K$ gaps equal $\pi/K$,
i.e. $\theta_i=\theta_1+(i-1)\pi/K$ for $i=1,\dots,K$, iff the lines $\mathbb Ru_i$ (directions $\theta_i+\pi/2$) are
equally spaced mod $\pi$, which by the Notation fact "$D(U)=0$ iff the lines $\mathbb Ru_i$ form a regular pencil" is
$D(U)=0$ (explicitly: $e_1$ at angle $\theta_1+\pi/2-\pi/K$, $e_2$ the rotation of $e_1$ by $\pi/2$, $\sigma=\mathrm{id}$:
then $\mathbb Ru_i=\mathbb Rq_i$).

(i), $d\ge3$. For $x\in S^{d-1}$ and a unit $u$, the spherical distance from $x$ to the great sphere $u^\perp\cap S^{d-1}$ is
$\arcsin|\langle x,u\rangle|$. So the closed sets $Z_i=\{x\in S^{d-1}:|\langle x,u_i\rangle|\le\mathrm{cov}(U)\}$ are zones in
the sense of [JP] (the $\arcsin\mathrm{cov}(U)$-neighbourhood of a great sphere, width $2\arcsin\mathrm{cov}(U)$), and they
cover $S^{d-1}$ by the definition of $\mathrm{cov}$. Also $\mathrm{cov}(U)>0$, since finitely many great spheres have measure
zero and cannot cover $S^{d-1}$; so the zones have positive width. [JP, Thm 1] is stated for the unit sphere
$S^{d'}\subset\mathbb R^{d'+1}$ and covers $d'\ge2$; we use it with $d'=d-1\ge2$. (This convention and range are taken from
the quotation in Section 0, not re-read from the source: TODO verify ref, together with the GAFA numbering.)
*Repeated zones and the degenerate case.* If $\mathrm{cov}(U)=1$ then $\mathrm{cov}(U)>s_K$ (as $K\ge2$) and there is nothing
to prove; so let $\mathrm{cov}(U)<1$, so every zone is a proper zone of width $<\pi$. Zones of $u_i=\pm u_j$ coincide; let
$K'\le K$ be the number of distinct zones (equivalently, of distinct lines $\mathbb Ru_i$: as $\mathrm{cov}<1$, the complement
of $Z_i$ is the pair of open caps around $\pm u_i$, so $Z_i$ determines $\mathbb Ru_i$). [JP, Thm 1] applied to these
$K'$ distinct zones gives $2K'\arcsin\mathrm{cov}(U)\ge\pi$, so $\mathrm{cov}(U)\ge s_{K'}\ge s_K$. (Whether [JP]'s statement
itself allows indexed families with repeats is TODO verify ref; it is not needed.)
*Equality.* If $\mathrm{cov}(U)=s_K$, then $s_{K'}\le s_K$ forces $K'=K$ (as $s_{K'}>s_K$ for $K'<K$): the $K$ lines
$\mathbb Ru_i$ are distinct, and the $K$ zones have total width exactly $\pi$. The equality part of [JP, Thm 1] (source,
arXiv v2: "after reordering the zones, $\ell_1,\dots,\ell_n$ are coplanar lines in clockwise order such that the angle
between $\ell_i$ and $\ell_{i+1}$ equals to $\alpha_i+\alpha_{i+1}$ for all $i\in[n]$ under the convention that
$\ell_{n+1}=\ell_1$ and $\alpha_{n+1}=\alpha_1$") gives in particular that the lines $\mathbb Ru_i$ lie in a common 2-plane
$\Pi$; **only this coplanarity is used**. Identify $\Pi$ with $\mathbb R^2$ by an orthonormal basis. For
$x\in\Pi\cap S^{d-1}$, $\min_i|\langle x,u_i\rangle|\le\mathrm{cov}(U)=s_K$, so the planar family $(u_1,\dots,u_K)$ in $\Pi$
has covering radius $\le s_K$, hence $=s_K$ by the $d=2$ case. By the $d=2$ equality case the lines $\mathbb Ru_i$ are a
regular $K$-pencil in $\Pi$, with $e_1,e_2\in\Pi$; as a configuration in $\mathbb R^d$ this is $D(U)=0$.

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
bounds.) Only the out-of-plane rate ($\alpha$ as a function of $\eta$) is not explicit here; Section 2.13 (Theorem E3) gives it locally.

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
normals; $0.44721=1/\sqrt5$ for $K=4$). ~~If $c_K$ grows linearly in $K$ (HEURISTIC extrapolation from three values), then $\lambda_{\min}\lesssim\eta/(0.6K)$~~ — **superseded:** Theorem E3 and the Claim after it (Section 2.13, REFEREED round 11) show that for $d=3$, central planes, in a $K$-dependent neighbourhood of the pencil, the admissible constants are exactly those $<c_K$ (supremum, not attained) with $c_K=\sin\frac{2\pi}K\cot\frac\pi{2K}$ ($1.5$, $2.41421$, $2.92705$, …, increasing to $4$); so a bound with $c_K$ growing linearly in $K$ fails for small $\lambda_{\min}$ and large $K$ (see there for exactly what is refuted). Heuristic (not a proof): tilting one normal of the regular pencil out of the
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

### 2.6 Fixed $n$, near-central, all $d$ (B2). REFEREED round 10 (2026-12-04): accept (cosmetic), fixes applied

*Round-10 fixes (referee10/verdicts/B2.md, all cosmetic):* (1) in the converse of (e), WLOG $E=\mathbb R^{d-2}\times\{0\}$
by rotation invariance; (2) the converse sets satisfy the hypotheses of B2 (distinct points, near-central
hyperplanes); (3) A2 is used with $K-1\ge2$, and "from [JP]" now reads "[JP] for $d\ge3$"; (4) "$s_i>0$ for large $i$";
(5) "along every subsequence" dropped in (d); (6) the sequence index in Remark (i) no longer clashes with the
imaginary unit. **No proof changed in substance.**

*Round-9 fixes:*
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
  $p^i_k=t^i_k+s_ia^i_k$ with $t^i_k\in E$, $a^i_k\in E^\perp$, $s_i=\max_k|p^i_k-t^i_k|$ (so $s_i\to0$; $s_i>0$ for large
  $i$, see the proof; then $\max_k|a^i_k|=1$), pass to a subsequence with $a^i_k\to a_k$, and suppose for every $F$ that (H1) the limit points
  $p_k$, $k\in F$, affinely span $E$, with (unique up to scale) affine dependency $c^F$, and (H2)
  $w_F:=\sum_{k\in F}c^F_ka_k\ne0$. Then $L_F=E\oplus\mathbb Rw_F$, and the directions of the $w_F$ in the plane
  $E^\perp$ have all gaps exactly $\pi/K$ mod $\pi$. Conversely, any data $t_k\in E\cap B^d$, $a_k\in E^\perp$ satisfying
  (H1), (H2) and the regularity of the $w_F$-directions give sequences with $\rho\to s_K$: replace $t_k$ by $\lambda t_k$
  for a fixed $\lambda\in(0,1)$ (this changes neither the dependencies $c^F$ nor the $w_F$) and apply
  Lemma lem:B-lemma2-flats(iii) to the points $\lambda t_k+sa_k\in B^d$ ($s$ small); as $\rho$ and $B^d$ are rotation
  invariant we may assume $E=\mathbb R^{d-2}\times\{0\}$, the setting ($Q=I$) in which the lemma states its value. These
  sets satisfy the hypotheses of B2: by part (i) of the lemma the points of each $F$ are affinely independent, and as
  $d\ge2$ every pair of indices lies in some $F$, so the $n$ points are distinct (directly: $t_k=t_l$, $a_k=a_l$ would
  force $c^F\propto e_k-e_l$ for $F\supseteq\{k,l\}$ by (H1), so $w_F=0$, contrary to (H2)); and by part (ii) the spanned
  hyperplanes tend to the centre.

*Proof.* (a), (b). Orient $H^i_F=\{\langle x,u^i_F\rangle=m^i_F\}$ with $0\le m^i_F\le\delta_i$. There are finitely many
patterns (which $d$-subsets are independent); pass to a subsequence on which the pattern is constant. Along a further
subsequence where the normals of the independent $F$ converge, $\mathrm{dist}(x,H^i_F)=|\langle x,u^i_F\rangle-m^i_F|\to|\langle x,u_F\rangle|$
uniformly on $B^d$ (error $\le|u^i_F-u_F|+\delta_i$); so $\rho(P_i)$ converges to the covering radius of the limit
family $\{L_F\}$ (max over $B^d$ of min over finitely many uniformly convergent functions), which is therefore $s_K$.
If (a) failed for infinitely many $i$, then along those $i$ the family $\mathcal H_{P_i}$ has at most $K-1$ members;
labelling them by $K-1$ slots (repeating if fewer) and passing to a convergent subsequence, the limit is a family of
$\le K-1$ central hyperplanes with covering radius $s_K<s_{K-1}$, contradicting A2(i) (A2 holds for every number
$\ge2$ of hyperplanes, and $K-1\ge d\ge2$ as $K=\binom nd\ge d+1$; so every family of $K-1$ central hyperplanes has
covering radius $\ge s_{K-1}$; for $d\ge3$ this rests on [JP, Thm 1], for $d=2$ on the elementary argument in A2). Likewise, if two limits $L_F=L_{F'}$ coincided, the limit family would have $\le K-1$
distinct members with covering radius $s_K$: same contradiction. So the $L_F$ are $K$ distinct central hyperplanes with
covering radius $s_K$, and by Theorem A2 (equality part; [JP] for $d\ge3$) they form a regular pencil; its hyperplanes contain
the common $(d-2)$-subspace $E$.
(c) $p^i_k\in H^i_F$ for $F\ni k$, i.e. $\langle p^i_k,u^i_F\rangle=m^i_F$, so
$\mathrm{dist}(p_k,L_F)=|\langle p_k,u_F\rangle|\le|p_k-p^i_k|+|\langle p^i_k,u_F-u^i_F\rangle|+m^i_F\le|p_k-p^i_k|+|u_F-u^i_F|+\delta_i\to0$:
$p_k\in L_F$ for all $F\ni k$. There are $\binom{n-1}{d-1}\ge2$ such $F$ (as $1\le d-1\le n-2$), whose limits are
distinct members of the pencil; two distinct hyperplanes containing $E$ meet exactly in $E$. So $p_k\in E$. The
"whole sequence" statements follow by applying this to every subsequence (both quantities are continuous and vanish
in the limit).
(d) If not, for some $\alpha$ there are $P_i$ with $\delta_0=\eta_0=1/i$ violating the conclusion. Corollary
cor:barrier(a) gives $\liminf\rho(P_i)\ge s_K$, and $\rho(P_i)\le(1+1/i)s_K$, so $\rho(P_i)\to s_K$; by (a)–(c) the
conclusion holds for all large $i$, a contradiction.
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
case $t_k=\eta(x_k,\dots,x_k^{d-2})$, $a_k=1/(\sqrt{-1}-x_k)$ (as a vector of $E^\perp\cong\mathbb C$),
$w_F\propto\exp(-\sqrt{-1}\sum_{k\in F}\theta_k)$ (index $k$, not the sequence index $i$), where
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
   **Update:** proved *locally* (in a neighbourhood of size $\lesssim s_K^3$, $d=3$, central planes) for every constant
   $c<c_K$, $c_K$ the sharp supremum, Theorem E3 and the Claim after it in Section 2.13; a non-local or $K$-uniform version remains open.
   Possible route: a quantitative version of [JP, Lemma 5] in their equality argument, or a stability form of the
   one-dimensional lemma behind [GKP, Thm 1.3] (if a trigonometric polynomial of degree $n$ with $|T|\le T(0)$ has a
   zero within $(1+\eta)\pi/(2n)$ of $0$, then $T$ is close to $T(0)\cos nt$).
2. Zone stability uniform in $K$ for $d\ge3$ ("all but $O(\eta)K$ normals near a great circle, with small
   discrepancy"); B1 does this for $d=2$ only.
3. B2 without (H1)–(H2) for $d\ge3$ (multi-scale collapse of the points).
4. Non-existence of $n$-point planar sets with equally spaced directions for $n\ge5$ (B3/B4).
5. Anything in the regime of Open problem op:stability with far hyperplanes, beyond C1 and B5.

### 2.13 The regular pencil with offsets: exact local formula, local rigidity, tetrahedra (E0–E6). REFEREED round 10 (2026-12-04): E0/E1/E1′ accept (cosmetic), slice lemma accept, E2 accept, E3 accept with fixes, E4 accept, E5 accept with fixes, E6 accept with fixes; fixes applied. REFEREED round 11 (2026-12-04): E3 steps 3 and 4(b) accept, Claim (Relation to A4) accept with fixes, E6 new parts accept / accept with fixes; fixes applied

*Round-11 fixes (referee11/verdicts/E3.md, E6.md).*
- **E3 (accept).** Cosmetic item 5: smallness conditions made explicit ($\varepsilon_1\le c_0/(8c_1)$ in step 3;
  $0<|A|<(c_0/(2c_1))^2$ in step 4(b) case 1; $|p|\le|A|$ in case 2).
- **Claim in "Relation to A4" (accept with fixes).** 1: the minimised set $\mathcal U(\varepsilon_1)$ is defined precisely
  (rotations, sign changes and relabellings of slice configurations with $|p|\le\varepsilon_1$), with the slice lemma cited to
  cover all central configurations near the pencil; the slice dependence of the $\lambda_{\min}$ formula is stated.
  2: **overclaim removed**: $c_K$ is the supremum of the admissible $c$, not itself admissible (referee's FLOATING POINT
  deficit $\approx-0.56\lambda^2$ for $K=3$); (Z$_q$) is proved locally for every $c<c_K$ only; the same correction is made in
  Sections 0, 2.4, 2.12 and 3. 3: lower bound written as a contradiction argument (uniform $o(\lambda)$), $A\ne0$ noted,
  attainment of the minimum proved (compactness). 4: $B=t^2B_0$ stated, so the IVT applies. The displayed asymptotic and
  its proof are unchanged in substance.
- **E6 (new parts accept / accept with fixes).** 1: attainment of the minimum in $\mathrm{dist}$ stated. 2: E6.3(a) now has its
  own Schur-complement bound $\lambda_{\min}\ge\frac{t^2}2-O(t^4)$ and no longer depends on the "Relation to A4" computation.
  3: `fixed_base_exact.py` now asserts that $n/(bL)$ is a polynomial in $L$, $n(0)\ne0$, every vertex lies on its facet
  plane, $C_F(0)=0$ and $C_F(L)=c_F^0L+O(L^2)$, the determinant and the regular pencil; the docstring sentence about the
  sign is corrected. 4: the script is labelled "EXACT (sympy, symbolic), not a certificate" (not placed in
  `certificates/`), and its command is given in the proof. 5: $|B|+|C|+|A|^2\ge|p|^2$ (the $/3$ dropped); $b<\sqrt2-1$ in 3(b).
- No proof changed in substance in round 11 (E6.3(a)'s lower bound is a short self-contained replacement of a citation,
  by the referee's own computation).

*Round-10 fixes (referee10/verdicts/E01.md, E23.md, E45.md, E6.md).*
- **E0, E1, E1′ (cosmetic; no proof changed in substance).** C1: E1's hypothesis $\varepsilon\le s/2$ dropped as redundant
  (implied, $\varepsilon\le s^3\le s/4$). C2: "$\varepsilon$ small" deleted in the Notation estimate. C3:
  $\omega_k:=\arccos\langle U_{k-1},U_k\rangle\in[0,\pi]$. C4: the step "$\ge\sin3a$" spelled out. C5: the separations
  $2s,2\gamma>2\varepsilon$ stated. C6: E0's $V\ne0\ne W$ reworded. C7: E1′'s equality step written out (identity
  $d(y,-x)=\pi-d(x,y)$, well-defined great circle, induction via minor arcs); same argument, more detail. C8: scope
  sentence below corrected; the "(A2 converse)" remark about the $X_k$ justified in one line and marked as not used.
- **Slice lemma / count (cosmetic).** "minus 3 (rotations)" now reads "minus $\dim\mathfrak m$".
- **E2 (accept).** FLOATING POINT remark: the scales beyond E1's guaranteed range are flagged (E23 I6).
- **E3 (accept with fixes; proof changed in substance in two steps).** I2: step 3 now derives $L\ge c_0(|B|+|C|)$ from item 1
  via $|B|_\infty\le\mathrm{osc}(B)$ (slice condition $\sum B_j=0$), with $c_0=\frac12\min(\frac1K,\frac\gamma{2(K-1)})$. I1: the
  liminf chain in step 4(b), case $P\ge|A|^{3/2}$, was false as written and is reordered. I3: $-K<m\le K$.
- **"Relation to A4" (rewritten; new UNCHECKED Claim).** I4: $\lambda_{\min}=\overline{|A|^2}(1+O(|p|^2))$ proved (off-diagonal
  entries $O(|A||p|)$), and the Claim $\min\{\mathrm{cov}:\lambda_{\min}=\lambda\}=s_K+\mu_K\lambda+o(\lambda)$ (central planes, near
  the pencil) proved via E3.3 and E3.4(b); the overclaim "cov $\approx s_K(1+c_K\lambda_{\min})$" removed. I5: the
  Section 2.4 heuristic and (Z$_q$) quoted; what is refuted/proved stated precisely (local, central, $d=3$).
- **E4, E5 (E4 accept; E5 accept with fixes; no proof changed in substance).** I1: $\kappa_4=1.918852\ldots$, now rounded up to
  $1.9189$, and $7.676$ in place of $7.675$ (and in E6.1). I2: "E4 is E5 with $h=0$" replaced by "E4 follows from the proof of E5
  at $h=0$ with $\kappa_0$". I3: `local_pencil.py 8` redone with $\rho_S$ maximised over the **sphere** (it compared with the
  ball maximum before). I4: symbols renamed ($\theta_j$, $\mu_{\rm off}$, $\lambda_i,\lambda'_i$, $r_i$, $\Delta_k$, $\Sigma_i$,
  $\mathcal C_k$, $\rho_S$). I5: $\tau_K/s_K\to\frac12$. I6: $\theta_j-\pi/K=\Delta B_{j+1}+O(|p|^2)$. I7: Dictionary labelled
  HEURISTIC, the $M\le3/5$ source located, and Step 1's offset requirement stated.
- **E6 (accept with fixes; proofs changed in substance).** 1: constants $7.676$, $1.9189$. 2: $\mathrm{dist}$ defined (on
  planes, min over labellings, signs, rotations), with facts (D1) Lipschitz and (D2) tilt bound. 3: **new proof** of
  $\mathrm{dist}\ge t/2$ for needles (via (D2) and $\lambda_{\min}$). 4: **new proof** of 3(b) (fixed-base clusters linear) from E6.2,
  (D1) and an EXACT sympy computation (`fixed_base_exact.py`), replacing the FLOATING POINT support. 5: sign $-t^4$ of the
  $4\times4$ determinant; $\det M_F=tD_F+O(t^3)$. 6: "rescaled" ($\overline{|A|^2}=t^2/2$). 7: "which $\Phi$" stated as local,
  "modulo rotations (tilting the axis)". 8: Section (5) reworded (relabelled/rotated pencils only; strict inequality for
  tetrahedra; $d=2$ via E3.1 and case (I) of E3.3; "Bang's bound" marked TODO verify ref; rem:boundary not checked by the
  referee). 9: E6.1 points to E5's $\Lambda,G,\mu_{\rm off}$ and notes $\rho_S\le\rho(P)$ and the trivial negative case.
- New in round 10, then REFEREED in round 11 (see above): the Claim in "Relation to A4", (D1)–(D2), the $\mathrm{dist}\asymp t$
  argument in E6.3(a), and the proof of E6.3(b).

Added 2026-12-04 at the author's request: the local expansion of the covering radius at the extremal pencil, including
offsets (worked out for general $d\ge2$ and $K\ge3$, with $d=3$, $K=4$ as the main example); the generalisation of
Proposition prop:window; local rigidity for tetrahedra. E0, E1, E1′, E2, E3, E4, E5, E6 have full proofs below. E1 is
about a given family of $K$ planes; for $\rho(P)$ of a point set the planes are those spanned by $P$, and E6 makes this
transfer for tetrahedra. Computations are FLOATING POINT, in `local_pencil.py` (Section 6), except
`fixed_base_exact.py` (exact, sympy).

**Notation.** $d\ge2$, $K\ge2$, $a:=\pi/(2K)$, $s:=s_K=\sin a$, $\gamma:=\cos a$. $\Pi=\mathrm{span}(e_1,e_2)$,
$Q_j=\cos(2ja)e_1+\sin(2ja)e_2$ for $j\in\mathbb Z$ (so $Q_{j+K}=-Q_j$), $Q_j^\perp=-\sin(2ja)e_1+\cos(2ja)e_2$. A
*configuration* is $K$ unit normals $U_0,\dots,U_{K-1}$ and offsets $C_0,\dots,C_{K-1}$, planes
$H_j=\{\langle x,U_j\rangle=C_j\}$, extended to $k\in\mathbb Z_{2K}$ by $U_{k+K}=-U_k$, $C_{k+K}=-C_k$ (the same planes).
$$R:=\max_{|x|\le1}\min_j|\langle x,U_j\rangle-C_j|,\qquad g_k(x):=\langle x,U_k\rangle-C_k\ (g_{k+K}=-g_k),\qquad
\varepsilon:=\max_j\bigl(|U_j-Q_j|+|C_j|\bigr).$$
For every configuration, $|g_j(x)-\langle x,Q_j\rangle|\le|x||U_j-Q_j|+|C_j|\le\varepsilon$ on $B^d$. Put
$X_k:=(Q_k-Q_{k-1})/(2s)$, a unit vector of $\Pi$ at angle $\psi_k:=2ka-a+\pi/2$ (as
$e(b)-e(c)=2\sin\frac{b-c}2\,e(\frac{b+c}2+\frac\pi2)$). At the pencil ($\varepsilon=0$) the $2K$ points $X_k$ are the
maximisers of $\min_j|\langle x,Q_j\rangle|$ (for $\varepsilon=0$ the objective depends only on the projection to $\Pi$
and is maximised on the unit circle of $\Pi$; not used in the proofs below), and at $X_k$ exactly the two planes $Q_k^\perp$ and $Q_{k-1}^\perp$
are active, with $\langle X_k,Q_k\rangle=\langle X_k,-Q_{k-1}\rangle=s$.

**Lemma E0 (two planes).** Let $U,U'$ be unit vectors with $U\ne\pm U'$, $C,C'\in\mathbb R$, and put $V=\frac{U+U'}2$,
$W=U-U'$, $\delta=C-C'$, $\sigma=\frac{C+C'}2$. If $|\delta|\le|W|^2/2$, then
$$\Phi(U,U';C,C'):=\max_{|x|\le1}\min\bigl(\langle x,U\rangle-C,\ \langle x,U'\rangle-C'\bigr)=|V|\sqrt{1-\delta^2/|W|^2}-\sigma,$$
and the maximum is attained at a unit vector $x^*$ at which the two functions are equal.

*Proof.* For $|x|\le1$ and $\lambda\in[0,1]$, $\min(\cdot,\cdot)\le\lambda(\langle x,U\rangle-C)+(1-\lambda)(\langle x,U'\rangle-C')\le
\varphi(\lambda):=|\lambda U+(1-\lambda)U'|-\lambda C-(1-\lambda)C'$. Write $\lambda=\frac12+\mu$: then
$\lambda U+(1-\lambda)U'=V+\mu W$, and $\langle V,W\rangle=\frac12(|U|^2-|U'|^2)=0$, so
$\varphi=\sqrt{|V|^2+\mu^2|W|^2}-\sigma-\mu\delta$. $U\ne-U'$ gives $V\ne0$ and $U\ne U'$ gives $W\ne0$; then
$|V|^2+|W|^2/4=1$ gives $|W|<2$, and
$|\delta|\le|W|^2/2<|W|$. Take $\mu^*=\delta|V|/(|W|\sqrt{|W|^2-\delta^2})$. Then $|\mu^*|\le\frac12$
$\iff4\delta^2|V|^2\le|W|^2(|W|^2-\delta^2)\iff\delta^2(4|V|^2+|W|^2)\le|W|^4\iff4\delta^2\le|W|^4$, true. With
$Y=V+\mu^*W$, $|Y|^2=|V|^2|W|^2/(|W|^2-\delta^2)$, and
$\varphi(\lambda^*)=|Y|-\sigma-\mu^*\delta=|V|\sqrt{|W|^2-\delta^2}/|W|-\sigma$. So $\Phi\le$ the claimed value. For
$x^*=Y/|Y|$: the difference of the two functions is $\langle x^*,W\rangle-\delta=\mu^*|W|^2/|Y|-\delta=0$ (insert $\mu^*$,
$|Y|$), and their $\lambda^*$-combination is $\langle x^*,Y\rangle-\sigma-\mu^*\delta=\varphi(\lambda^*)$; so both equal
$\varphi(\lambda^*)$ at $x^*$, and $\Phi\ge\varphi(\lambda^*)$. $\square$

**Theorem E1 (exact local formula).** Let $K\ge3$ and suppose
$2\sqrt{\varepsilon/s}+2\varepsilon\le2\cos(2a)\,s$ ($=\sin3a-\sin a$). (This implies $\varepsilon\le s^3\le s/4$, see the proof; the
earlier extra hypothesis $\varepsilon\le s/2$ is redundant.) Then
$$R=\max_{k\in\mathbb Z_{2K}}F_k,\qquad F_k:=\Phi(U_k,U_{k+K-1};C_k,C_{k+K-1})=|V_k|\sqrt{1-\delta_k^2/|W_k|^2}-\sigma_k,$$
with $V_k=\frac{U_k-U_{k-1}}2$, $W_k=U_k+U_{k-1}$, $\delta_k=C_k+C_{k-1}$, $\sigma_k=\frac{C_k-C_{k-1}}2$ (note
$U_{k+K-1}=-U_{k-1}$, $C_{k+K-1}=-C_{k-1}$). For $K=4$ the condition holds e.g. for $\varepsilon\le0.02$.

*Proof.* Hypothesis of E0: $|\delta_k|\le2\varepsilon$ and $|W_k|\ge|Q_k+Q_{k-1}|-2\varepsilon=2\gamma-2\varepsilon$; the second
condition gives $\varepsilon\le s^3\cos^2(2a)\le s^3\le\frac18$ and $\gamma\ge\cos\frac\pi6$, so
$|W_k|^2/2\ge2(\gamma-\varepsilon)^2\ge1\ge2\varepsilon$; also $\varepsilon\le s^3\le s/4$ as $s\le\frac12$. Also $U_k\ne\pm U_{k+K-1}=\mp U_{k-1}$:
$U_k$, $U_{k-1}$ are within $\varepsilon$ of $Q_k$, $Q_{k-1}$ respectively, and $|Q_k-Q_{k-1}|=2s>2\varepsilon$,
$|Q_k+Q_{k-1}|=2\gamma>2\varepsilon$.
*$F_k\ge s-\varepsilon$:* at $X_k$, $g_k(X_k)\ge\langle X_k,Q_k\rangle-\varepsilon=s-\varepsilon$ and likewise
$g_{k+K-1}(X_k)\ge s-\varepsilon$.
*$R\le\max_kF_k$.* Let $|x|\le1$ and $z$ its projection to $\Pi$. If $z=0$, $|g_j(x)|\le\varepsilon$ for all $j$. Otherwise
let $\psi$ be the angle of $z$ and choose $k\in\mathbb Z_{2K}$ with $|\psi-\psi_k|\le a$ (the $2K$ arcs of length $2a$
cover the circle). Then $\psi-2ka\in[\frac\pi2-2a,\frac\pi2]$ and $\psi-(2(k-1)a+\pi)\in[-\frac\pi2,-\frac\pi2+2a]$, so
$\langle z,Q_k\rangle\ge0$ and $\langle z,-Q_{k-1}\rangle\ge0$; hence $g_k(x)\ge-\varepsilon$ and
$g_{k+K-1}(x)\ge-\varepsilon$. The planes of $g_k$, $g_{k+K-1}$ are among the $H_j$, so
$\min_j|g_j(x)|\le\min(|g_k(x)|,|g_{k+K-1}(x)|)$, which is $\le\min(g_k,g_{k+K-1})(x)\le F_k$ if both are $\ge0$, and
$\le\varepsilon$ otherwise. As $\varepsilon\le s/4\le s-\varepsilon\le F_k$, $R\le\max_kF_k$.
*$R\ge F_k$ for each $k$.* Let $x^*$ be the point of E0 for $F_k$: $|x^*|=1$, $g_k(x^*)=g_{k+K-1}(x^*)=F_k\ge s-\varepsilon$.
Then $\langle x^*,Q_k\rangle\ge s-2\varepsilon$ and $\langle x^*,-Q_{k-1}\rangle\ge s-2\varepsilon$; adding,
$2s\langle x^*,X_k\rangle\ge2s-4\varepsilon$, so $|x^*-X_k|^2=2-2\langle x^*,X_k\rangle\le4\varepsilon/s$. For
$j\not\equiv k,k-1\pmod K$: the angle between $X_k$ and $Q_j$ gives $|\langle X_k,Q_j\rangle|=|\sin((2(k-j)-1)a)|$, an odd
multiple $ma$ ($m=2(k-j)-1$) with $m\not\equiv\pm1\pmod{2K}$. As $|\sin(ma)|$ has period $2K$ in $m$ and
$\sin((2K-m)a)=\sin(ma)$, we may reduce $m$ to an odd number in $\{3,\dots,2K-3\}$, and then
$\sin(ma)\ge\min(\sin3a,\sin((2K-3)a))=\sin3a$, using $3a\le\pi/2$ ($K\ge3$). Hence
$|g_j(x^*)|\ge\sin3a-2\sqrt{\varepsilon/s}-\varepsilon$. And $F_k=\frac12(g_k+g_{k+K-1})(x^*)\le\langle x^*,X_k\rangle s+\varepsilon\le
s+\varepsilon$. The hypothesis gives $\sin3a-2\sqrt{\varepsilon/s}-\varepsilon\ge s+\varepsilon\ge F_k$, so
$\min_j|g_j(x^*)|=F_k$ and $R\ge F_k$. $K=4$: $2\sqrt{0.02/0.3827}+0.04=0.497\le\sqrt2\,s=0.541$. $\square$

**Corollary E1′ (central planes: a local "largest gap" formula and a local zone theorem).** If all $C_j=0$ and the
hypotheses of E1 hold, then with $\omega_k:=\arccos\langle U_{k-1},U_k\rangle\in[0,\pi]$ (angle between vectors, not
lines) for $k=1,\dots,K$ ($U_K=-U_0$):
$$\mathrm{cov}(U)=\sin\bigl(\tfrac12\max_k\omega_k\bigr),\qquad\sum_{k=1}^K\omega_k\ge\pi,$$
so $\mathrm{cov}(U)\ge s_K$, with equality iff all $\omega_k=\pi/K$ and $U_0,\dots,U_K$ lie in this order on a great
semicircle (a regular pencil).

*Proof.* With $C=0$, $\delta_k=\sigma_k=0$ and $F_k=|U_k-U_{k-1}|/2=\sin(\omega_k/2)$; $F_{k+K}=F_k$. The polygon
$U_0,U_1,\dots,U_K=-U_0$ joins antipodal points, so its length $\Lambda=\sum\omega_k$ is $\ge\pi$ (triangle inequality for
the spherical distance $d$). If $\max\omega_k=\pi/K$ then all $\omega_k=\pi/K$ and $\Lambda=\pi$. For $1\le j<K$ the
identity $d(U_0,U_j)+d(U_j,-U_0)=\pi$ (as $d(y,-x)=\pi-d(x,y)$) and the triangle inequality along the polygon give
$\pi=d(U_0,U_j)+d(U_j,-U_0)\le\sum_{i\le j}\omega_i+\sum_{i>j}\omega_i=\pi$, so both partial bounds are equalities and
$d(U_0,U_j)=j\pi/K$. The great circle $\Gamma$ through $U_0,U_1$ is well defined, as $d(U_0,U_1)=\pi/K\in(0,\pi)$.
Induction on $j$: suppose $U_0,\dots,U_j$ lie on $\Gamma$ at angles $0,\pi/K,\dots,j\pi/K$ from $U_0$ in one
direction ($1\le j\le K-1$). Then $d(U_0,U_{j+1})=(j+1)\pi/K=d(U_0,U_j)+d(U_j,U_{j+1})$; for $j+1<K$ this is $<\pi$, so by the
equality case of the spherical triangle inequality $U_j$ lies on the (unique) minor arc from $U_0$ to $U_{j+1}$; as
$U_j\ne\pm U_0$, that arc lies on the great circle through $U_0,U_j$, which is $\Gamma$, and $U_{j+1}$ is its point at angle
$(j+1)\pi/K$ beyond $U_j$, in the same direction. For $j+1=K$, $U_K=-U_0\in\Gamma$ by definition. So
$U_0,\dots,U_K$ lie in this order on a great semicircle of $\Gamma$, at angles $j\pi/K$. $\square$

(E1′ is the $d\ge3$ analogue of $r=\sin(G/2)$ in A1: near the pencil, the "gaps" are the angles between consecutive
normals, and the zone theorem is the triangle inequality. It is the mechanism of Step 1 of prop:window.)

#### (1) Quotient and perturbation directions

Parametrise $U_j=(Q_j+A_j+B_jQ_j^\perp)/N_j$ with $A_j\in\Pi^\perp$, $B_j\in\mathbb R$, $N_j=\sqrt{1+|A_j|^2+B_j^2}$, and
offsets $C_j$; extend by $A_{j+K}=-A_j$, $B_{j+K}=B_j$, $C_{j+K}=-C_j$ (consistent with $U_{j+K}=-U_j$, as
$Q_{j+K}^\perp=-Q_j^\perp$). Write $p=(A,B,C)$, $|p|$ the max norm. Antiperiodic sequences ($A$, $C$) contain only odd
Fourier modes $e^{\mathrm i m\pi k/K}$, $m$ odd; periodic ones ($B$) only even modes.

*Symmetries.* Rotations of $\mathbb R^d$ act; sign changes and relabelling are discrete. Infinitesimally a rotation $X\in
\mathfrak{so}(d)$ changes $Q_j$ by $XQ_j$: its $\Pi\to\Pi$ part ($\omega$ times the rotation by $\pi/2$) gives $B_j\equiv\omega$
(constant $B$); its $\Pi\to\Pi^\perp$ part, an arbitrary linear map $L$, gives $A_j=LQ_j=\cos(2ja)Le_1+\sin(2ja)Le_2$,
i.e. exactly the **mode $m=\pm1$** of $A$; rotations of $\Pi^\perp$ fix the pencil. Offsets are rotation invariant
(rotations fix the centre); translations are **not** symmetries. The *slice* $\mathcal S$: $A$ without mode $\pm1$
($\sum_jA_j\cos(2ja)=\sum_jA_j\sin(2ja)=0$), $\sum_jB_j=0$, $C$ arbitrary.

*Lemma (slice).* Every configuration with $\varepsilon$ small enough is the image under a rotation $g$ (close to the
identity) of a configuration with parameters in $\mathcal S$, $|p|\le c_{d,K}\varepsilon$; $R$ is unchanged.
*Proof.* Let $\mathfrak m\subset\mathfrak{so}(d)$ be the span of the rotation of $\Pi$ and the maps mixing $\Pi$ and
$\Pi^\perp$ (dimension $1+2(d-2)$). The map $(Y,p)\mapsto\exp(Y)\cdot\mathrm{config}(p)$ from $\mathfrak m\times\mathcal S$ to
configurations (normals on $(S^{d-1})^K$, offsets in $\mathbb R^K$) has, at $(0,0)$, differential
$(Y,p)\mapsto(\text{the }(A,B,C)\text{ of }Y)+p$, which is a linear isomorphism onto the full parameter space (by the
description above, $\mathfrak m$ contributes exactly constant $B$ and mode-1 $A$, the complement of $\mathcal S$). The
inverse function theorem gives the claim; $R$ is rotation invariant. $\square$

*Count for $d=3$, $K=4$.* $12$ parameters ($4\times2$ for normals, $4$ offsets) minus $\dim\mathfrak m=1+2(d-2)=3$ $=9$:
- out-of-plane tilts: $A\in\mathrm{span}\{\cos3\theta_j,\sin3\theta_j\}$ (mode 3): **2**;
- in-plane: $B\in\mathrm{span}\{\cos2\theta_j,\sin2\theta_j,(-1)^j\}$: **3** (changing the gaps; constant $B$ = rotation
  about the axis);
- offsets: $C\in\mathrm{span}\{\cos\theta_j,\sin\theta_j\}$ (= translation of the pencil inside $\Pi$, i.e. moving the
  axis off the centre; translation along the axis changes nothing) and $\mathrm{span}\{\cos3\theta_j,\sin3\theta_j\}$: **4**;

($\theta_j=j\pi/4$.) In general: $(K-2)(d-2)$ tilt, $K-1$ in-plane and $K$ offset directions (tilts: $K(d-2)$ minus the
$2(d-2)$ of mode 1).

#### (2)–(3) Expansion and local rigidity

**Theorem E2 (expansion).** For $K\ge3$, $d\ge2$, as $p\to0$:
$F_k=s+\ell_k+q_k+O(|p|^3)$ for every $k\in\mathbb Z_{2K}$, uniformly in $k$, with
$$\ell_k=\tfrac\gamma2(B_k-B_{k-1})-\tfrac12(C_k-C_{k-1}),$$
$$q_k=\frac{|A_k-A_{k-1}|^2}{8s}-\frac s4\bigl(|A_k|^2+|A_{k-1}|^2\bigr)-\frac s8(B_k-B_{k-1})^2-\frac{s}{8\gamma^2}(C_k+C_{k-1})^2 .$$
Hence $R=s+\max_k(\ell_k+q_k)+O(|p|^3)$, and in particular $R=s+\max_k\ell_k+O(|p|^2)$: **tilts do not enter to first
order.**

*Proof.* $F_k$ is a real-analytic function of $p$ near $0$ (E0 formula: $V_k\ne0$, $W_k\ne0$, $\delta_k^2<|W_k|^2$), so
Taylor's theorem gives $O(|p|^3)$ once the 1-jet and 2-jet are identified. Let $T_k$ be $X_k$ rotated by $\pi/2$ in $\Pi$.
Angles: $\langle Q_k,X_k\rangle=s$, $\langle Q_{k-1},X_k\rangle=-s$, $\langle Q_k^\perp,X_k\rangle=\langle Q_{k-1}^\perp,X_k\rangle=\gamma$,
$\langle Q_k,T_k\rangle=\langle Q_{k-1},T_k\rangle=-\gamma$, $\langle Q_k^\perp,T_k\rangle=s$, $\langle Q_{k-1}^\perp,T_k\rangle=-s$
(each is the cosine of an explicit angle difference, e.g. $Q_k^\perp$ at angle $2ka+\frac\pi2$, $X_k$ at $2ka-a+\frac\pi2$).
So, with $1/N=1-\frac12(|A|^2+B^2)+O(3)$:
$\langle V_k,X_k\rangle=s-\frac s4(|A_k|^2+B_k^2+|A_{k-1}|^2+B_{k-1}^2)+\frac\gamma2(B_k-B_{k-1})+O(3)$,
$\langle V_k,T_k\rangle=\frac s2(B_k+B_{k-1})+O(2)$ (the $Q$-parts cancel up to second order),
$\pi_{\Pi^\perp}V_k=\frac12(A_k-A_{k-1})+O(3)$. Then
$|V_k|=\langle V_k,X_k\rangle+\frac{\langle V_k,T_k\rangle^2+|\pi_{\Pi^\perp}V_k|^2}{2s}+O(3)$, which gives
$|V_k|=s+\frac\gamma2(B_k-B_{k-1})-\frac s8(B_k-B_{k-1})^2+\frac{|A_k-A_{k-1}|^2}{8s}-\frac s4(|A_k|^2+|A_{k-1}|^2)+O(3)$
(using $\frac s4(B_k^2+B_{k-1}^2)-\frac s8(B_k+B_{k-1})^2=\frac s8(B_k-B_{k-1})^2$). Finally $|W_k|^2=4\gamma^2+O(|p|)$,
$\sqrt{1-\delta_k^2/|W_k|^2}=1-\delta_k^2/(8\gamma^2)+O(3)$, and $F_k=|V_k|\sqrt{\cdot}-\sigma_k$. The last claims follow from
E1 (its hypotheses hold for small $p$). $\square$

FLOATING POINT check (`local_pencil.py 1`): the formula of E1 agrees with a brute-force computation of $R$ (all sign
patterns, concave program each) to $\le4\cdot10^{-10}$ on 40 random perturbations each for $K=3,4,5$ ($d=3$, scales
$2\cdot10^{-3}$ to $3\cdot10^{-2}$). The larger scales are outside the range where E1's hypothesis is guaranteed (for
$K=5$ it needs $\varepsilon\lesssim0.017$, and $\varepsilon$, a sum of norms, can be several times the scale); agreement
there is extra evidence, not covered by E1.

**Theorem E3 (local rigidity, mixed form).** Let $d\ge3$, $K\ge3$, parameters in the slice $\mathcal S$.
1. *(first order)* $\sum_{k\in\mathbb Z_{2K}}\ell_k=0$, and $L(p):=\max_k\ell_k$ satisfies
   $$L(p)\ \ge\ \max\Bigl(\frac1K\max_j|C_j|,\ \ \frac{\gamma}{2(K-1)}\,\mathrm{osc}(B)\Bigr),\qquad\mathrm{osc}(B)=\max B-\min B .$$
   So $L>0$ on $\{(B,C)\ne0\}$ (in the slice): in-plane changes and offsets raise $R$ **linearly**.
2. *(second order, tilts)* $\frac1{2K}\sum_kq_k\ge\mu_K\,\overline{|A|^2}-\frac s8\overline{(\Delta B)^2}-\frac s{8\gamma^2}\overline{\delta^2}$,
   where bars are means over $\mathbb Z_{2K}$ (equivalently over $j=0,\dots,K-1$), $\Delta B_k=B_k-B_{k-1}$,
   $\delta_k=C_k+C_{k-1}$, and
   $$\mu_K=\gamma\sin(2\pi/K)=\cos\tfrac\pi{2K}\sin\tfrac{2\pi}K\qquad(\mu_3=\tfrac34,\ \mu_4=\cos\tfrac\pi8=0.9239,\ \mu_5=0.9045,\ \mu_6=0.8365).$$
   More precisely $\frac1{2K}\sum_kq^A_k=\sum_{m\text{ odd}}|\hat a_m|^2\,\frac{\sin^2(ma)-\sin^2a}{2s}$ (Fourier modes of
   $A$ on $\mathbb Z_{2K}$, $m$ odd, $-K<m\le K$), which vanishes exactly on mode $\pm1$ (rigid tilts) and is smallest on mode $3$.
3. *(mixed lower bound)* There are $\varepsilon_1,c>0$ (depending on $d,K$) with
   $$R-s_K\ \ge\ c\,\bigl(|B|+|C|+|A|^2\bigr)\qquad\text{for }p\in\mathcal S,\ |p|\le\varepsilon_1 .$$
4. *(sharpness)* (a) Linear terms: along $p=t(0,B,C)$, $(B,C)\ne0$, $R-s=tL(0,B,C)+O(t^2)$ with $L>0$. (b) Quadratic
   term, sharp constant: for $A$ in mode 3 with $\overline{|A|^2}=t^2$ there are $B=O(t^2)$ (and $C=0$) with
   $R-s=\mu_Kt^2+O(t^3)$; and for every family $p\to0$ in $\mathcal S$ with $A\ne0$,
   $\liminf(R-s)/\overline{|A|^2}\ge\mu_K$. So the exponents (1 for $B,C$; 2 for $A$) and the constant $\mu_K$ are sharp,
   and **there is no zero mode**: no direction in the 9-dimensional quotient ($d=3,K=4$) along which $R-s$ vanishes to
   order higher than 2.

*Proof.* 1. $\sum_{k\in\mathbb Z_{2K}}(B_k-B_{k-1})=0=\sum(C_k-C_{k-1})$ (telescoping on a cycle). Pairing $k$ and $k+K$
($B_{k+K}=B_k$, $C_{k+K}=-C_k$): $\ell_k=x_k-z_k$, $\ell_{k+K}=x_k+z_k$ with $x_k=\frac\gamma2\Delta B_k$,
$z_k=\frac12(C_k-C_{k-1})$, $k=0,\dots,K-1$. So $x_k+|z_k|\le L$ for all $k$, and $\sum_{k<K}x_k=0$. Hence
$\sum_k|z_k|\le KL$, each positive $x_k$ is $\le L$, and the sum of the positive $x_k$ is $\le(K-1)L$ (at most $K-1$ of
them are positive, unless all vanish). $B$ changes by $\frac2\gamma x_k$ from index $k-1$ to $k$ around the cycle
$0,\dots,K-1,0$ ($B_{-1}=B_{K-1}$), so $\mathrm{osc}(B)\le\frac2\gamma\sum_kx_k^+\le\frac{2(K-1)}\gamma L$. For $C$:
extend $z_k=\frac12(C_k-C_{k-1})$ to $k\in\mathbb Z_{2K}$; then $z_{k+K}=-z_k$, so $\sum$ of $|z_k|$ over any $K$
consecutive $k$ equals $\sum_{k<K}|z_k|\le KL$. For every $j$, $2C_j=C_j-C_{j-K}=\sum_{k=j-K+1}^{j}(C_k-C_{k-1})=
2\sum_{k=j-K+1}^{j}z_k$, so $|C_j|\le KL$.
2. Parseval on $\mathbb Z_{2K}$: $\overline{|A_k-A_{k-1}|^2}=\sum_m|1-e^{-\mathrm im\pi/K}|^2|\hat a_m|^2=\sum_m4\sin^2(ma)|\hat a_m|^2$,
$\overline{|A_k|^2}=\sum_m|\hat a_m|^2$; so $\overline{q^A}=\sum_m|\hat a_m|^2(\frac{\sin^2(ma)}{2s}-\frac s2)$. In the slice
$|m|\ge3$ (odd, $|m|\le K$), $\sin^2(|m|a)\ge\sin^2(3a)$ as $|m|a\le\frac\pi2$, and
$\frac{\sin^23a-\sin^2a}{2s}=\frac{\sin4a\sin2a}{2\sin a}=\gamma\sin4a=\gamma\sin(2\pi/K)$.
3. By E2 and E1, for $|p|$ small: (I) $R-s\ge L(p)-c_1|p|^2$; (II) $R-s\ge\frac1{2K}\sum_k(F_k-s)=\overline q+O(|p|^3)$
(using $\overline\ell=0$), so by 2., $R-s\ge\mu_K\overline{|A|^2}-c_2(|B|^2+|C|^2)-c_3|p|^3$. Write $P=|B|+|C|$,
$\alpha^2=\overline{|A|^2}$ (comparable to $|A|^2$ with constants depending on $K$). In $\mathcal S$, $\sum_jB_j=0$, so
$\min B\le0\le\max B$ and $|B|_\infty\le\mathrm{osc}(B)$; hence 1 gives $L\ge c_0(|B|+|C|)=c_0P$ with
$c_0=\frac12\min\bigl(\frac1K,\frac\gamma{2(K-1)}\bigr)$ (this is the only use of the slice condition on $B$ in 3). Choose $\kappa=4c_1/c_0$. If $P\ge\kappa|A|^2$: (I) gives $R-s\ge c_0P-c_1|A|^2-c_1P^2\ge\frac{c_0}2P
-c_1P^2\ge\frac{c_0}4P$ for $P\le\frac{c_0}{4c_1}$ (which holds as $P\le2|p|\le2\varepsilon_1$ once
$\varepsilon_1\le\frac{c_0}{8c_1}$), and $\frac{c_0}4P\ge\frac{c_0}8P+\frac{c_0\kappa}8|A|^2$. If $P<\kappa|A|^2$:
(II) gives $R-s\ge\mu_K\alpha^2-c_2\kappa^2|A|^4-c_3(|A|+\kappa|A|^2)^3\ge\frac{\mu_K}2\alpha^2$ for small $|A|$, which
is $\ge c(|A|^2+P)$ for a suitable $c$.
4. (a) is E2 with 1. (b) Given $A$ in mode 3, $q^A_{k+K}=q^A_k$ (since $A_{k+K}=-A_k$ and $q^A$ is quadratic). Solve
$\ell_k=\overline{q^A}-q^A_k$ for all $k$ with $C=0$: this needs $x_k=\overline{q^A}-q^A_k$ ($k<K$), whose sum is $0$, so
$B$ exists (unique up to a constant, which is removed in the slice) with $|B|=O(t^2)$. Then $\ell_k+q_k=\overline{q^A}+O(t^4)$
for all $k$ and $R-s=\overline{q^A}+O(t^3)=\mu_Kt^2+O(t^3)$ (pure mode 3 gives equality in 2.). The liminf: in case
$P\ge|A|^{3/2}$, (I) gives, for $P\le c_0/(2c_1)$,
$R-s\ge c_0P-c_1|A|^2-c_1P^2\ge\frac{c_0}2P-c_1|A|^2\ge\frac{c_0}2|A|^{3/2}-c_1|A|^2$; for $0<|A|<(c_0/(2c_1))^2$ the right
side is positive, and as $0<\alpha^2\le|A|^2$ the ratio $(R-s)/\alpha^2$ is $\ge\frac{c_0}{2|A|^{1/2}}-c_1\to\infty$. In case
$P<|A|^{3/2}$ (then $P\le|A|$ for $|A|\le1$, so $|p|\le|A|$), (II) gives
$R-s\ge\mu_K\alpha^2-c_2P^2-c_3|p|^3\ge\mu_K\alpha^2-O(|A|^3)$, and $|A|^3=O(\alpha^3)$. In both cases
$\liminf(R-s)/\alpha^2\ge\mu_K$. $\square$

FLOATING POINT checks. `local_pencil.py 2`: minimising the E1 formula over $B$ (and over $B,C$) along mode-3 tilts gives
$(R-s)/t^2=0.749967,\ 0.923840,\ 0.904468,\ 0.836451$ at $t=0.005$ for $K=3,4,5,6$, against $\mu_K=0.75,\,0.923880,\,0.904508,\,0.836516$;
allowing offsets does not lower it beyond $O(t^3)$. `local_pencil.py 6` ($K=4$, 400 random slice perturbations per scale
$10^{-3},10^{-2},3\cdot10^{-2}$, sup norms): $\min(R-s)/(|B|+|C|+|A|^2)=0.21,\,0.26,\,0.24$, while
$\min(R-s)/(|A|+|B|+|C|)\to0$ (quadratic directions) and $\min(R-s)/(|A|+|B|+|C|)^2\approx0.74$–$0.93$.

*Relation to A4 (out-of-plane rate).* (Rewritten in round 10; the $\lambda_{\min}$ bookkeeping and the Claim were
REFEREED in round 11, Claim accepted with fixes, applied.)
Let $d=3$, central planes ($C=0$), parameters in the slice, and $M:=\frac1K\sum_jU_jU_j^{\mathsf T}$, $\lambda_{\min}$ its least
eigenvalue (rotation, sign and relabelling invariant). With $A_j=a_je_3$,
$U_j=(Q_j+a_je_3+B_jQ_j^\perp)/N_j$: the $e_3e_3$-entry of $M$ is $\frac1K\sum_ja_j^2/N_j^2=\overline{|A|^2}(1+O(|p|^2))$; the
$\Pi$–$e_3$ entries are $\frac1K\sum_ja_j(Q_j+B_jQ_j^\perp)/N_j^2=\frac1K\sum_ja_jQ_j+O(|A||p|)=O(|A||p|)$, as
$\sum_ja_jQ_j=0$ (no mode 1: **this uses the slice**; off the slice it fails, e.g. FLOATING POINT, referee round 11:
$K=4$, $a_j=10^{-2}(\cos3\theta_j+\cos\theta_j)$ gives $\lambda_{\min}/\overline{a^2}=0.49985$) and $1/N_j^2=1+O(|p|^2)$; the
$\Pi$-block is $\frac12I+O(|p|)$. By the Schur complement, $\lambda_{\min}=M_{33}-O(|A|^2|p|^2)$, and $|A|^2\le K\,\overline{|A|^2}$, so
$$\lambda_{\min}=\overline{|A|^2}\,\bigl(1+O(|p|^2)\bigr)\qquad(\text{slice parameters}).$$
*The set.* For $\varepsilon_1>0$ let $\mathcal U(\varepsilon_1)$ be the set of central configurations ($K$ unit normals in
$\mathbb R^3$, $C=0$) that are the image, under a rotation, sign changes of normals and a relabelling, of a slice
configuration $\mathrm{config}(A,B,0)$ with $|p|\le\varepsilon_1$. $\mathrm{cov}$ and $\lambda_{\min}$ are invariant under all three
operations, so they may be computed on the slice representative. Take $\varepsilon_1$ at most the $\varepsilon_1$ of E3.3.
By the slice lemma (offsets are rotation invariant, so $C=0$ is kept), every central configuration whose $\varepsilon$ (after
the best relabelling and signs, i.e. $\mathrm{dist}$ of Section E6 with $C=0$) is $\le\varepsilon_1/c_{3,K}$ lies in
$\mathcal U(\varepsilon_1)$; so the Claim covers all central configurations near the pencil.
*Claim.* For $\lambda>0$ small, $m(\lambda):=\min\{\mathrm{cov}(U):U\in\mathcal U(\varepsilon_1),\ \lambda_{\min}(U)=\lambda\}$ exists
(the minimum is attained) and
$$m(\lambda)=s_K+\mu_K\lambda+o(\lambda)\qquad(\lambda\to0).$$
Equivalently: for every $c<c_K:=\mu_K/s_K$ there is $\lambda_0(c)>0$ with $\mathrm{cov}(U)\ge s_K(1+c\,\lambda_{\min}(U))$ for all
$U\in\mathcal U(\varepsilon_1)$ with $\lambda_{\min}(U)\le\lambda_0(c)$; and no $c>c_K$ has this property.
*Proof.* Attainment: $\mathcal U(\varepsilon_1)$ is compact (continuous image of the compact set of slice parameters with
$|p|\le\varepsilon_1$ times $SO(3)$ times the finite group of signs and relabellings), $\lambda_{\min}$ and $\mathrm{cov}$ are
continuous, so $\{\lambda_{\min}=\lambda\}\cap\mathcal U(\varepsilon_1)$ is compact; it is nonempty for small $\lambda$ by the
upper-bound family below.
Upper bound: take $A=tA_0$ with $A_0$ pure mode 3, $\overline{|A_0|^2}=1$, and the $B$ of E3.4(b). That $B$ solves a linear
system with right side $\overline{q^A}-q^A_k$, quadratic in $A$, normalised by $\sum B_j=0$; so $B=t^2B_0$ with $B_0$ fixed.
The family $p(t)=(tA_0,t^2B_0,0)$ is continuous in $t$, lies in $\mathcal U(\varepsilon_1)$ for small $t$, and has
$\lambda_{\min}(t)=t^2(1+O(t^2))$, continuous with $\lambda_{\min}(0)=0$; by the intermediate value theorem every small
$\lambda>0$ is $\lambda_{\min}(t)$ for some $t$ with $t^2=\lambda(1+O(\lambda))$. There $\mathrm{cov}-s_K=\mu_Kt^2+O(t^3)=
\mu_K\lambda+O(\lambda^{3/2})$. So $m(\lambda)\le s_K+\mu_K\lambda+O(\lambda^{3/2})$; in particular no $c>c_K$ is admissible.
Lower bound, by contradiction (this makes the $o(\lambda)$ uniform over $\mathcal U(\varepsilon_1)$): suppose there are
$\delta>0$ and $U^m\in\mathcal U(\varepsilon_1)$ with $\lambda_m:=\lambda_{\min}(U^m)\to0$, $\lambda_m>0$ and
$\mathrm{cov}(U^m)-s_K\le(\mu_K-\delta)\lambda_m$. Let $p_m=(A^m,B^m,0)$ be slice representatives. As $\lambda_m>0$, $A^m\ne0$ (if
$A=0$ all normals lie in $\Pi$ and $\lambda_{\min}=0$). By E3.3 with $C=0$, $c(|B^m|+|A^m|^2)\le\mathrm{cov}(U^m)-s_K\le
\mu_K\lambda_m\to0$, so $p_m\to0$. Then $\lambda_m/\overline{|A^m|^2}\to1$ by the display above, and E3.4(b) (applicable: $p_m\to0$ in
$\mathcal S$, $A^m\ne0$) gives $\liminf(\mathrm{cov}(U^m)-s_K)/\lambda_m=\liminf(R-s)/\overline{|A^m|^2}\ge\mu_K$, contradicting
$\le\mu_K-\delta$. Hence for every $\delta>0$ there is $\lambda_0$ with $\mathrm{cov}-s_K\ge(\mu_K-\delta)\lambda_{\min}$ on
$\mathcal U(\varepsilon_1)\cap\{0<\lambda_{\min}\le\lambda_0\}$ (and trivially when $\lambda_{\min}=0$, as $\mathrm{cov}\ge s_K$ by A2).
With $c=(\mu_K-\delta)/s_K$ this is the equivalent form. $\square$

So, locally and for central planes, $c_K=\mu_K/s_K$ is the **supremum** of the admissible constants $c$ in
$\mathrm{cov}\ge s_K(1+c\lambda_{\min})$ (for $\lambda_{\min}\le\lambda_0$, as $\lambda_0\to0$); it is **not itself admissible**
as far as the evidence goes: FLOATING POINT (referee round 11, Nelder–Mead, optimum re-evaluated at 50 digits with
mpmath) found slice configurations with $\mathrm{cov}-s_K-\mu_K\lambda_{\min}=-5.6\cdot10^{-9}$ ($K=3$) and $-1.9\cdot10^{-9}$
($K=4$) at $\lambda_{\min}=10^{-4}$ (deficit about $-0.56\lambda^2$ for $K=3$). Values:
$$c_K=\mu_K/s_K=\sin\tfrac{2\pi}K\cot\tfrac\pi{2K}:\quad c_3=\tfrac32,\ c_4=1+\sqrt2=2.41421,\ c_5=2.92705,\ c_6=3.23205,\qquad c_K\uparrow4 .$$
This is not an approximation valid for all configurations: when $B\ne0$, $\mathrm{cov}-s_K$ is of order $|B|\gg\lambda_{\min}$.
*Comparison with Section 2.4 (FLOATING POINT A4):* the A4 ratios at small $\delta$ are $1.500$ ($K=3$), $2.414$ ($K=4$) and
$2.994,\,2.974$ ($K=5$, stated there to be upper bounds from an unconverged run); they agree with $c_3,c_4$ and are
consistent with $c_5=2.92705$. Section 2.4 said "the ratio … grows roughly linearly in $K$" and, as a HEURISTIC
extrapolation from three values, "If $c_K$ grows linearly in $K$ …, then $\lambda_{\min}\lesssim\eta/(0.6K)$". What the
local result refutes: since mode-3 families give $\mathrm{cov}=s_K(1+c_K\lambda_{\min}+o(\lambda_{\min}))$ with $c_K<4$, no
lower bound $\mathrm{cov}\ge s_K(1+cK\lambda_{\min})$ for all small $\lambda_{\min}$, with $c>0$ fixed, can hold once
$K>4/c$. It does not refute any statement about larger $\lambda_{\min}$: the neighbourhood of E1 has size
$\varepsilon\lesssim s_K^3$, so nothing here is uniform in $K$.
*Relation to conjecture (Z$_q$)* (Section 1: "$\mathrm{cov}(U)\ge s_k(1+c_k\lambda_{\min}(U))$ for $\lambda_{\min}(U)$ small"):
the Claim proves it for $d=3$, central planes, configurations in $\mathcal U(\varepsilon_1)$ (a $K$-dependent neighbourhood
of the regular pencil), with **every constant $c<c_K$** (for $\lambda_{\min}\le\lambda_0(c)$), not with $c=c_K$ itself. It does
not prove (Z$_q$) as stated, which is not restricted to a neighbourhood. (Suggestion, not done: combining the Claim with the qualitative A2 by compactness looks
like it would give (Z$_q$) for $d=3$ with some constant $c_K>0$; not written out, not claimed.)

#### (4) Comparison with Proposition prop:window, and the window for all $K$

*Notation for this subsection (renamed in round 10 to avoid clashes with E1–E3):* $\theta_j$ are angles between
consecutive normals (not the linear terms $\ell_k$ of E2), $\mu_{\rm off}=\max_k|m_k|$ (not $\mu_K$), $\lambda_i,\lambda_i'$ the
propagation coefficients, $r_i$ the propagation error, $\Delta_k$ the arcsine differences (not $\delta_k=C_k+C_{k-1}$),
$\Sigma_i(h)$ the arcsine sums (not the tilts $A_j$), $\mathcal C_k(h)$ the caps (not the offsets $C_j$), and $\rho_S$ the
covering radius over the sphere (the paper's $\rho(P)$ is over the ball; $\rho_S\le\rho(P)$).

HEURISTIC dictionary (not a proof; an analogy between the two arguments). Step 1 of prop:window (two nearly opposite
caps meet, by averaging) parallels "$\sum_k\ell_k=0$ and $R\ge$ the mean of the $F_k$" in E2/E3: its $\Lambda\ge\pi$ is the
path inequality of E1′ (the tilt term $\Lambda-\pi\ge0$ is second order), its $\frac12|\Delta_{j+1}-\Delta_j|$ plays the role of
the linear offset gain $|\sigma_k|$ (an offset helps one of the two antipodal maximisers $X_k$, $X_{k+K}$ and hurts the
other, so the max gains), and its $\chi$ plays the role of the second-order offset loss $-s\delta_k^2/(8\gamma^2)$ in $q_k$
(only an analogy: $\chi$ penalises each $m_i^2$ separately, E2 penalises $(C_k+C_{k-1})^2$). Step 2 (the middle caps contain
the meeting point) corresponds to the "inactive planes" margin $\sin3a-\sin a$ in E1. In the proof of E5 below, the shape
$\mu_{\rm off}+\alpha\le\tau_K$ is used only in Step 2; Step 1 uses only $\Lambda\ge\pi$ and $s+h+\mu_{\rm off}<1$, with no
condition on $\alpha$. Step 1 does need an offset bound: in the proof below it is $\mu_{\rm off}\le\tau_K$ (to have
$K\kappa_0\mu_{\rm off}<2$); for $K=4$ the claim that Step 1 holds for all offsets $\le3/5$ is in
`experiments/simplex_d3/local_lemma.md`, "Addendum: Step 1 for offsets up to 3/5" (cited in a comment at line 1339 of
`paper1/main_short.tex`); I did not re-check it. For general $K$, the offset range for which Step 1 holds is not determined
here.

**Proposition E4 (window for all $K\ge3$).** Let $d\ge3$, $K\ge3$, $a=\pi/(2K)$, $s=s_K$,
$\tau_K:=s\tan a\cot2a=\frac s2(1-\tan^2a)$ ($\tau_3=\frac16$, $\tau_4=(\sqrt2-1)s_4=0.1585$, $\tau_5=0.1382$,
$\tau_6=0.1201$, $\tau_K/s_K\to\frac12$). Let $H_k=\{\langle y,u_k\rangle=m_k\}$, $k=0,\dots,K-1$, $|u_k|=1$, $|m_k|\le M$, and
suppose there are signs $\zeta_k$, orthonormal $e_1,e_2$ and $\alpha\ge0$ with $|\zeta_ku_k-q_k|\le\alpha$
($q_k=\cos(2ka)e_1+\sin(2ka)e_2$) and $M+\alpha\le\tau_K$. Then some $x\in S^{d-1}$ has $\mathrm{dist}(x,H_k)\ge s_K$ for all
$k$.

E4 follows from the proof of E5 at $h=0$, with $\kappa$ replaced by $\kappa_0=\arcsin''(s+\tau_K)$ (see the end of that proof).

**Theorem E5 (quantitative window).** In the setting of E4, let $c_k=\zeta_ku_k$, $c_{k+K}=-c_k$ ($k\in\mathbb Z_{2K}$),
$\theta_j=\angle(c_j,c_{j+1})$, $\Lambda=\sum_{j=0}^{K-1}\theta_j$ ($\ge\pi$), $G=\max_{j<K}\theta_j$, $\mu_{\rm off}=\max_k|m_k|$,
$\nu=\sqrt{1-(s+\tau_K)^2}$, and $\kappa=\arcsin''(s+2\tau_K)=\frac{s+2\tau_K}{(1-(s+2\tau_K)^2)^{3/2}}$. Then
$$\rho_S\ :=\ \max_{x\in S^{d-1}}\min_k\mathrm{dist}(x,H_k)\ \ge\ s_K+\min\Bigl\{\tau_K,\ \frac\nu2\max\Bigl[\frac{\Lambda-\pi+\mu_{\rm off}(2-K\kappa\mu_{\rm off})}K,\ \ G-\frac\pi K-\kappa\mu_{\rm off}^2\Bigr]\Bigr\}$$
whenever the max is $\ge0$, and $\rho_S\ge s_K$ in any case (E4). (When the max is negative the inequality is trivial
anyway, since $\rho_S\ge s_K$.) For $K=4$: $\nu=2^{-1/4}=0.8409$, $\kappa=1.918852\ldots\le1.9189$, $4\kappa\le7.676$, so
$$\rho_S-\sin\tfrac\pi8\ \ge\ \min\Bigl\{0.1585,\ 0.4204\max\bigl[\tfrac14(\Lambda-\pi)+\tfrac14\mu_{\rm off}(2-7.676\mu_{\rm off}),\ G-\tfrac\pi4-1.9189\mu_{\rm off}^2\bigr]\Bigr\}$$
(all constants rounded in the safe direction), and in the window $2-7.676\mu_{\rm off}\ge2-7.676\tau_4\ge0.78$ (exactly
$0.7833$). Also $G-\frac\pi K\ge\frac1{2K}\sum_j|\theta_j-\frac\pi K|$ (as $\sum_j(\theta_j-\frac\pi K)=\Lambda-\pi\ge0$).

*Proof.* (Generalising the paper's proof of prop:window.) For $h\in[0,\tau_K]$ let
$t_k(h)=s+h+\zeta_km_{i(k)}$ ($i(k)=k\bmod K$, $\zeta_{k+K}=-\zeta_k$), $|t_k(h)|\le s+2\tau_K<1$ (as $\tau_K<s/2$ and
$s\le\frac12$), caps $\mathcal C_k(h)=\{x\in S^{d-1}:\langle x,c_k\rangle\ge t_k(h)\}$ of angular radius $\frac\pi2-\beta_k(h)$,
$\beta_k(h)=\arcsin t_k(h)$. If $x\in\mathcal C_k(h)$ then $\zeta_k(\langle x,u_{i(k)}\rangle-m_{i(k)})\ge s+h$, so
$\mathrm{dist}(x,H_{i(k)})\ge s+h$. It suffices to find $x$ in $K$ consecutive caps $\mathcal C_k(h),\dots,\mathcal C_{k+K-1}(h)$
(they belong to the $K$ distinct planes).
*Step 1.* Caps $\mathcal C_j(h)$ and $\mathcal C_{j+K+1}(h)$ have centres $c_j$, $-c_{j+1}$ at angle $\pi-\theta_j$ and radii summing to
$\pi-\beta_j-\beta_{j+K+1}$; they meet if $\Phi_j:=\theta_j-\beta_j(h)-\beta_{j+K+1}(h)\ge0$ (paper's criterion for two
caps). With $\Sigma_i(h)=\arcsin(s+h+m_i)+\arcsin(s+h-m_i)$, $\Delta_k=\beta_k-\beta_{k+K}$:
$\Phi_j+\Phi_{j+K}=2\theta_j-\Sigma_{i(j)}-\Sigma_{i(j+1)}$, $\Phi_j-\Phi_{j+K}=\Delta_{j+1}-\Delta_j$, so
$\max(\Phi_j,\Phi_{j+K})=\theta_j-\frac12(\Sigma_{i(j)}+\Sigma_{i(j+1)})+\frac12|\Delta_{j+1}-\Delta_j|$.
(i) Averaging over $j=0,\dots,K-1$: $\max_j\Phi_j\ge\frac1K[\Lambda-\sum_i\Sigma_i(h)+\frac12\sum_j|\Delta_{j+1}-\Delta_j|]$. Here
$\Lambda\ge\pi$ (path from $c_0$ to $c_K=-c_0$); $\frac12\sum_j|\Delta_{j+1}-\Delta_j|\ge\max_k|\Delta_k|=D_h(\mu_{\rm off})$
(the summands are $K$-periodic as $\Delta_{k+K}=-\Delta_k$, and over a window $a,\dots,a+K-1$ they sum to
$\ge|\Delta_{a+K}-\Delta_a|=2|\Delta_a|$; $\Delta_k=D_h(\zeta_km_{i(k)})$ with $D_h(t)=\arcsin(s+h+t)-\arcsin(s+h-t)$
odd and increasing), and $D_h(\mu_{\rm off})\ge2\mu_{\rm off}$ ($\arcsin'\ge1$). And $\sum_i\Sigma_i(h)=2K\arcsin(s+h)+\sum_i\chi_h(m_i)$ with
$\chi_h(t)=\arcsin(s+h+t)+\arcsin(s+h-t)-2\arcsin(s+h)$, which is even, nondecreasing in $|t|$ ($\arcsin'$ is even and
increasing in $|y|$) and $\le t^2\arcsin''(s+h+|t|)\le\kappa t^2$ for $|t|\le\mu_{\rm off}$
($\chi_h(t)=\int_0^{|t|}\int_{s+h-u}^{s+h+u}\arcsin''\,dv\,du$, and on $[s+h-u,s+h+u]$, $\arcsin''(v)=v(1-v^2)^{-3/2}\le\arcsin''(s+h+u)$
as $\arcsin''$ is increasing on $(-1,1)$; and $s+h+|t|\le s+2\tau_K$). With $2K\arcsin s=\pi$:
$$\max_j\Phi_j\ \ge\ \tfrac1K\bigl[\Lambda-\pi+2\mu_{\rm off}-K\kappa\mu_{\rm off}^2\bigr]-2\bigl(\arcsin(s+h)-\arcsin s\bigr).$$
(ii) Taking $j$ with $\theta_j=G$: $\max_j\Phi_j\ge\max(\Phi_j,\Phi_{j+K})\ge G-\frac12(\Sigma_{i(j)}+\Sigma_{i(j+1)})\ge
G-\frac\pi K-\kappa\mu_{\rm off}^2-2(\arcsin(s+h)-\arcsin s)$.
Finally $\arcsin(s+h)-\arcsin s\le h/\sqrt{1-(s+h)^2}\le h/\nu$ for $h\le\tau_K$.
*Step 2.* Let $\Phi_j\ge0$, $k=j+K+1$ (so $k+K-1=j$), and $x\in\mathcal C_k(h)\cap\mathcal C_{k+K-1}(h)$. So
$\langle x,c_k\rangle,\langle x,c_{k+K-1}\rangle\ge s+h-M$. For $1\le i\le K-2$, $q_{k+i}=\lambda_iq_k+\lambda_i'q_{k+K-1}$ with
$\lambda_i=\frac{\sin((K-1-i)2a)}{\sin((K-1)2a)}\ge0$, $\lambda_i'=\frac{\sin(2ia)}{\sin((K-1)2a)}\ge0$ (the angle from
$q_k$ to $q_{k+K-1}$ is $(K-1)2a<\pi$, and $q_{k+i}$ lies between), and
$S_i:=\lambda_i+\lambda_i'=\frac{\cos((K-1-2i)a)}{\sin a}\ge S:=\frac{\sin3a}{\sin a}$ (sum-to-product; the minimum is at
$i=1,K-2$). As $|c_l-q_l|\le\alpha$ for all $l\in\mathbb Z_{2K}$, $r_i:=c_{k+i}-\lambda_ic_k-\lambda_i'c_{k+K-1}$ has
$|r_i|\le(1+S_i)\alpha$, so $\langle x,c_{k+i}\rangle\ge S_i(s+h-M)-(1+S_i)\alpha$. This is $\ge s+h+M\ge t_{k+i}(h)$ iff
$(S_i-1)(s+h)\ge(S_i+1)(M+\alpha)$, which follows from $(S-1)s\ge(S+1)\tau_K$ (as $\frac{S_i-1}{S_i+1}$ increases with
$S_i$, and $h\ge0$), i.e. $\tau_K\le s\frac{\sin3a-\sin a}{\sin3a+\sin a}=s\frac{2\cos2a\sin a}{2\sin2a\cos a}=s\tan a\cot2a$:
the definition of $\tau_K$. So $x\in\mathcal C_k(h)\cap\dots\cap\mathcal C_{k+K-1}(h)$ and $\rho_S\ge s+h$.
*Conclusion.* If the bracket in (i) or the quantity in (ii) (without the $h$-term) is $\ge2h/\nu$ for some
$h\in[0,\tau_K]$, then $\rho_S\ge s+h$; taking the largest such $h$ gives the displayed bound. For E4 ($h=0$) one needs
$\max_j\Phi_j\ge0$; at $h=0$ the sharper constant $\kappa_0=\arcsin''(s+\tau_K)$ may replace $\kappa$ ($|t|\le\mu_{\rm off}\le\tau_K$),
and then (i) is $\ge\frac{\mu_{\rm off}}K(2-K\kappa_0\mu_{\rm off})\ge\frac{\mu_{\rm off}}K(2-K\kappa_0\tau_K)\ge0$ because
$K\kappa_0\tau_K\le0.81$ for all $K\ge3$: $K=3$: $\kappa_0=\arcsin''(\frac23)=1.610$, $3\cdot1.610\cdot\frac16=0.805$; $K=4$:
$\arcsin''(\sqrt2s_4)=0.910$, $4\cdot0.910\cdot0.1585=0.577$; $K\ge5$: $s+\tau_K\le\frac32s\le0.4636$,
$\kappa_0\le0.4636/(1-0.4636^2)^{3/2}\le0.667$ and $K\tau_K\le Ks/2\le\pi/4$, product $\le0.53$. (With $\kappa$ in place of
$\kappa_0$ this can fail: for $K=3$, $3\kappa\tau_3=2.467>2$; so E4 is not literally E5 at $h=0$.) $K=4$ constants:
$s+\tau_4=\sqrt2s_4$, $(\sqrt2s_4)^2=1-2^{-1/2}$, $\nu=2^{-1/4}$; $s+2\tau_4=(2\sqrt2-1)s_4=0.6997088$,
$(s+2\tau_4)^2=0.4895924$, $\kappa=1.918852\ldots$ (mpmath, 30 digits; FLOATING POINT in the sense of high precision, not
a certificate), rounded up to $1.9189$, and $4\kappa=7.675410\ldots\le7.676$. $\square$

FLOATING POINT check (`local_pencil.py 8`, redone in round 10 with $\rho_S$, the max over the **sphere**, as in the
statement; estimated from below by random sampling on $S^{d-1}$ plus SLSQP with the constraint $|x|=1$, over all
sign patterns, re-evaluated at the normalised point, so a pass is meaningful): see Section 6 for the numbers. (Before
round 10 the check compared with $R-s$, the max over the ball, which is $\ge\rho_S-s$ and so tested a weaker
statement.)

So **the eight-cap argument extends to every $K\ge3$** (in every $d\ge3$; nothing uses $d=3$), with the propagation
identity $q_{k+i}=\lambda_iq_k+\lambda_i'q_{k+K-1}$ replacing $q_{k+1}=\sqrt2q_k+q_{k+3}$, and window
$M+\alpha\le\frac{s_K}2(1-\tan^2\frac\pi{2K})$. For $K=\binom n3$ this concerns plane families near a regular $K$-pencil;
whether spanned configurations can be there is the near-central question of B2/B3.

To turn E5 into a statement in the slice coordinates (FLOATING POINT checked, proof only sketched): $\mu_{\rm off}=|C|_\infty$;
$G-\pi/K\ge\frac1{2K}\sum|\theta_j-\pi/K|$ controls $B$ linearly (to first order $\theta_j-\pi/K=\Delta B_{j+1}+O(|p|^2)$, with
$\Delta B_k=B_k-B_{k-1}$); and $\Lambda-\pi$ controls the tilts quadratically:
$\Lambda-\pi=\frac2\gamma\sum_{k=1}^{K}(|V_k|-s)+\frac s{\gamma^3}\sum(|V_k|-s)^2+O(3)$ (from $\omega_k=2\arcsin|V_k|$),
and by E2 the $B$-terms cancel, leaving $\Lambda-\pi=\frac{2K}\gamma\overline{q^A}+O(|p|^3)\ge2K\sin(2\pi/K)\,\overline{|A|^2}-O(|p|^3)$
(FLOATING POINT check: $(\Lambda-\pi)/t^2=7.9994$ vs $8$ for $K=4$, mode 3, $t=0.005$). With E5 this gives
$\rho_S-s\ge\nu\sin(2\pi/K)\overline{|A|^2}-O(|p|^3)$ (for $K=4$: $0.84\,\overline{|A|^2}$ against the sharp $0.92$). An explicit
non-asymptotic lower bound for $\Lambda-\pi$ in terms of the distance of the $c_j$ to a great circle is **open** (it is
a stability lemma for spherical polygons joining antipodal points; I have a proof sketch via spherical ellipses, not
written out).

#### Tetrahedra ($n=4$, $d=3$): local quantitative rigidity

For a tetrahedron $P\subset B^3$, $\mathcal H_P$ = its four facet planes and $\rho(P)=R$ of these planes; conversely four
planes in general position are the facet planes of exactly one tetrahedron (the bounded cell), whose vertices are the
four triple intersections. So the spanned constraint is: *the four triple intersections lie in $B^3$*.

**Distance to the pencils (defined in round 10).** For $K$ planes $H_j=\{\langle x,U_j\rangle=C_j\}$, $|U_j|=1$, put
$$\mathrm{dist}(\mathcal H):=\min_{\sigma,\ \zeta,\ g}\ \max_j\bigl(|\zeta_jU_{\sigma(j)}-gQ_j|+|C_{\sigma(j)}|\bigr),$$
the minimum over labellings $\sigma$ (permutations of $\{0,\dots,K-1\}$), signs $\zeta\in\{\pm1\}^K$ and rotations
$g\in SO(d)$: the $\varepsilon$ of E1 after the best relabelling, sign change and rotation. The minimum is attained (finitely
many $(\sigma,\zeta)$, $SO(d)$ compact, the objective continuous in $g$). It is invariant under
rotations, relabelling and sign changes, and $\mathrm{dist}=0$ exactly on the regular central $K$-pencils. $\Phi$ below is
measured with this distance **on planes**, not on vertices: the needles $P_t$ of 3(a) shrink to the single point $\{0\}$
(vertices $O(t^2)$), which spans no planes, so a distance on vertex sets would be $O(t^2)$ while $\mathrm{dist}\asymp t$.
Two facts used below. (D1) *Lipschitz:* for planes $H,H'$ (unit normals, any labelling),
$|R(\mathcal H)-R(\mathcal H')|\le\max_j(|U_j-U'_j|+|C_j-C'_j|)$, since each $|\langle x,U_j\rangle-C_j|$ changes by at most
that on $B^d$, and min and max preserve the bound; with the invariances and $R=s_K$ at the pencil,
$R(\mathcal H)-s_K\le\mathrm{dist}(\mathcal H)$ for every family. (D2) *Tilt bound:* if $\mathrm{dist}(\mathcal H)\le\delta$ (realised by
$\sigma,\zeta,g$) and $n:=ge_3$ ($d=3$), then $|\langle U_{\sigma(j)},n\rangle|=|\langle\zeta_jU_{\sigma(j)}-gQ_j,n\rangle|\le\delta$
for all $j$, so $\lambda_{\min}\bigl(\frac1K\sum_jU_jU_j^{\mathsf T}\bigr)\le n^{\mathsf T}\bigl(\frac1K\sum_jU_jU_j^{\mathsf T}\bigr)n\le\delta^2$.

**Theorem E6 (tetrahedra near the extremal pencil).** Let $s=\sin(\pi/8)$.
1. (*explicit*) If the facet planes of $P$ satisfy the hypotheses of prop:window ($M+\alpha\le(\sqrt2-1)s$), then, with
   $\Lambda$, $G$, $\mu_{\rm off}$ as in E5 for $K=4$ ($c_k=\zeta_ku_k$, $\theta_j=\angle(c_j,c_{j+1})$, $\Lambda=\sum_{j<4}\theta_j$,
   $G=\max_{j<4}\theta_j$, $\mu_{\rm off}=\max_k|m_k|$),
   $\rho(P)-s\ge\min\{0.1585,\ 0.4204\max[\frac14(\Lambda-\pi)+\frac14\mu_{\rm off}(2-7.676\mu_{\rm off}),\ G-\frac\pi4-1.9189\mu_{\rm off}^2]\}$.
2. (*mixed rigidity*) There are $\varepsilon_1,c>0$ such that, if $\mathrm{dist}(\mathcal H_P)\le\varepsilon_1$, then in slice
   coordinates $\rho(P)-s\ge c(|B|+|C|+|A|^2)$; in particular $\rho(P)-s\ge c'\,\mathrm{dist}(\mathcal H_P)^2$.
3. (*both regimes occur for tetrahedra; the spanned constraint does not change the exponents*) (a) *Needles:* for
   $A_j=t\cos(3j\pi/4-\frac\pi7)e_3$, the $B=B(t)=O(t^2)$ of E3.4(b) (rescaled: here $\overline{|A|^2}=t^2/2$, not $t^2$) with
   $\sum_jB_j=0$, and $C=t^3(1,1,1,1)$, the four planes bound a tetrahedron $P_t$ with all vertices within $O(t^2)$ of the
   centre, $\mathrm{dist}(\mathcal H_{P_t})\asymp t$ (precisely $t/2\le\mathrm{dist}\le c\,t$ for small $t$) and
   $\rho(P_t)-s=\mu_4\overline{|A|^2}+O(t^3)=\frac{\cos(\pi/8)}2t^2+O(t^3)$. So the bound $c'\,\mathrm{dist}^2$ is attained up to the
   constant, and $\Phi(t)=t$ (linear in the full distance) is **false**. (b) *Fixed-base clusters:* for $b\in(0,\sqrt2-1)$ fixed
   and the vertices $p_k(L)=(b\,x_k,\ L\,\mathrm{Re}\frac1{\mathrm i-x_k},\ L\,\mathrm{Im}\frac1{\mathrm i-x_k})$,
   $x_k=-\cot\frac{(2k+1)\pi}8$ ($k=0,\dots,3$; axis $e_1$; the B2(e) moment-curve type), there are $c_b,L_b>0$ with
   $c_bL\le\rho(P_L)-s\le\mathrm{dist}(\mathcal H_{P_L})\le L/c_b$ for $0<L\le L_b$; so $\rho-s\asymp\mathrm{dist}$ (linear).

*Proof.* 1: E5 with $K=4$ applies to any four planes; $\rho_S\le\rho(P)$ (sphere versus ball), and when the bracket is
negative the inequality is trivial since $\rho(P)\ge s$ by prop:window. 2: if $\mathrm{dist}\le\varepsilon_1$, relabel, change
signs and rotate (none of which changes $\rho$) so that $\varepsilon\le\varepsilon_1$; the slice lemma gives slice parameters
$p$ with $|p|\le c_{3,4}\varepsilon$, and E3.3 gives the first claim. Conversely, the slice representative is $g\cdot\mathrm{config}(p)$
and $|U_j(p)-Q_j|+|C_j|\le c|p|$ from the parametrisation, so $\mathrm{dist}\le c|p|$; and for $|p|\le1$,
$|B|+|C|+|A|^2\ge|p|^2\ge\mathrm{dist}^2/c^2$ ($|p|$ the max norm).
3(a). The facet planes are $H_j=\{\langle x,U_j\rangle=C_j\}$ with $U_j=(Q_j+A_j+B_jQ_j^\perp)/N_j$. For a triple $F$ the vertex
$v_F$ solves $M_Fv=C_F$ with rows $U_j^{\mathsf T}$ ($j\in F$). Up to the factors $N_j$, $\det M_F=t\,D_F+O(t^3)$ where
$D_F=\det[\cos\theta_j,\sin\theta_j,\cos(3\theta_j-\frac\pi7)]_{j\in F}$ ($\theta_j=j\pi/4$): the third column is
$t\cos(3\theta_j-\frac\pi7)$, and the $B$-terms, $O(t^2)$, enter the first two columns, so they contribute $O(t\cdot t^2)$. By exact
computation (sympy; the closed forms are sums of cosines of multiples of $\pi/28$) the four $D_F$ are
$2\sin\frac{3\pi}{28}\approx0.660$, $\approx1.802$, $\approx1.888$, $\approx0.868$, all nonzero (at phase $0$ instead of
$\frac\pi7$ one of them vanishes, so a generic phase is needed). The adjugate of $M_F$ is $O(1)$, so
$|v_F|\le|\mathrm{adj}M_F||C_F|/|\det M_F|=O(t^3)/(t|D_F|/2)=O(t^2)$. No point lies on all four planes: the $4\times4$
determinant with rows $(U_j^{\mathsf T}N_j,-C_j)$ is, by multilinearity in the columns (third column $t\cos(\cdot)$, fourth
$-t^3$), $-t\cdot t^3\cdot(\det[\cos\theta_j,\sin\theta_j,\cos(3\theta_j-\frac\pi7),1]+O(t^2))$, and the exact value of that
determinant is $\approx-0.1214\ne0$. So for small $t\ne0$ every three planes meet in one point, the four do not, and the
four planes are the facet planes of the tetrahedron with vertices $v_F$ (elementary: $v_F$ lies on the three planes of
$F$ and not on the fourth, so the four points are affinely independent). So $P_t\subset B^3$. By E1, E2 with this $p$
($|C|=t^3$, $|B|=O(t^2)$): $R=s+\max_k(\ell_k+q_k)+O(t^3)$, and by the choice of $B$ (E3.4(b), rescaled)
$\ell_k+q^A_k=\overline{q^A}$ for all $k$, while the $C$-part of $\ell_k$ is $O(t^3)$ and the $B,C$-parts of $q_k$ are
$O(t^4)$. Mode 3 gives $\overline{q^A}=\mu_4\overline{|A|^2}$, $\overline{|A|^2}=t^2/2$.
*$\mathrm{dist}\asymp t$.* Upper: the identity labelling, signs and rotation give $\mathrm{dist}\le\max_j(|U_j-Q_j|+|C_j|)=O(t)$.
Lower (self-contained; round 11): let $M=\frac14\sum_jU_jU_j^{\mathsf T}$, $A_j=a_je_3$, $a_j=t\cos(3\theta_j-\frac\pi7)$,
$N_j^2=1+a_j^2+B_j^2=1+O(t^2)$. Then $M_{33}=\frac14\sum_ja_j^2/N_j^2\ge\frac{t^2}2-O(t^4)$ (as $\frac14\sum_ja_j^2=\frac{t^2}2$ exactly);
the $\Pi$–$e_3$ column is $b=\frac14\sum_ja_j(Q_j+B_jQ_j^\perp)/N_j^2=O(t^3)$, because $\sum_ja_jQ_j=0$ ($a$ is pure mode $\pm3$),
$B=O(t^2)$ and $1/N_j^2=1+O(t^2)$; and the $\Pi$-block $P_\Pi$ is $\frac12I+O(t^2)$. An eigenvalue $\lambda<\lambda_{\min}(P_\Pi)$
of $M$ satisfies $\lambda=M_{33}-b^{\mathsf T}(P_\Pi-\lambda)^{-1}b$, and $\lambda_{\min}(M)\le M_{33}<\lambda_{\min}(P_\Pi)$ for small $t$,
so $\lambda_{\min}(M)\ge M_{33}-|b|^2/(\lambda_{\min}(P_\Pi)-M_{33})=\frac{t^2}2-O(t^4)$. By (D2), $\mathrm{dist}^2\ge\lambda_{\min}(M)$, so
$\mathrm{dist}\ge\frac t{\sqrt2}(1-O(t^2))\ge\frac t2$ for small $t$. (This does not use the "Relation to A4" computation.)
3(b). EXACT computation (`fixed_base_exact.py`: EXACT (sympy, symbolic), not a certificate; command
`python3 fixed_base_exact.py`, about 2 s; every property used below is asserted in the script): the $x_k$ are
$-1-\sqrt2,\,1-\sqrt2,\,\sqrt2-1,\,1+\sqrt2$; $\det(p_1-p_0,p_2-p_0,p_3-p_0)=-2bL^2\ne0$ for $L\ne0$, so $P_L$ is a tetrahedron;
for each facet $F$ the normal $(p_j-p_i)\times(p_k-p_i)$ divided by $bL$ is a polynomial in $L$ (of degree $\le1$) with value at
$L=0$ a nonzero vector of $E^\perp=\mathrm{span}(e_2,e_3)$ (namely $(0,-2\mp\sqrt2,\mp\sqrt2)$ up to the orientation of the cross
product), so the unit normal $U_F(L)$ is real-analytic at $L=0$ and
$|U_F(L)-U_F^0|=O(L)$; the limits $U_F^0$ have directions $\pm\frac{5\pi}8,\pm\frac{7\pi}8$ in $E^\perp$, i.e. as lines
$\frac\pi8,\frac{3\pi}8,\frac{5\pi}8,\frac{7\pi}8$: a regular 4-pencil with axis $e_1$; the offsets $C_F(L)=\langle p_i,U_F(L)\rangle$ are
analytic with $C_F(0)=0$, $C_F(L)=c_F^0L+O(L^2)$ (the script checks the series), $c_F^0=\pm0.78858\ldots,\ \pm0.05604\ldots$ (exact closed forms in the script output),
so $\max_F|c_F^0|=0.78858\ldots>0$. Also $|p_k(L)|\le b(1+\sqrt2)+O(L)<1$ for $b<\sqrt2-1$ and small $L$, so $P_L\subset B^3$.
Hence $\mathrm{dist}(\mathcal H_{P_L})\le\max_F(|U_F(L)-U_F^0|+|C_F(L)|)=O(L)$ (pencil $\{U_F^0\}$, after relabelling, signs and a
rotation), and the upper bound $\rho-s\le\mathrm{dist}$ is (D1). Lower bound: for small $L$, $\mathrm{dist}\le\varepsilon_1$, so
2 (in slice coordinates) gives $\rho-s\ge c|C|_\infty$; offsets are rotation invariant and $|C|_\infty$ is invariant under
relabelling and signs, so $|C|_\infty=\max_F|C_F(L)|\ge0.78L-O(L^2)\ge0.7L$ for small $L$. So $\rho-s\ge0.7c\,L$, and
$\mathrm{dist}\ge\rho-s$ gives $\mathrm{dist}\asymp L$ too. $\square$

FLOATING POINT checks (`local_pencil.py 7`, $\rho$ by brute force; $\alpha+M$ by minimising over rotations, labellings
and signs), same vertices with $b=0.3$:
- fixed base $b=0.3$, lift $L=\epsilon$: $(\rho-s)/(\alpha+M)=0.254,0.256,0.256,0.256$ for $\epsilon=0.08,0.04,0.02,0.01$
  (**linear**; consistent with 3(b), and $M/\epsilon\approx0.79$ matches $\max|c_F^0|=0.7886$);
- needle $b=0.3\epsilon$, $L=\epsilon^2$: $(\rho-s)/(\alpha+M)^2=2.65,2.94,3.09,3.17$ (**quadratic**), while
  $(\rho-s)/(\alpha+M)\to0$.

*First-order dictionary (HEURISTIC, a first-order computation, not proved).* With axis $e_3$ and vertices
$v_F=(y_F,z_F)$, $y_F\in\Pi$: to first order $\langle y_F,Q_j\rangle+z_FA_j=C_j$ ($j\in F$), so with $\lambda^F$ the linear
dependency of the three $Q_j$ ($j\in F$), $z_F\approx\lambda^F\!\cdot C_F/\lambda^F\!\cdot A_F$. Vertices in $B^3$ force
$|\lambda^F\cdot C_F|\lesssim|\lambda^F\cdot A_F|$: **for tetrahedra the offsets are controlled by the tilts**, so
dist $\asymp|A|+|B|$, and the planes of a tetrahedron cannot be near the pencil in a pure offset or pure in-plane
direction with $|A|\ll|C|$. In point language (B2(e)): base points at scale $b$ along the axis, lifts at scale $L\ll b$, and
$w_F$-directions within $\beta$ of regular give $|A|\sim L/b$, $|C|\sim L$, $|B|\sim\beta$, hence
$\rho-s\asymp L+\beta+(L/b)^2$: linear for fixed-base clusters, quadratic for needles ($L\sim b^2$).

**Answer to "which $\Phi$" (local: for tetrahedra with $\mathrm{dist}(\mathcal H_P)\le\varepsilon_1$; globally even
$\rho\ge s$ for all tetrahedra is open, Conjecture conj:simplex).** With $\mathrm{dist}$ as defined above (on planes), the
mixed form $\rho-s\ge c(|B|+|C|+|A|^2)$ (linear in in-plane angles and offsets, quadratic in out-of-plane tilt modulo
rotations, i.e. tilting the axis; moving the axis off the centre is a mode-1 offset, which is linear and not a symmetry)
is right; locally $\Phi(t)=t^2$ is the best function of $\mathrm{dist}$ alone (sharp along needles, 3(a)), $\Phi(t)=t$ fails, and
along fixed-base clusters the rate is linear (3(b)). No zero modes. Sharp quadratic constant: $\mu_4=\cos(\pi/8)$ per unit
of $\overline{|A|^2}$.

#### (5) Equality cases with offsets

- *Locally:* by E3 the regular central pencil is a strict local minimiser of $R$ modulo rotations: within
  $\varepsilon_1$ (in $\mathrm{dist}$) there is no configuration with $R=s_K$ other than rotated, relabelled or sign-changed
  regular central pencils. The pencil itself is not a tetrahedron (its planes share the axis), so for tetrahedra this says:
  every tetrahedron $P$ with $0<\mathrm{dist}(\mathcal H_P)\le\varepsilon_1$ has $\rho(P)>s$ strictly. FLOATING POINT
  (`local_pencil.py 3`, $K=4$): along the 9 basis rays up to amplitude 1, $R-s$ stays positive except on the in-plane ray
  $B\propto(-1)^j$ at amplitude 1, where $R=s$; there the normals have directions $\frac\pi4,0,\frac{3\pi}4,\frac\pi2$,
  i.e. **the same regular pencil relabelled** (a symmetry, not a new family).
- *Globally, for arbitrary planes:* $R=s_K$ is **not** extremal: $K$ parallel equally spaced planes have $R=1/K<s_K$
  (checked directly; $\sin x>2x/\pi$). (The earlier remark that this is the equality case of Bang's bound was from memory:
  TODO verify ref; it is not needed.) Since $R$ is continuous on the connected configuration space and takes values above
  and below $s_K$, the level set $\{R=s_K\}$ contains many non-pencil configurations; the pencil is a local, not a global,
  minimiser among plane families.
- *$d=2$, $K=3$:* the equilateral family (regular directions, offsets $c(-1)^j$ in the antiperiodic mode $m=3=K$) has
  $R=\frac12+c$ for $c\le\frac14$ and $R=1-c$ for $\frac14\le c\le\frac12$ (FLOATING POINT, `local_pencil.py 5`; the slope
  $1$ at $c=0$ is $L=|c|$ from E3.1). E3 is stated for $d\ge3$; for $d=2$ the argument of E3.1 plus case (I) of the proof of
  E3.3 works unchanged (there is no $A$), so the pencil is a strict local minimiser in $d=2$ as well. The family leaves the
  pencil linearly upwards and returns to $R=\frac12$ at $c=\frac12$: the inscribed equilateral triangle. So the non-central
  equality cases of $d=2$, $n=3$ are **not** in any neighbourhood of the pencil; they lie on the level set of a different
  branch (where the active pairs change). The boundary triangles (Remark rem:boundary; this claim was not checked by the
  round-10 referee, who did not have that remark) are likewise far: concurrent at a boundary point (a translation of size
  1, mode $m=1$ of $C$) with non-regular directions.
- *Spanned tetrahedra, globally:* whether $\rho(P)=\sin(\pi/8)$ has equality cases other than the limits of
  Corollary cor:simplex is **open** (it is the equality part of Conjecture conj:simplex). Nothing is claimed about equality
  cases of [GKP, Cor 1.15].

---

## 3. (c) The unified picture

**Candidate principle (P).** *Near the optimum, coverings of $B^d$ by $K$ equal slabs whose middle hyperplanes are
(nearly) central look like regular pencils: the zone theorem is rigid.* Precisely, the zone theorem has a unique
equality case, the regular pencil ([JP], **proved**), and it is stable: qualitatively in all $d$ (A2, **proved**),
quantitatively in $d=2$ (A1, B1, **proved**), quantitatively in $d\ge3$ (Z$_q$, **conjectural**, FLOATING POINT A4; proved only locally, for $d=3$ and central planes near the pencil, for every $c<c_K$, by the Claim after E3 in Section 2.13).

Under (P) the four parts of the paper are one phenomenon:

1. **Zone theorem (2).** Lower bound $\sin(\pi/(2k))$ for $k$ central hyperplanes ([JP]); equality exactly for the
   regular pencil ([JP], **proved**, quoted in A2); near-equality forces near-pencils (A1, A2, A3: **proved**; rate in
   $d\ge3$: **proved locally** with the sharp liminf constant $\mu_K$, E3 (for $\lambda_{\min}$: every $c<c_K$, Claim after E3) — linear in in-plane changes and offsets, quadratic in
   out-of-plane tilts; non-local/$K$-uniform rate **conjectural**). Near the pencil the zone theorem *is* the
   triangle inequality for the polygon of normals (E1′).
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

## 6. Files and commands (all FLOATING POINT, except `fixed_base_exact.py`, exact)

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
- `local_pencil.py` — Section 2.13 (E1–E6). Commands: `python3 local_pencil.py 1 2` (formula check, second-order
  constants; about 85 s), `python3 local_pencil.py 3` (rays, 22 s), `python3 local_pencil.py 4 5` (window function,
  $d=2$ equilateral family; 2 s), `python3 local_pencil.py 6 7` (random ratios, tetrahedra; 18 s),
  `python3 local_pencil.py 8 > log_check8_round10.txt` (E5 bound against $\rho_S$, the max over the sphere, and
  $\Lambda-\pi$; 50 s; redone in round 10). Output: for $(K,d)=(3,3),(4,3),(5,3),(6,3),(4,4)$, 120 window configurations each
  (most near the window boundary $M+\alpha\approx\tau_K$; in-plane, tilt-only and general direction perturbations; offsets
  uniform, $\pm M$, or translation-like), **no violation**: $\min(\rho_S-s)-\text{bound}=3.8\cdot10^{-4},\ 8.4\cdot10^{-4},\
  1.4\cdot10^{-3},\ 2.6\cdot10^{-4},\ 1.0\cdot10^{-3}$; $\min(\rho_S-s)>0$ in all cases (E4); median ratio $(\rho_S-s)/\text{bound}$
  $=4.34,\ 2.76,\ 2.41,\ 2.30,\ 3.14$. $\rho_S$ is estimated from below (20000 random points on $S^{d-1}$ plus the $2K$ points
  $X_k$, refined by SLSQP with $|x|=1$, re-evaluated at the normalised point), so a pass is meaningful. Seed 12345. Exact
  determinants for E6.3(a) by sympy (one-off command recorded in the proof).
- `fixed_base_exact.py` — EXACT (sympy, symbolic), not a certificate; asserts every property used in the proof of
  E6.3(b) (round 11). Facet normals, their limits and offsets for the fixed-base clusters of
  E6.3(b), $b$ symbolic. Command: `python3 fixed_base_exact.py` (2 s; ends with "all asserts passed"). Output: $\det=-2bL^2$; limit normals at $\pm\frac{5\pi}8,\pm\frac{7\pi}8$
  in $\mathrm{span}(e_2,e_3)$ (gaps $\pi/4$: regular pencil); $\lim C_F/L=\pm0.788580507475,\ \pm0.0560426911460$ (exact closed
  forms printed).
- Python 3, numpy 2.5.3, scipy 1.18.1; no seeds other than those in the scripts.
