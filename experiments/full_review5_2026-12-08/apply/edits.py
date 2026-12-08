# Fifth review: scripted replacements; each source text must occur exactly once.
import sys
p = '/home/user/planks/paper1/main_short.tex'
s = open(p).read()
R = []
def r(a, b, tag): R.append((a, b, tag))
# ---------- A ----------
r(r"""$m\ge3$, which have no additive structure like that of angles mod $\pi$, so we use grids of directions instead of""",
  r"""$m\ge3$, for which we know no analogue of the additive structure of angles mod $\pi$, so we use grids of directions instead of""", 'A1 R6.1')
r(r"""case of $\lambda_2(3)=\frac12$, the cluster value $\sin(\pi/12)$ for $n=4$ and the planar bound
$\lambda_2(n)\le\sin(\pi/(2p_2(n)))$, which appear to be in it.""",
  r"""case of $\lambda_2(3)=\frac12$ and the cluster value $\sin(\pi/12)$ for $n=4$, which appear to be in it, and possibly
the planar bound $\lambda_2(n)\le\sin(\pi/(2p_2(n)))$.""", 'A2 R7.1')
r(r"""through the points and are nearly orthogonal to $v$, the heights $t_p=\ip pv$ of the points and the levels of the
hyperplanes stay close to the mean height (Lemma~\ref{lem:incidences}).""",
  r"""through the points and are nearly orthogonal to $v$, the levels of the hyperplanes stay close, in mean square, to the
mean height of the points (heights $t_p=\ip pv$; Lemma~\ref{lem:incidences}).""", 'A3 R3.6')
r(r"""points may merge in the limit, so $\lambda_d(n)$ need not be attained.""",
  r"""points may merge in the limit, so it is not clear that $\lambda_d(n)$ is attained.""", 'A4 R7.4')
r(r"""with $K=4$; so, by continuity, Lemma~\ref{lem:caps} applies on every
small enough box near the pencil.""",
  r"""with $K=4$; so, by continuity, the test WIN of Appendix~\ref{app:tetra}, which applies Lemma~\ref{lem:caps}, succeeds on every
small enough box near the pencil.""", 'A5 R5.4')
r(r"""three exclude points of $D$ violating
(F), (N) or (O1)--(O3) of Appendix~\ref{app:tetra},""",
  r"""three (DOM, ORD, INF) show that every point of the box violates
(N), one of (O1)--(O3), or (F) of Appendix~\ref{app:tetra}, respectively,""", 'A6 R5.1')
r(r"""\emph{The run} (not needed to follow the proof).""",
  r"""\emph{The run} (these statistics are not needed for the proof).""", 'A7 R5.6')
r(r"""the logs record the SHA-256 of the scripts they ran (Section~\ref{sec:comp}).""",
  r"""the logs record the SHA-256 of the scripts they ran (the independent log, of its own script only; Section~\ref{sec:comp}).""", 'A8 R5.7')
r(r"""cut the circle. Hence $\rho(P)\ge\frac12$ for every set""",
  r"""cut the circle. Moreover, $\rho(P)\ge\frac12$ for every set""", 'A9 R4.1')
r(r"""holds not only for hyperplanes tending to the centre (the Barrier Theorem~(a)) but in
an explicit neighbourhood""",
  r"""holds not only in the limit for hyperplanes tending to the centre (the Barrier Theorem~(a)) but exactly in
an explicit neighbourhood""", 'A10 R4.2')
r(r"""That is, the normals are within $\alpha$ of those""", r"""That is, the normals are, up to sign, within $\alpha$ of those""", 'A11 R4.3')
# ---------- B ----------
r(r"""\href{https://github.com/michael-werman/planks/tree/main/certificates}""",
  r"""\href{https://github.com/michael-werman/planks/tree/25182226890ddd64eb45a8ee069fd6291a95b0c2/certificates}""", 'B1 R7.9/R8.3')
r(r"""\href{https://github.com/michael-werman/planks/blob/main/paper1/COMPUTATIONS.md}""",
  r"""\href{https://github.com/michael-werman/planks/blob/25182226890ddd64eb45a8ee069fd6291a95b0c2/paper1/COMPUTATIONS.md}""", 'B1 R7.9/R8.3')
