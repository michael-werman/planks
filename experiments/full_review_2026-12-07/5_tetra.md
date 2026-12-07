# Referee packet: 5_tetra

Paper: "Planks through points" (discrete geometry). LaTeX macros: /home/user/planks/paper1/macros.tex (read-only).
Results cited from other parts of the paper are given as statements only; take them as proved.

## Notation and definitions (from the introduction)

Choose $n$ points in the unit ball $\ball^d$. How small can the largest distance from a point of the ball to the
nearest hyperplane through $d$ of them be? This is a plank problem (a \emph{plank} is the closed region between two
parallel hyperplanes) with each plank centred on a hyperplane through $d$ of the points.

\paragraph{Notation.} We write $\ball^d$ for the closed unit ball, $\Sph^{d-1}$ for the unit sphere and $\Z_N=\Z/N\Z$;
logarithms are natural. For finite $P\subset\R^d$, $\mathcal H_P$ is the set of hyperplanes through the
\emph{independent} (affinely independent) $d$-subsets of $P$; the others are \emph{dependent}. The \emph{covering radius
in} a compact $\Omega$ of affine subspaces $H_1,\dots,H_k$ is $\max_{x\in\Omega}\min_i\dist(x,H_i)$; for $\Omega=\ball^d$ it is
their \emph{covering radius}. For $P\subset\ball^d$ let
\[
  \rho(P)=\max_{x\in\ball^d}\,\min_{H\in\mathcal H_P}\dist(x,H)
\]
with $\rho(P)=\infty$ if $\mathcal H_P$ is empty. The maximum is attained, so $\rho(P)$ is the least $t$ such that the
closed slabs of half-width $t$ around the spanned hyperplanes cover $\ball^d$. Let
$\lambda_d(n)=\inf\{\rho(P):P\subset\ball^d,\ |P|=n\}$ and $K=\binom nd$.