# ---------- C ----------
r(r"""of the centre and satisfy $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence""",
  r"""of the centre, and with $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence""", 'C1 R1.1')
r(r"""so the $d+1$ sums are spaced $\pi/(d+1)$ apart modulo $\pi$, and
$G=\pi/(d+1)$.""",
  r"""so the $d+1$ sums are consecutive at spacing $\pi/(d+1)$ and span an arc of length $d\pi/(d+1)$; mod $\pi$ all $d+1$
gaps are $\pi/(d+1)$, and $G=\pi/(d+1)$.""", 'C1 R1.2')
r(r"""passes within a distance $\delta(s)\to0$ of the centre,
as""",
  r"""passes within a distance $\delta(s)=\max_F\dist(0,\mathcal M^F_s)\to0$ of the centre,
as""", 'C1 R1.3')
r(r"""and the $sa_i\in\R^2$, with lifts $a_i$, their components in $E_0^\perp$.""",
  r"""and the $sa_i\in\R^2$ are their components in $E_0^\perp$; we call the $a_i$ the lifts.""", 'C1 R1.4')
r(r"""For a $d$-set $F$ of indices their affine dependencies are spanned by""",
  r"""For a $d$-subset $F$ of indices, the affine dependencies of the base points $\eta(x_k,\dots,x_k^{d-2})$, $k\in F$, are spanned by""", 'C1 R1.5')
r(r"""$\norm{I-\Pi_0}\le1$ and""", r"""$\norm{I-\Pi_0}\le1$ (operator norm) and""", 'C1 R1.6')
r(r"""$F$, with base points $\eta(x_k,\dots,x_k^{d-2})$ and lifts""",
  r"""$F$, with weights $c^F_k$, base points $\eta(x_k,\dots,x_k^{d-2})$ and lifts""", 'C1 R1.7')
r(r"""\emph{Idea of the proof.} Each seed element $l_j$ is replaced by an arithmetic progression of length about $\nu$ in $\Z_M$, where""",
  r"""\emph{Idea of the proof.} Each seed element $l_j$ is replaced by $\{l_j\}\times X_j\subset\Z_{N_0}\times\Z_M$, where $X_j$ is an arithmetic progression of length about $\nu$, where""", 'C2 R2.3')
r(r"""so a box of side about $\nu$ maps onto $\Z_M$. The last step is the following lemma.""",
  r"""so a box of side about $\nu$ maps onto $\Z_M$. The key step is the following lemma.""", 'C2 R2.3')
r(r"""For $P$ and $\eps$ as above, $\eps>0$, and there is""", r"""For $P$ and $\eps$ as above, $\eps>0$ and there is""", 'C3 R3.3')
r(r"""Comparing the two (Lemma~\ref{lem:second-moment}) gives $\frac1{45}$ for all $d$ and $n$""",
  r"""Comparing the two (Lemma~\ref{lem:second-moment}) gives $K\lambda_d(n)\ge1+\frac1{45}$ for all $d$ and $n$""", 'C3 R3.5')
r(r"""Let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then $\sum_F\delta_F^2\le""",
  r"""With $P$, $\eps$ and $v$ as above, let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then $\sum_F\delta_F^2\le""", 'C3 R3.7')
r(r"""With $P$ and $\eps$ as above, let $n>d$ and""", r"""With $P$, $\eps$ and $v$ as above, let $n>d$ and""", 'C3 R3.7')
r(r"""around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ with $k\ge1$ (not necessarily distinct), with $|u_i|=1$, cover""",
  r"""around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$ with $|u_i|=1$ ($i=1,\dots,k$, $k\ge1$; not necessarily distinct) cover""", 'C3 R3.8')
r(r"""an inequality for products of two sines, on a hexagon in the plane of
(smaller argument, sum of the arguments), reduces""",
  r"""an inequality for a product of two sines, valid on a hexagon in the plane with coordinates the smaller argument and
the sum of the two arguments, reduces""", 'C4 R4.4')
r(r"""Three points of $\mathcal T$ correspond to extremal configurations:""",
  r"""Three points of $\mathcal T$ (up to shifting and reversing the indices) correspond to extremal configurations:""", 'C4 R4.5')
r(r"""  \item For $K=4$, $\mu=\frac35$ is admissible.""",
  r"""  \item For $K=4$, $\mu=\frac35$ is admissible (used in Appendix~\ref{app:tetra}).""", 'C4 R4.7')
r(r"""a normalised
tetrahedron is a point of a box""", r"""a normalised
tetrahedron corresponds to a point of a box""", 'C5 R5.2')
r(r"""for the labelling with $c_k=q_k$ and $t_k=s$,""",
  r"""for the labelling with $c_k=q_k:=\cos(k\pi/4)\,e_1+\sin(k\pi/4)\,e_2$ ($k\in\Z_8$, as in Proposition~\ref{prop:window}) and $t_k=s$,""", 'C5 R5.3')
r(r"""for some triple $T$ of indices and some reals $\xi_l$""", r"""for some triple $T$ of indices and some rationals $\xi_l$""", 'C5 R5.5')
r(r"""$n^{(j+1)/(d-j)}\vartheta_M\to\sqrt{d-j}\,(m(j+1))^{(j+1)/(d-j)}=U_{d,j}$.
With (a)""",
  r"""$n^{(j+1)/(d-j)}\vartheta_M\to\sqrt{d-j}\,(m(j+1))^{(j+1)/(d-j)}=U_{d,j}$. Hence
$\limsup_nn^{(j+1)/(d-j)}\lambda^{(j)}_\Omega(n)\le U_{d,j}R_j(\Omega)$. With (a)""", 'C6 R6.2')
r(r"""In $\R^m=\R^{m-1}\times\R$ let $\mathcal B_0=\{(g-\nu\mathbf 1,\nu):g\in\mathcal G\}$""",
  r"""In $\R^m=\R^{m-1}\times\R$, with $\mathbf 1=(1,\dots,1)\in\R^{m-1}$, let $\mathcal B_0=\{(g-\nu\mathbf 1,\nu):g\in\mathcal G\}$""", 'C6 R6.3')
r(r"""For $j=1$ the Gamma expression exceeds $1$, which one line through the centre rules out;""",
  r"""For $j=1$ the Gamma expression exceeds $1$, so it cannot be a lower bound: one line through the centre, with $\rho=1$, covers $\ball^d$;""", 'C6 R6.4')
r(r"""and use $\sin x\le x$ and $p_d(n)/n^d\to\sigma_d>0$ (proof of the Main Theorem~(b)).""",
  r"""and use $\sin x\le x$ and $p_d(n)/n^d\to\sigma_d>0$ (Proposition~\ref{prop:B-blowup}(c)).""", 'C6 R6.5 (citation part)')
r(r"""\emph{Transversals.} One point from each group of block $i$, with $b_l\in\mathcal B_l$, gives a transversal $T$, which
plays the role of $F$""",
  r"""\emph{Transversals.} One point from each group of block $i$, with $b_l\in\mathcal B_l$, gives a transversal $T$. Let
$\mathcal I$ be the set of all transversals of all blocks; each $T\in\mathcal I$ plays the role of $F$""", 'C6 R6.6')
r(r"""For spanned $j$-flats in a compact set $\Omega$ with nonempty interior, the least covering radius over $n$-point sets has""",
  r"""For $n$ points in a compact set $\Omega$ with nonempty interior and the $j$-flats they span, the least covering radius has""", 'C6 R6.7')
r(r"""So $n$ points give angles of order
$n^{-(j+1)/(m-1)}$,""",
  r"""So with $n$ points every line of $\R^m$ is within angle of order
$n^{-(j+1)/(m-1)}$ of some $\R w_T$,""", 'C6 R6.8')
r(r"""where $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$,
    $\pi/(2\sigma_2)""", r"""where $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$ (as $p_d(d+1)=d+1$),
    $\pi/(2\sigma_2)""", 'C7 R7.3')
r(r"""By contraposition, for $\eps_0>0$, every configuration with""",
  r"""By contraposition, for every $\eps_0>0$ there is $\eta_0=\eta_0(d,\eps_0)>0$ such that every configuration with""", 'C7 R7.5')