\paragraph{Bang's bound and pencils.} Planks covering a disc have total width at least its diameter
(Tarski~\cite{Tarski}), and planks covering a convex body at least its minimal width, the least distance between two
parallel supporting hyperplanes, $2$ for $\ball^d$ (Bang~\cite{Bang50,Bang}); see~\cite{Ball} for relative widths in
symmetric bodies, and the survey~\cite{Verreault}. So closed slabs of half-width $\eps$ around $k$ hyperplanes cover
$\ball^d$ only if $\eps\ge1/k$, with equality for parallel, equally spaced slabs. As at most $K$ hyperplanes are
spanned, $K\lambda_d(n)\ge1$ (\emph{Bang's bound}); as $K\sim n^d/d!$ for fixed $d$, we normalise by $n^d$, and
Bang's bound gives $n^d\lambda_d(n)\ge d!$.

Spanned hyperplanes are all parallel only if the points lie in a hyperplane: replacing one of $d$ independent points by
a point off their hyperplane gives a spanned hyperplane meeting theirs. A \emph{$j$-flat} is a $j$-dimensional affine
subspace. The natural alternative is a \emph{pencil}: hyperplanes through a common $(d-2)$-flat through the centre. A
pencil of $k$ hyperplanes is \emph{regular} if consecutive ones meet at angle $\pi/k$. A hyperplane, or a slab, is
\emph{central} if it, or its middle hyperplane, passes through the centre. Since $\dist(tx,H)=t\dist(x,H)$ for central
$H$, central slabs cover $\ball^d$ if and only if they cover the sphere. A \emph{zone} is the part of the sphere between
two parallel hyperplanes symmetric about the centre; a central slab of half-width $\eps$ meets the sphere in a zone of
angular width $2\arcsin\eps$. Zones covering the sphere have total width at least $\pi$: this is Fejes T\'oth's zone
conjecture~\cite{FT}, proved by Jiang and Polyanskii~\cite[Theorem~1]{JP}, which we call the \emph{zone theorem} (for
equal zones see also~\cite{OM,Zhao}). So $k$ central hyperplanes have covering radius at least
$\sin(\pi/(2k))\approx\pi/(2k)$, attained by the regular pencil: a factor $\pi/2$ worse than parallel slabs.


## Main results stated in the introduction (take as given unless proved in the part under review)

(Names: thmM = "Main Theorem", thmNC = "Barrier Theorem", thmK = "Construction Theorem".)

Our constructions put the points near a $(d-2)$-flat through the centre, so that the spanned hyperplanes nearly form a
pencil whose directions are sums of $d$ out of $n$ chosen angles; spreading them evenly is a covering problem in $\Z_N$
(Section~\ref{sec:intro-upper}). For $n>d$, let $p_d(n)$ be the largest $N$ such that some $n$-subset of $\Z_N$ has
every residue as a sum of $d$ distinct elements (a restricted additive basis of order $d$ of $\Z_N$~\cite{Bajnok}), and
let $\sigma_d=\lim_np_d(n)/n^d$, which exists and equals $\sup_{n>d}p_d(n)/n^d\le1/d!$
(Proposition~\ref{prop:B-blowup}(c)).


\begin{thmM}
Let $d\ge2$.
\begin{enumerate}[label=(\alph*)]
  \item For all $n>d$, $\binom nd\lambda_d(n)\ge1+\frac1{45}$; hence $n^d\lambda_d(n)\ge\frac{46}{45}\,d!$.
  \item $\limsup_{n\to\infty}n^d\lambda_d(n)\le\pi/(2\sigma_d)$, where $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$,
    $\pi/(2\sigma_2)\le9\pi/7$, and $\pi/(2\sigma_d)\le(\pi+o(1))\,d!\,d\log d$ as $d\to\infty$.
  \item $\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
  \item $\lambda_2(3)=\frac12$ and $\lambda_3(4)=\sin(\pi/8)$; that is, Conjecture~\ref{conj:simplex} holds for $d=2$ and
    $d=3$.
\end{enumerate}
\end{thmM}

\begin{thmNC}
Let $d\ge2$.
\begin{enumerate}[label=(\alph*)]
  \item If $n>d$ and $P_i\subset\ball^d$ are $n$-point sets whose spanned hyperplanes all pass within $\delta_i$ of the
    centre, with $\delta_i\to0$, then $\liminf_i\rho(P_i)\ge\sin(\pi/(2\binom nd))$.
  \item Let $n_i\to\infty$, $0\le\delta<1$, and let $P_i\subset\ball^d$ be $n_i$-point sets such that one of the following holds: at most
    $o(n_i^{d/2})$ of their spanned hyperplanes, or at most $o(\sqrt{n_i})$ of their points, are farther than $\delta$
    from the centre, or all their spanned hyperplanes pass within $\delta_i$ of the centre with
    $\limsup_i\delta_i\le\delta$. Then $\liminf_in_i^d\rho(P_i)\ge\frac\pi2\sqrt{1-\delta^2}\,d!$; in particular
    $\liminf_in_i^d\rho(P_i)\ge\frac\pi2\,d!$ if, for every $\delta\in(0,1)$, one of these hypotheses holds.
\end{enumerate}
\end{thmNC}

\begin{thmK}
Let $d\ge2$, $n\ge d$, and let $\theta_1,\dots,\theta_n\in(0,\pi)$ be distinct. If the sums $\sum_{k\in F}\theta_k$ over the
$d$-subsets $F$ have largest gap $G$ mod $\pi$, then $\lambda_d(n)\le\sin(G/2)$. In particular,
$\lambda_d(n)\le\sin(\pi/(2p_d(n)))$ for $n>d$.
\end{thmK}

## Statements cited from elsewhere in the paper (take as given)

[conj:simplex]
\begin{conjecture}\label{conj:simplex}
For every $d\ge2$, $\lambda_d(d+1)=\sin(\pi/(2(d+1)))$.
\end{conjecture}

[lem:caps]
\begin{lemma}[Caps]\label{lem:caps}
Let $(\iota,\zeta)$ be a labelling, and let $H_i=\{y\in\R^d:\ip y{u_i}=m_i\}$, $i=1,\dots,K$, be hyperplanes with
$|u_i|=1$ and $\max_i|m_i|\le\mu$ for an admissible $\mu$. For $k\in\Z_{2K}$ put $c_k=\zeta_ku_{\iota(k)}$ and $t_k=s+\zeta_km_{\iota(k)}$. Suppose that for
every $k\in\Z_{2K}$ and $j\in\{k+1,\dots,k+K-2\}$ there are $\gamma,\gamma'\ge0$ with
\begin{equation}\label{eq:caps-G}
  \gamma t_k+\gamma't_{k+K-1}-|c_j-\gamma c_k-\gamma'c_{k+K-1}|\ \ge\ t_j .
\end{equation}
Then some $x\in\Sph^{d-1}$ has $\dist(x,H_i)\ge s$ for $i=1,\dots,K$.
\end{lemma}

[eq:caps-G]
\begin{equation}\label{eq:caps-G}
  \gamma t_k+\gamma't_{k+K-1}-|c_j-\gamma c_k-\gamma'c_{k+K-1}|\ \ge\ t_j .
\end{equation}

[prop:window]
\begin{proposition}[Near the extremal pencil]\label{prop:window}
Let $d\ge2$, $K=d+1$ and $s=\sin(\pi/(2K))$, and let $H_k=\{y\in\R^d:\ip y{u_k}=m_k\}$, $k=0,\dots,K-1$, be hyperplanes with $|u_k|=1$ and $|m_k|\le M$. Suppose
that there are signs $\zeta_k\in\{1,-1\}$, orthonormal vectors $e_1,e_2\in\R^d$ and $\alpha\ge0$ such that, with
$q_k=\cos(k\pi/K)\,e_1+\sin(k\pi/K)\,e_2$,
\[
  |\zeta_ku_k-q_k|\le\alpha\quad(k=0,\dots,K-1)\qquad\text{and}\qquad M+\alpha\le\frac{s\cos(\pi/K)}{1+\cos(\pi/K)} .
\]
Then some $x\in\Sph^{d-1}$ has $\dist(x,H_k)\ge s$ for $k=0,\dots,K-1$. In particular, $\rho(P)\ge\sin(\pi/(2(d+1)))$
for every affinely independent $(d+1)$-point set $P\subset\ball^d$ whose facet hyperplanes, suitably numbered, satisfy
these conditions.
\end{proposition}

[lem:W]
\begin{lemma}\label{lem:W}
\begin{enumerate}[label=(\alph*)]
  \item If $\mu\ge0$ and $s+\mu\le2\sqrt K/(K+1)$, then $\mu$ is admissible.
  \item For $K=4$, $\mu=\frac35$ is admissible.
\end{enumerate}
\end{lemma}

[sec:comp] (section heading) \subsection{Computations}\label{sec:comp}

## The part under review

\subsection{The exact value for \texorpdfstring{$d=3$}{d=3}}\label{sec:tetra}

\begin{theorem}\label{thm:tetra}
Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence $\lambda_3(4)=\sin(\pi/8)$, and
Conjecture~\ref{conj:simplex} holds for $d=3$.
\end{theorem}

The proof (Appendix~\ref{app:tetra}) is computer-assisted. As $\rho(P)$ depends only on the four facet planes, each
given by a unit normal and an offset (three parameters), and rotations remove three of the twelve, a normalised
tetrahedron is a point of a box $D\subset\R^9$ (offsets and stereographic coordinates of the facet normals). We cover
$D$ by boxes, each certified in exact rational arithmetic by one of five tests: three exclude points of $D$ violating
(F), (N) or (O1)--(O3) of Appendix~\ref{app:tetra}, and two show $\rho\ge\sin(\pi/8)$, by a witness point or by
Lemma~\ref{lem:caps}. The latter makes the search finite. At the extremal pencil $\rho=\sin(\pi/8)$ exactly, so a
witness point has no margin there to absorb the variation of the planes over a box. But
Lemma~\ref{lem:caps} asks for linear inequalities between the planes, not for a point, and~\eqref{eq:caps-G} holds
there with slack $\sqrt2\sin(\pi/8)$ for
$(\gamma,\gamma')=(\sqrt2,1)$ if $j=k+1$ and $(1,\sqrt2)$ if $j=k+2$, as in the proof of Proposition~\ref{prop:window}
with $K=4$; so, by continuity, Lemma~\ref{lem:caps} applies on every
small enough box near the pencil. No region needs a separate argument.

\section{Proof of Theorem~\ref{thm:tetra}}\label{app:tetra}

Let $s=\sin(\pi/8)$. Planes are written $H=\{y:\ip yu=m\}$ with $|u|=1$, so that $\dist(x,H)=|\ip xu-m|$.

\emph{Outline.} Degenerate sets are handled directly, and a tetrahedron is normalised to a point $p$ of a box
$D\subset\R^9$ (the four offsets and stereographic coordinates of three facet normals) that satisfies conditions (F),
(N) and (O1)--(O3) below. Boxes $Q\subset D$ are certified by one of five tests: DOM, ORD and INF show that no point of
$Q$ satisfies (N), all of (O1)--(O3), or (F), respectively, and WIT (a witness point) and WIN (Lemma~\ref{lem:caps}) show
$\rho\ge s$ at every point of $Q$. The program bisects $D$ until every box is certified; floating point only proposes the
data of each test, and every test is checked in exact rational arithmetic. Why the bisection terminates is not part of
the proof (Section~\ref{sec:tetra}). The certified boxes cover $D$, which gives $\rho(P)\ge s$ for every tetrahedron.

\emph{Degenerate sets.} If $P$ is collinear, it spans no plane, so $\rho(P)=\infty$.
If $P$ is affinely dependent but not collinear, it lies in a plane $H_0=\{\ip yu=m\}$, and every affinely independent
triple of $P$ spans $H_0$; so $\rho(P)=\max_{|x|\le1}|\ip xu-m|=1+|m|>s$. Now let $P$ be a tetrahedron. Its spanned planes are its four facet
planes $H_1,\dots,H_4$; as $H_i$ contains a vertex, $|m_i|\le1$; and
\begin{itemize}
  \item[(F)] any three of the facet planes have a common point in $\ball^3$ (the vertex they share).
\end{itemize}

\emph{Normalisation.} Relabel so that $|\ip{u_1}{u_2}|\le|\ip{u_i}{u_j}|$ for all $i\ne j$ (the normal lines of $H_1$
and $H_2$ make the largest angle), $|m_1|\ge|m_2|$ and $|m_3|\ge|m_4|$. Replacing $(u_i,m_i)$ by $(-u_i,-m_i)$ does not
change $H_i$, and an orthogonal map $g$ fixes $\ball^3$ and sends $\{\ip yu=m\}$ to $\{\ip y{gu}=m\}$; neither changes
$\rho(P)$ or~(F). So we may first fix the sign of $(u_1,m_1)$ and rotate $u_1$ to $e_3$, then fix the signs of
$u_2,u_3,u_4$, then rotate about $e_3$, and finally apply $(x,y,z)\mapsto(x,-y,z)$, which fixes $e_3$, $u_2$ and the
offsets. Afterwards $m_1\ge0$, $u_1=e_3$, $u_2=(x_2,0,z_2)$ with $x_2,z_2\ge0$, $u_3$ and $u_4$ have nonnegative third
coordinate, and $u_3$ has nonnegative second coordinate. A unit vector with nonnegative third coordinate is
$\operatorname{St}(a,b)=(2a,2b,1-a^2-b^2)/(1+a^2+b^2)$ for exactly one $(a,b)$ with $a^2+b^2\le1$. So $P$ gives a point
$p=(m_1,m_2,m_3,m_4,a_2,a_3,b_3,a_4,b_4)$ of the box
\[
  D=[0,1]\times[-1,1]^3\times[0,1]\times[-1,1]\times[0,1]\times[-1,1]^2,
\]
with $u_2=\operatorname{St}(a_2,0)$, $u_3=\operatorname{St}(a_3,b_3)$, $u_4=\operatorname{St}(a_4,b_4)$, which satisfies
(F), that is, for each triple of indices the three equations $\ip x{u_l}=m_l$ have a common solution $x\in\ball^3$, and
\begin{itemize}
  \item[(N)] $a_3^2+b_3^2\le1$ and $a_4^2+b_4^2\le1$;
  \item[(O1)] $|\ip{u_i}{u_j}|\ge\ip{u_1}{u_2}=(1-a_2^2)/(1+a_2^2)$ for all $i\ne j$;
  \item[(O2)] $m_1\ge|m_2|$; \quad (O3) $|m_3|\ge|m_4|$.
\end{itemize}
Moreover $\rho(P)=\rho(p):=\max_{x\in\ball^3}\min_i|\ip x{u_i}-m_i|$. So it suffices to show $\rho(p)\ge s$ for every
$p\in D$ that satisfies (F), (N) and (O1)--(O3). Boundary cases such as $a_2=1$, $m_1=0$, equality in (O1)--(O3) and
$a^2+b^2=1$ do occur, so below these conditions are excluded only by strict inequalities.

\emph{Boxes.} Let $Q\subset D$ be a closed box with centre $p^0$ and half-widths $h$; a superscript $0$ denotes a
quantity at $p^0$, and $h_{m_i}$, $h_a$, $h_b$ the half-widths in the coordinates $m_i$, $a$, $b$. For $p\in Q$,
$|m_i-m_i^0|\le h_{m_i}$ and $|u_i-u_i^0|\le r_i$, where $r_1=0$ and, for $i=2,3,4$ with stereographic coordinates
$(a_i,b_i)$ (for $i=2$, $b_2=0$ and $h_{b_2}=0$),
\[
  r_i=\frac{2\sqrt{h_{a_i}^2+h_{b_i}^2}}{1+\min_Qa_i^2+\min_Qb_i^2}.
\]
Indeed $\operatorname{St}$ is conformal, with $|d\operatorname{St}|=2|d(a,b)|/(1+a^2+b^2)$; integrate along the segment
from $(a^0,b^0)$ to $(a,b)$, which lies in the projection of $Q$, has length at most $\sqrt{h_a^2+h_b^2}$, and on which
$a^2\ge\min_Qa^2$ and $b^2\ge\min_Qb^2$.

\emph{Tests.} A box $Q$ is \emph{certified} if one of the following holds.
\begin{itemize}
  \item[DOM:] $\min_Qa_3^2+\min_Qb_3^2>1$, or the same for $(a_4,b_4)$. Then (N) fails on $Q$.
  \item[ORD:] $|\ip{u_i^0}{u_j^0}|+r_i+r_j<(1-\bar a^2)/(1+\bar a^2)$ for some pair $\{i,j\}\ne\{1,2\}$, where
    $\bar a=\max_Qa_2$; or $\min_Q|m_2|>\max_Qm_1$; or $\max_Q|m_3|<\min_Q|m_4|$. Then (O1), (O2) or (O3) fails on
    $Q$: for unit vectors, $\bigl||\ip uv|-|\ip{u^0}{v^0}|\bigr|\le|\ip{u-u^0}v|+|\ip{u^0}{v-v^0}|\le|u-u^0|+|v-v^0|$, and
    $(1-a^2)/(1+a^2)$ decreases on $[0,1]$.
  \item[INF:] for some triple $T$ of indices and some reals $\xi_l$ ($l\in T$),
    $\sum_{l\in T}(\xi_lm_l^0-|\xi_l|h_{m_l})>|\sum_{l\in T}\xi_lu_l^0|+\sum_{l\in T}|\xi_l|r_l$. Then
    (F) fails on $Q$: a common point $y\in\ball^3$ of the three planes would give
    $\sum\xi_lm_l=\ip y{\sum\xi_lu_l}\le|\sum\xi_lu_l|$, whereas the left side is larger than the right.
    (One $\xi_l$ may vanish; then two of the planes have no common point in $\ball^3$.)
  \item[WIT:] for some $x\in\ball^3$, $|\ip x{u_i^0}-m_i^0|-h_{m_i}-|x|r_i\ge s$ for $i=1,\dots,4$. Then
    $\dist(x,H_i)\ge s$ for all $i$ at every point of $Q$, so $\rho\ge s$ on $Q$.
  \item[WIN:] $\max_Q|m_i|\le\frac35$ for all $i$, and for some labelling $(\iota,\zeta)$ as in Lemma~\ref{lem:caps}
    (with $K=4$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b)) and every $k\in\Z_8$ and $j\in\{k+1,k+2\}$ there are $\gamma,\gamma'\ge0$ with
    \[
      \gamma(t_k^0-\tilde h_k-\tilde r_k)+\gamma'(t_{k+3}^0-\tilde h_{k+3}-\tilde r_{k+3})-|c_j^0-\gamma c_k^0-\gamma'c_{k+3}^0|
      \ \ge\ t_j^0+\tilde h_j+\tilde r_j ,
    \]
    where $\tilde h_k=h_{m_{\iota(k)}}$, $\tilde r_k=r_{\iota(k)}$, and $c_k^0,t_k^0$ are $c_k,t_k$ at $p^0$. As
    $t_k\ge t_k^0-\tilde h_k$, $t_j\le t_j^0+\tilde h_j$ and
    $|c_j-\gamma c_k-\gamma'c_{k+3}|\le|c_j^0-\gamma c_k^0-\gamma'c_{k+3}^0|+\tilde r_j+\gamma\tilde r_k+\gamma'\tilde r_{k+3}$,
    condition~\eqref{eq:caps-G} of Lemma~\ref{lem:caps} then holds at every point of $Q$ (with the same $\gamma,\gamma'$),
    so $\rho\ge s$ on $Q$.
\end{itemize}

\emph{The computation.} The program bisects $D$ at exact dyadic midpoints (coordinates in $2^{-50}\Z$) until every box
is certified (why this terminates is explained in Section~\ref{sec:tetra}, and is not used in the proof). Floating-point
arithmetic only proposes which test to try and its data ($x$, $\xi$, the labelling and $\gamma,\gamma'$); every test is
then checked in exact rational arithmetic (Python integers and fractions), with square roots and $s$ replaced by
rational bounds ($10^{-30}$ apart for $s$), each taken in the safe direction for the sign of its net coefficient. A
proposal that fails the exact check leads to a further bisection. The certified boxes are the leaves of the bisection
tree of $D$, so they cover $D$, with disjoint interiors.

\emph{The run} (not needed to follow the proof). It processed $27\,066\,615$ boxes, of which $13\,533\,308$ were certified (DOM $137\,686$, ORD $2\,272\,016$, INF
$2\,923\,504$, WIN $68\,782$, WIT $8\,131\,320$). As consistency checks, there is one more leaf than splits, and the exact leaf
volumes add up to the volume of $D$. It takes about 40 minutes on four cores. An independent implementation of the exact
tests (with a sharper radius bound for $\operatorname{St}$, and the same floating-point proposals), with a different
bisection, also certifies all of $D$ ($13\,372\,144$ boxes). Programs and logs are in
\href{https://github.com/michael-werman/planks/tree/main/certificates/lambda3_four}{\nolinkurl{certificates/lambda3_four/}}
(Section~\ref{sec:comp}).

\emph{Conclusion.} Every $p\in D$ satisfying (F), (N) and (O1)--(O3) lies in a certified box. DOM, ORD and INF boxes
contain no point satisfying all these conditions (each test excludes the whole closed box), so $p$ lies in a WIT or WIN box, and $\rho(p)\ge s$. With
the Main Theorem~(c), $\lambda_3(4)=\sin(\pi/8)$.\qed
% Source: certificates/lambda3_four/NOTES.md (proof refereed in four parts 2026-12-05/06, fixes applied).