r(r"""has a spanned hyperplane
at distance at least some $\eta_0=\eta_0(d,\eps_0)>0$ from the centre.""",
  r"""has a spanned hyperplane
at distance at least $\eta_0$ from the centre.""", 'C7 R7.5')
r(r"""$d=4$ the $14$-dimensional space of five facet hyperplanes is""", r"""$d=4$ the $14$-dimensional space of five facet hyperplanes up to rotation is""", 'C7 R7.6')
r(r"""The bounds of~\eqref{eq:flats-bounds} are far apart, and the grid construction uses""",
  r"""The bounds of~\eqref{eq:flats-bounds} are far apart, and the grid construction (Appendix~\ref{app:flats}) uses""", 'C7 R7.7')
r(r"""By averaging over $v$, applied to $k$ lines that lemma never gives more than $\rho(P)\ge\pi/(2k)$;""",
  r"""Averaging over $v$ shows that, applied to $k$ lines, that lemma never gives more than $\rho(P)\ge\pi/(2k)$;""", 'C7 R7.8')
r(r"""(taken without the condition $t_i<\frac13$)""", r"""(taken without the condition $t_i<\frac13$ of that proof)""", 'C7 R7.9')
r(r"""Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with the Main Theorem~(c),""",
  r"""Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with Corollary~\ref{cor:simplex},""", 'C8 R8.7')
r(r"""and $\rho(p)\ge s$. With
the Main Theorem~(c), $\lambda_3(4)=\sin(\pi/8)$.\qed""",
  r"""and $\rho(p)\ge s$. With
Corollary~\ref{cor:simplex}, $\lambda_3(4)=\sin(\pi/8)$.\qed""", 'C8 R8.7')
r(r"""$\sin\frac\pi8$ if $d=3$\\""", r"""$\sin\frac\pi8$ if $d=3$ (computer-assisted)\\""", 'C8 R8.8')
r(r"""has order $n^{-(j+1)/(d-j)}$; for $j=d-1$ the bound $\sin(\pi/(2p_d(n)))$ of the
Construction Theorem (Section~\ref{sec:intro-upper}) transfers to $\Omega$, with a factor $R_{d-1}(\Omega)$ defined in Section~\ref{sec:flats}, and Bang's
bound to convex $\Omega$ (Theorem~\ref{thm:flats};
explicit constants for the ball in~\eqref{eq:flats-bounds}, Section~\ref{sec:flats}; ellipsoids in
Remark~\ref{rem:ellipsoid}).""",
  r"""has order $n^{-(j+1)/(d-j)}$ (Theorem~\ref{thm:flats}). For $j=d-1$ the bound $\sin(\pi/(2p_d(n)))$ of the
Construction Theorem (Section~\ref{sec:intro-upper}) transfers to $\Omega$, with a factor $R_{d-1}(\Omega)$ defined in Section~\ref{sec:flats}, and Bang's
bound to convex $\Omega$. Explicit constants for the ball are in~\eqref{eq:flats-bounds}, Section~\ref{sec:flats}, and for ellipsoids in
Remark~\ref{rem:ellipsoid}.""", 'C8 R8.10 (flats sentence)')
bad = [t for a, b, t in R if s.count(a) != 1]
if bad: sys.exit('anchor count != 1: ' + ', '.join(bad))
for a, b, t in R: s = s.replace(a, b)
open(p, 'w').write(s); print(len(R), 'replacements applied')
# Hand edits after this script ran:
# - The pinned commit in B1 was first mistyped and then corrected to 25182226890ddd64eb45a8ee069fd6291a95b0c2
#   (this file now carries the corrected hash).
# - C2 (R2.3): the double "where" was removed. The sentence now reads "replaced by
#   $\{l_j\}\times X_j\subset\Z_{N_0}\times\Z_M$, with $M=a_1\cdots a_d\approx\nu^d$ and $X_j$ an arithmetic
#   progression of length about $\nu$ whose generator is ...".
# - After the referee check of the changed claims (apply/ref/P1_report.md), C3 (R3.5) now reads
#   "gives $K\lambda_d(n)\ge1+\frac1{45}$ for all $d\ge2$ and $n>d$".
