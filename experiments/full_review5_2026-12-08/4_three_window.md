# Referee packet: 4_three_window

Paper: "Planks through points" (discrete geometry). LaTeX macros: /home/user/planks/paper1/macros.tex (read-only).
Results cited from other parts of the paper are given as statements only; take them as proved.

## Notation and definitions (from the introduction)

Choose $n$ points in the unit ball $\ball^d$. How small can the largest distance from a point of the ball to the
nearest hyperplane through $d$ of them be? This is a plank problem (a \emph{plank}, or \emph{slab}, is the closed region between two
parallel hyperplanes; its \emph{half-width} is half their distance) with each plank centred on a hyperplane through $d$ of the points.

\paragraph{Notation.} We write $\ball^d$ for the closed unit ball, $\Sph^{d-1}$ for the unit sphere and $\Z_N=\Z/N\Z$;
logarithms are natural. A \emph{$j$-flat} is a $j$-dimensional affine subspace. For finite $P\subset\R^d$, $\mathcal H_P$ is the set of hyperplanes through the
\emph{independent} (affinely independent) $d$-subsets of $P$; the other $d$-subsets are \emph{dependent}. The \emph{covering radius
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
a point off their hyperplane gives a spanned hyperplane meeting theirs. So spanned hyperplanes cannot imitate the
parallel slabs that attain Bang's bound. The natural alternative is a \emph{pencil}: hyperplanes through a common $(d-2)$-flat through the centre. A
pencil of $k$ hyperplanes is \emph{regular} if consecutive ones meet at angle $\pi/k$. A hyperplane, or a slab, is
\emph{central} if it, or its middle hyperplane, passes through the centre. Since $\dist(tx,H)=t\dist(x,H)$ for $t\ge0$ and central
$H$, central slabs cover $\ball^d$ if and only if they cover the sphere. A \emph{zone} is the part of the sphere between
two parallel hyperplanes symmetric about the centre; a central slab of half-width $\eps$ meets the sphere in a zone of
angular width $2\arcsin\eps$. Zones covering the sphere have total width at least $\pi$: this is Fejes T\'oth's zone
conjecture~\cite{FT}, proved by Jiang and Polyanskii~\cite[Theorem~1]{JP}, which we call the \emph{zone theorem} (for
equal zones see also~\cite{OM,Zhao}). So $k$ central hyperplanes have covering radius at least
$\sin(\pi/(2k))\approx\pi/(2k)$, attained by the regular pencil: asymptotically a factor $\pi/2$ worse than parallel slabs.


## Conjectures, named theorems and definitions from the introduction (take as given)

\subsection{Pencils, two conjectures, and results}\label{sec:intro-results}

Can spanned hyperplanes, by moving away from the centre, beat the regular pencil of $K$ hyperplanes, and how close to
Bang's bound $\frac1K$ can they come? We conjecture that, asymptotically and for simplices, they do not beat it. As
$n^d\sin(\pi/(2\binom nd))\to\frac\pi2\,d!$, and $K=d+1$ for simplices, this reads as follows; Bang's bound gives only $d!$ and $1/(d+1)$.

\begin{conjecture}\label{conj:asymp}
For every $d\ge2$, $\liminf_{n\to\infty}n^d\lambda_d(n)\ge\frac\pi2\,d!$.
\end{conjecture}

\begin{conjecture}\label{conj:simplex}
For every $d\ge2$, $\lambda_d(d+1)=\sin(\pi/(2(d+1)))$.
\end{conjecture}

We call the regular pencil of $d+1$ hyperplanes the \emph{extremal pencil} (extremal, as a limit of simplices, for $d=2,3$, and
conjecturally for all $d$). Why only $n\to\infty$ and $n=d+1$? For fixed
$n>d+1$, $\sin(\pi/(2\binom nd))$ is not in general a lower bound: for $d=2$ and $n=4$, a centred square has
$\rho<\sin(\pi/12)$ (Remark~\ref{rem:square}). For $d\ge3$ the inscribed regular simplex, extremal for $d=2$, is not
extremal: the antipode of a vertex is at distance $1-1/d\ge2/d$ from the opposite facet hyperplane and $2/d$ from the
others, so $\rho\ge2/d>\pi/(2(d+1))>\sin(\pi/(2(d+1)))\ge\lambda_d(d+1)$ (Corollary~\ref{cor:simplex}).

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

Part~(a) is Proposition~\ref{prop:alld} in Section~\ref{sec:lower}; its factor $1+\frac1{45}$ is independent of $d$ and
$n$, though far from $\frac\pi2$; for large $n$, Corollary~\ref{cor:bang-large-n} improves it. Part~(b) is proved at the end of Section~\ref{sec:pd}; (c) is Corollary~\ref{cor:simplex};
and (d) is Proposition~\ref{prop:three} and Theorem~\ref{thm:tetra} (computer-assisted), in Section~\ref{sec:simplices} (proof in Appendix~\ref{app:tetra}).
Table~\ref{tab:bounds} summarises the bounds for hyperplanes.

Even $K\lambda_d(n)>1$ is not automatic: points may merge in the limit, so $\lambda_d(n)$ need not be attained. For
$n>d$, the only case in which we know that $\lambda_d(n)$ is attained is $(d,n)=(2,3)$ (Proposition~\ref{prop:three}); for $(2,4)$ we do not even know
$\lambda_2(4)$ (Remark~\ref{rem:square}).

\paragraph{The near-central barrier.} The conjectured bounds hold for \emph{near-central} sequences of point sets,
whose spanned hyperplanes all tend to the centre.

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

Part~(a) follows from the zone theorem by compactness; we derive both parts from a covering theorem of Glazyrin,
Karasev and Polyanskii~\cite[Corollary~1.15]{GKP} via Proposition~\ref{prop:nearcentral} (Section~\ref{sec:barrier}). So
near-central configurations cannot beat either conjectured bound in the limit (for $(d+1)$-point configurations, and
as $n\to\infty$, respectively). By contraposition, for $\eps_0>0$, every configuration with
$\rho(P)\le\sin(\pi/(2(d+1)))-\eps_0$ and $n=d+1$, or with $n>d$ and $n^d\rho(P)\le\frac\pi2\,d!-\eps_0$, has a spanned hyperplane
at distance at least some $\eta_0=\eta_0(d,\eps_0)>0$ from the centre. In the second case this uses~(a) for bounded $n$, as
$n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ for $n>d$ (by $\sin x\ge x-x^3/6$, $\binom nd\ge n$ and
$n^d\ge\frac n{n-1}\,d!\binom nd$, with $n\pi^2\le24n^2\le24\binom nd^2$), and~(b) for $n\ge n_0(d,\eps_0)$, where (after decreasing $\eta_0$ if necessary) there are even at least $cn^{d/2}$ such hyperplanes,
with $c=c(d,\eps_0)>0$.


\subsection{Upper bounds: clusters and additive bases}\label{sec:intro-upper}

Suppose the points lie close to a $(d-2)$-flat $E$ through the centre, at a distance small compared with the spacing of
their orthogonal projections onto $E$ (which are in general position in $E$), or, for $d=2$, simply near the centre. We
call such point sets \emph{clusters} near $E$ (Figure~\ref{fig:d3}). Each spanned hyperplane is then close to one
containing $E$, determined by its normal direction in the plane $E^\perp$, an angle mod $\pi$. The \emph{largest gap}
$G$ of these $\binom nd$ angles is the length of the longest arc into which the distinct angles cut the circle
$\R/\pi\Z$ ($G=\pi$ if all agree). These hyperplanes then have covering radius close to $\sin(G/2)$
(Lemma~\ref{lem:B-lemma2-flats}). Our construction makes the hyperplane through a $d$-subset $F$ tend to the one
containing $E$ with normal direction $\frac\pi2-\sum_{k\in F}\theta_k$ in $E^\perp$, for any prescribed distinct
$\theta_1,\dots,\theta_n\in(0,\pi)$; a common shift or a change of sign leaves the gaps unchanged. For $d=2$ this is
the \emph{chord rule}: on any circle, the chord between the points at angles $\alpha$ and $\beta$, measured about the
circle's own centre, has direction $\frac{\alpha+\beta}2+\frac\pi2$ mod $\pi$ (Figure~\ref{fig:sums}). For $d=2$ the
points of Lemma~\ref{lem:B-moment} lie on a circle through the centre of the ball, and the chord rule gives these
directions directly. For parallel chords and equal sums
of angles on conics, see~\cite[Proposition~2.2]{Pilatte}.

By Proposition~\ref{prop:B-blowup}(a), $n\le p_d(n)\le\binom nd$. An $n_0$-subset of $\Z_{N_0}$ whose sums of $d$
distinct elements cover $\Z_{N_0}$ is a \emph{seed} $(n_0,N_0)$; if $n_0>d$, then $p_d(n_0)\ge N_0$, so
$\sigma_d\ge N_0/n_0^d$. Haanp\"a\"a's seed $(12,56)$~\cite{Haanpaa} gives $\sigma_2\ge7/18$ (Lemma~\ref{lem:B-seed}),
hence the $9\pi/7$ of the Main Theorem~(b). As $\sigma_d\le1/d!$, the bound in (b) is the conjectured constant
$\frac\pi2\,d!$ times $1/(\sigma_d\,d!)\ge1$; if $\sigma_d=1/d!$ and Conjecture~\ref{conj:asymp} holds, then
$\lim_nn^d\lambda_d(n)=\frac\pi2\,d!$. We do not know whether other angles, with $d$-sums not
equally spaced, can give a largest gap below $\pi/p_d(n)$.

\begin{thmK}
Let $d\ge2$, $n\ge d$, and let $\theta_1,\dots,\theta_n\in(0,\pi)$ be distinct. If the sums $\sum_{k\in F}\theta_k$ over the
$d$-subsets $F$ have largest gap $G$ mod $\pi$, then $\lambda_d(n)\le\sin(G/2)$. In particular,
$\lambda_d(n)\le\sin(\pi/(2p_d(n)))$ for $n>d$.
\end{thmK}
It is proved in Section~\ref{sec:hyperplanes}.

Clusters on a circle built from additive bases are not always best. For $n=5$ the Construction Theorem gives
$\lambda_2(5)\le\sin(\pi/18)\approx0.1736$, as $p_2(5)=9$ (the sums of two distinct elements of $\{0,1,2,4,7\}$ cover
$\Z_9$, and $p_2(5)\le9$ by~\cite[Theorem~5]{GS}). A tiny cluster of five points not on a circle does better: the set
$10^{-12}\{(0,0),(10^6,0),(686808,111689),(134167,-477248),(619207,-873598)\}$ has covering radius at most $0.1705$,
checked in exact rational arithmetic
(\href{https://github.com/michael-werman/planks/blob/0fd60f34f2fa2299e2309327d2f7a46b480820a4/certificates/lambda2_five/cert_lambda2_five.py}{\nolinkurl{certificates/lambda2_five/cert_lambda2_five.py}}),
so $\lambda_2(5)\le0.1705$. (As these points are not on a circle, this does not answer the question above.)

\begin{figure}[t]
\centering
\includegraphics[width=0.78\textwidth]{figures/fig5_d3_pencil.pdf}
\caption{Corollary~\ref{cor:simplex} for $d=3$: Lemma~\ref{lem:B-moment} with $\theta_k=(k-\frac12)\pi/4$ and
$\eta=\frac14$. Left: the four points for $s=0.3$, near the line $E$ through the centre, and their facet planes.
Right: the limits as $s\to0$, four planes through $E$ with gaps $\pi/4$, drawn as traces in $E^\perp$ (same colours
and line styles); the marked point of the sphere is at distance $\sin(\pi/8)=\lim_{s\to0}\rho(P_s)$ from the two
nearest. (At $s=0.3$ the points are not yet close to the limit: $\rho(P_{0.3})\approx0.49$, in floating
point.)}\label{fig:d3}
\end{figure}

\begin{figure}[t]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig3_sums.pdf}
\caption{Left: points at angles $2\pi b_k/6$, $(b_1,\dots,b_4)=(0,1,2,4)$, on a circle about the centre; the chord
through $b$ and $b'$ has direction $\pi(b+b')/6+\pi/2$ mod $\pi$ and label $b+b'$ mod $6$, and the six pair sums are all
the residues mod $6$. Right: as the points shrink to the centre, the six lines tend to the regular pencil, with all gaps
$\pi/6$ (each labelled at both ends by its residue, in its chord's colour); the marked point is at distance
$\sin(\pi/12)$ from the two nearest lines, so $\rho\to\sin(\pi/12)$. In the notation of Section~\ref{sec:intro-upper},
$N=6$ and $\theta_k=\pi b_k/6$, up to a common shift and a sign.}%
\label{fig:sums}
\end{figure}

% TODO (author): Theorem A of the long version (test measures; 1 + c_d with c_2 > 0.0535, c_d ~ 1/(2 sqrt(2 pi d)),
% liminf n^d lambda_d(n) >= d!(1 + q_d)) and the results on small n > 6 and points anywhere are not in this version
% (other bodies are: thm:flats); decide where they go, and whether to tell the editor.


## Statements cited from elsewhere in the paper (take as given)

[cor:simplex]
\begin{corollary}[Simplices]\label{cor:simplex}
For every $d\ge2$ there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre and satisfy $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence
$\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
\end{corollary}

[thm:tetra]
\begin{theorem}\label{thm:tetra}
Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with the Main Theorem~(c),
$\lambda_3(4)=\sin(\pi/8)$, and
Conjecture~\ref{conj:simplex} holds for $d=3$.
\end{theorem}

[sec:intro] (section heading) \section{Introduction and results}\label{sec:intro}

## The part under review

\section{Simplices}\label{sec:simplices}

This section proves lower bounds for simplices, $n=d+1$; the matching upper bound is Corollary~\ref{cor:simplex}.

\subsection{Three points in the plane}\label{sec:three}

The side lines cut the unit circle into at most six arcs, and we show that the midpoint of one of them is far from
all three lines. The distances are products of sines, and an inequality for products of two sines, on a hexagon in the plane of
(smaller argument, sum of the arguments), reduces the claim to linear inequalities between the arc lengths.

\begin{proposition}[Three points]\label{prop:three}
Every triangle with vertices in $\ball^2$ has a point of the unit circle at distance at least $\frac12$ from all three
of its side lines; one such point is the midpoint of one of the arcs into which the endpoints of the chords
$L\cap\ball^2$, $L$ a side line, cut the circle. Hence $\rho(P)\ge\frac12$ for every set $P$ of three points of
$\ball^2$, and $\lambda_2(3)=\frac12$, attained by the inscribed equilateral triangle.
\end{proposition}

\begin{proof}
First let the vertices be non-collinear. Write $\varsigma(u)=\sin(\pi u)$. We use two facts about points $X,Y,Z$ of the
unit circle with $Y\ne Z$. If either arc from $X$ to $Y$ has angle $2\pi u$, then $|XY|=2\varsigma(u)$. And
$\dist(X,YZ)=\frac12|XY|\,|XZ|$ (the \emph{chord identity}): if $X\notin\{Y,Z\}$, the triangle $XYZ$ has circumradius $1$, so $|XY|=2\sin\angle
XZY$ by the law of sines, and $\dist(X,YZ)=|XZ|\sin\angle XZY$; if $X\in\{Y,Z\}$, both sides are $0$.

\emph{Six arcs.} Each side line contains two vertices, so it meets $\ball^2$ in a chord with two distinct endpoints on the circle, and any two of
the three chords meet, at a common vertex. If chords $[A,A']$ and $[C,C']$ meet, then $C$ and $C'$ do not both lie in
one open arc of the circle minus $\{A,A'\}$, as the two open arcs lie on opposite sides of the line $AA'$. So, for one
chord $[A,A']$, each other chord has an endpoint on each of the closed counter-clockwise arcs from $A$ to $A'$ and from
$A'$ to $A$; call them $D,D'$ and $E,E'$ (they may equal $A$ or $A'$, which lie on both closed arcs; such an endpoint is taken on
the arc that does not contain the other endpoint of its chord, which is not $A$ or $A'$, as distinct side lines share at most one point), where $D$ does not come after $E$ on the first arc, and, if $D=E$, $D'$ does not
come after $E'$ on the second. If $D\ne E$, then $D'$ does not come after $E'$ either, as otherwise $E$ and $E'$ both
lie in the open counter-clockwise arc from $D$ to $D'$ and the two chords would not meet. So $(P_0,\dots,P_5)=(A,D,E,A',D',E')$, indices mod~$6$, lie
on the circle in weak counter-clockwise order (positions never decrease along the loop from $A$ through the first arc to $A'$ and through the second back to $A$), and the chords are $[P_k,P_{k+3}]$ (Figure~\ref{fig:sixarc}). Let
$2\pi t_k\ge0$ be the angle of the arc from $P_k$ to $P_{k+1}$ in this order ($0$ if $P_k=P_{k+1}$). Then $t=(t_0,\dots,t_5)$ lies in the
simplex $\mathcal T=\{t\in\R^6:t\ge0,\ t_0+\dots+t_5=1\}$.

\begin{figure}[t]
\centering
\includegraphics[width=0.5\textwidth]{figures/fig8_sixarc.pdf}
\caption{The six arcs in the proof of Proposition~\ref{prop:three}. The side lines of a triangle (shaded) cut the
circle in chords $[P_k,P_{k+3}]$, $k=0,1,2$; the arc from $P_k$ to $P_{k+1}$ has angle $2\pi t_k$. The midpoint $M_1$
of the arc from $P_1$ to $P_2$ is at distance at least $\frac12$ from all three lines (dotted perpendiculars).}
\label{fig:sixarc}
\end{figure}

Let $M_k$ be the midpoint of the arc from $P_k$ to $P_{k+1}$. The arcs from $M_k$ to $P_k$ and to $P_{k+1}$ have
angle $2\pi\cdot\frac{t_k}2$; going counter-clockwise, those to $P_{k+2}$ and $P_{k+3}$ have angles $2\pi$ times
$\frac{t_k}2+t_{k+1}$ and $\frac{t_k}2+t_{k+1}+t_{k+2}$; going clockwise, those to $P_{k-1}$ and $P_{k-2}$ have angles
$2\pi$ times $\frac{t_k}2+t_{k-1}$ and $\frac{t_k}2+t_{k-1}+t_{k-2}$. So, by the two facts, the distances from $M_k$ to
the lines $P_kP_{k+3}$, $P_{k+1}P_{k-2}$ and $P_{k+2}P_{k-1}$ are $2F^1_k(t)$, $2F^2_k(t)$ and $2F^3_k(t)$, where
\[
  F^1_k=\varsigma\big(\tfrac{t_k}2\big)\,\varsigma\big(\tfrac{t_k}2+t_{k+1}+t_{k+2}\big),\quad
  F^2_k=\varsigma\big(\tfrac{t_k}2\big)\,\varsigma\big(\tfrac{t_k}2+t_{k-1}+t_{k-2}\big),\quad
  F^3_k=\varsigma\big(\tfrac{t_k}2+t_{k-1}\big)\,\varsigma\big(\tfrac{t_k}2+t_{k+1}\big).
\]
It therefore suffices to show that every $t\in\mathcal T$ lies in one of the sets
\[
  \mathcal G_k=\{t\in\mathcal T:F^1_k(t),F^2_k(t),F^3_k(t)\ge\tfrac14\}.
\]
(Then $t_k>0$, as $F^1_k(t)>0$, so $M_k$ is the midpoint
of an arc of positive length.)

\emph{Sine products.} If $c\le\frac s2$, $s\le1$ and
\begin{equation}\label{eq:sixarc-star}
  12c\ge1,\qquad 2c+2s\ge1,\qquad 6c+s\ge1,\qquad 3s\le12c+1,
\end{equation}
then $\varsigma(c)\varsigma(s-c)\ge\frac14$. Indeed, these conditions define the convex polygon in the $(c,s)$-plane
with vertices
\[
  (\tfrac16,\tfrac13),\quad(\tfrac1{10},\tfrac25),\quad(\tfrac1{12},\tfrac12),\quad(\tfrac1{12},\tfrac23),
  \quad(\tfrac16,1),\quad(\tfrac12,1),
\]
on which $0<c\le s-c<1$. At the last vertex $\varsigma(c)\varsigma(s-c)=1$. At the others, as $\varsigma(u)=\varsigma(1-u)$, the
pairs $\{c,s-c\}$ reduce to $\{\frac16,\frac16\}$, $\{\frac1{10},\frac3{10}\}$ and $\{\frac1{12},\frac5{12}\}$, and
$\sin\frac\pi6=\frac12$, $\sin\frac\pi{10}\sin\frac{3\pi}{10}=\frac{\sqrt5-1}4\cdot\frac{\sqrt5+1}4$ and
$\sin\frac\pi{12}\sin\frac{5\pi}{12}=\frac12\sin\frac\pi6$, so $\varsigma(c)\varsigma(s-c)=\frac14$. As $\log\varsigma$ is
concave on $(0,1)$ (its second derivative is $-\pi^2/\sin^2(\pi u)$), $\log\varsigma(c)+\log\varsigma(s-c)$ is a concave
function of $(c,s)$ on the polygon, so it is at least $\log\frac14$ there.

\emph{A linear condition.} Let $w_i=t_i+t_{i+1}+t_{i+2}$ (a \emph{block}). The two arguments of $F^1_k$, $F^2_k$ and $F^3_k$ have
sums $w_k$, $w_{k-2}$ and $w_{k-1}$, the three blocks containing $t_k$, and both arguments are at least
$\frac{t_k}2$. As \eqref{eq:sixarc-star} persists when $c$ increases, the above, applied with $c$ the smaller argument
and $s$ the block (which satisfy $c\le\frac s2$ and $s\le1$), shows: $t\in \mathcal G_k$ if $\tau=t_k$ satisfies
\begin{equation}\label{eq:sixarc-G}
  6\tau\ge1\quad\text{and}\quad 3w\le6\tau+1,\quad \tau+2w\ge1,\quad 3\tau+w\ge1\qquad
  \text{for }w=w_{k-2},w_{k-1},w_k.
\end{equation}
Write such a block as $w=\tau+u$, and let $v=1-w$ be the sum of the three $t_i$ outside it. Then the last two
conditions say $v\le2\tau+u$ and $v\le3\tau$, that is, $v\le2\tau+\min(\tau,u)$. Given $6\tau\ge1$, they hold if
$w\ge\frac12$, as then $v\le\frac12\le3\tau$ and $v\le\frac12\le w=\tau+u\le2\tau+u$.

\emph{A large arc.} Suppose first that $\tau=\max_it_i\ge\frac13$, and choose $k$ with $t_k=\tau$. Then $6\tau\ge2$,
every block satisfies $3w\le3\le6\tau+1$, and each of the three blocks containing $t_k$ satisfies $w\ge\tau\ge\frac13$,
so $v=1-w\le\frac23\le2\tau\le2\tau+\min(\tau,u)$. So $t\in\mathcal G_k$ by~\eqref{eq:sixarc-G}. From now on
$t_i<\frac13$ for all $i$.

\emph{Normalisation.} Shifting and reversing the indices of $t$ permutes the sets $\mathcal G_k$ (it permutes the
$F^j_k$; the reversal $t_i\mapsto t_{2-i}$ sends $\mathcal G_k$ to $\mathcal G_{2-k}$). So we may assume $w_0\ge w_i$ for all $i$, and, applying $(t_i)\mapsto(t_{2-i})$, which maps $w_i$ to $w_{-i}$ and
exchanges $t_0$ and $t_2$, also $t_0\ge t_2$. Write $(t_0,\dots,t_5)=(p,q,r,x,y,z)$ and $h=3p+2(y+z)-1$. The
normalised $t$ form the union of the four pieces
\[
  \text{I: }q\ge p;\qquad\text{II: }p\ge q,\ h\ge0;\qquad\text{III: }p\ge q\ge r,\ h\le0;\qquad
  \text{IV: }p\ge r\ge q,\ h\le0
\]
(each also defined by $t\in\mathcal T$, $w_0\ge w_1,\dots,w_5$, $p\ge r$ and $t_i<\frac13$), and we show that I and III lie in $\mathcal G_1$, II
in $\mathcal G_0$ and IV in $\mathcal G_2$. In this notation the conditions $w_0\ge w_i$ read $p\ge x$, $p+q\ge x+y$,
$p+q+r\ge\frac12\ge x+y+z$, $q+r\ge y+z$ and $r\ge z$.

In I and II let $\tau=\max(p,q,r)$ ($\tau=q$ in I, $\tau=p$ in II). Then $3\tau\ge w_0\ge\frac12$, so $6\tau\ge1$, and
every block satisfies $3w\le3w_0\le9\tau<6\tau+1$. In III and IV let $\tau=\max(q,r)$ ($\tau=q$ in III, $\tau=r$ in
IV). Here $h\le0$, which reads $q+r+x\ge2p+y+z$. Hence $1-w_1=p+y+z\le w_1-p$, so $w_1\ge\frac12$; and, as $x\le p$,
$q+r\ge p+y+z\ge x+y+z$. So $1-p=(q+r)+(x+y+z)\le2(q+r)\le4\tau$, and $p<\frac13$ gives $6\tau>1$; and every block
satisfies $3w\le3w_0\le3p+6\tau<6\tau+1$. In each piece $\tau=t_k$ with $k$ as stated, and $w_0$ (in III and IV also
$w_1$) is a block containing $t_k$ with $w\ge\frac12$ ($w_0$ contains $t_0,t_1,t_2$ and $w_1$ contains $t_1,t_2$). So it remains to check $v\le2\tau+\min(\tau,u)$ for the other
blocks containing $t_k$.

\emph{The four pieces.}
\begin{itemize}
\item I ($k=1$, $\tau=q\ge p\ge r$): for $w_1=q+(r+x)$, $v=p+y+z\le q+(q+r)$ and $r\le\min(q,r+x)$; for
$w_5=q+(z+p)$, $v=r+x+y\le p+(p+q)\le2q+p$ and $p\le\min(q,z+p)$.
\item II ($k=0$, $\tau=p$): for $w_4=p+(y+z)$, $v=q+r+x\le3p$, and $v\le2p+y+z$ is $h\ge0$; for $w_5=p+(z+q)$,
$v=r+x+y\le p+(p+q)$ and $q\le\min(p,z+q)$.
\item III ($k=1$, $\tau=q\ge r$): the remaining block is $w_5=q+(z+p)$, where $z+p\ge q$ and
$v=r+x+y\le r+(q+r)\le3q$ (as $x+y\le x+y+z\le q+r$).
\item IV ($k=2$, $\tau=r\ge q$): the remaining block is $w_2=r+(x+y)$, and $v=p+q+z$. From $q+r\ge p+y+z$ we get
$v\le2q+r-y\le3r$ (as $q\le r$ and $y\ge0$), and from $q+r+x\ge2p+y+z$ we get $v\le2q+r+x-p-y\le2r+x+y$, as $2q\le p+r$.
\end{itemize}
So I and III lie in $\mathcal G_1$, II in $\mathcal G_0$ and IV in $\mathcal G_2$, which proves the claim.

Finally, for non-collinear points the spanned lines are the side lines, so $\rho\ge\frac12$; three collinear points
span one line $L$, and the midpoint of the larger arc cut off by $L\cap\ball^2$ is at distance $1+\dist(0,L)\ge1$ from it. Hence $\lambda_2(3)\ge\frac12$. For the
inscribed equilateral triangle with vertices $a_1,a_2,a_3$ the side lines are $\{\ip x{a_i}=-\frac12\}$; for
$x\in\ball^2$ some $\ip x{a_i}$ lies in $[-1,0]$, as $\sum_i\ip x{a_i}=0$ and $|\ip x{a_i}|\le1$, so
$|\ip x{a_i}+\frac12|\le\frac12$ and $\rho\le\frac12$.
\end{proof}

\begin{remark}[Equality cases]\label{rem:boundary}
Three points of $\mathcal T$ correspond to extremal configurations: $t=(\frac13,0,\frac13,0,\frac13,0)$ (a large arc)
to the inscribed equilateral triangle, $t=(\frac16,\dots,\frac16)$ (in I and II) to three lines through the centre at
angles $\frac\pi3$ (the limit of small equilateral triangles at the centre), and
$t=(\frac13,\frac16,\frac16,\frac13,0,0)$ (a large arc) to three lines through $b=(1,0)$ of directions $0,\pm\frac\pi6$. The last
are the limit of the tiny triangles $T_\ell=\{(1-\ell,0),b,(1-\frac\ell2,\frac\ell{2\sqrt3})\}$ at the boundary (angles
$\frac\pi6,\frac\pi6,\frac{2\pi}3$; in $\ball^2$ for $0<\ell\le2$, as $|1-\ell|\le1$ and the apex has squared norm $1-\ell+\frac{\ell^2}3$):
two of their side lines are limit lines, and the third is parallel to one at distance $\frac\ell2$. The three limit
lines have covering radius at most $\frac12$ (shown below), so $\rho(T_\ell)\le\frac12+\frac\ell2$, while
$\rho(T_\ell)\ge\frac12$ by Proposition~\ref{prop:three}; hence $\rho(T_\ell)\to\frac12$. For the limit lines, take
$x=b+r(-\cos\theta,\sin\theta)\in\ball^2$ with $r\ge0$ and $0\le\theta\le\frac\pi2$ (every point of $\ball^2$ has this form with $|\theta|\le\frac\pi2$, as its
first coordinate is at most $1$, and the reflection in the first axis gives $\theta\ge0$); then $r\le2\cos\theta$, and the
distances to the lines of directions $0$ and $-\frac\pi6$ are $r\sin\theta\le\sin2\theta$ and $r|\sin(\theta-\frac\pi6)|\le|\sin(2\theta-\frac\pi6)-\frac12|$;
the first is at most $\frac12$ if $\theta\le\frac\pi{12}$, the second otherwise (as then
$0<2\theta-\frac\pi6\le\frac{5\pi}6$). In all three cases the largest
distance from a point of $\ball^2$ to the nearest of the three lines is exactly $\frac12$: for the inscribed triangle by
Proposition~\ref{prop:three}; for the lines through the centre as every $x\in\ball^2$ is within angle $\frac\pi6$ of one
of them, so at distance at most $|x|\sin\frac\pi6\le\frac12$, with equality for unit vectors bisecting two of them; and
for the lines through $b$ by the above, with equality at $(\frac12,\frac{\sqrt3}2)$, at distances $\frac{\sqrt3}2,1,\frac12$ from the lines of directions
$0,\frac\pi6,-\frac\pi6$.
\end{remark}
\subsection{Near the extremal pencil}\label{sec:window}

The bound $\sin(\pi/(2(d+1)))$ holds not only for hyperplanes tending to the centre (the Barrier Theorem~(a)) but in
an explicit neighbourhood of the extremal pencil (Proposition~\ref{prop:window}; Figure~\ref{fig:d3} shows the pencil
for $d=3$). Neither the conditions nor the proofs use the fact that the hyperplanes are spanned by points. The main tool is
Lemma~\ref{lem:caps}, which the proof of Theorem~\ref{thm:tetra} also uses.

Throughout this subsection $d\ge2$, $K=d+1$ $(=\binom{d+1}d)$ and $s=\sin(\pi/(2K))$, so that $2K\arcsin s=\pi$; for $d=3$,
$s=\sin(\pi/8)$. The idea is as follows. A hyperplane $H=\{\ip yu=m\}$ gives two caps of the sphere, one on each side,
of points at distance at least $s$ from $H$. The $K$ hyperplanes give $2K$ caps, which we number cyclically by
$\Z_{2K}$ so that $K$ consecutive caps (a \emph{window}) belong to the $K$ hyperplanes, one cap each; a point common to the caps
of one window is at distance at least $s$ from every hyperplane. Near the pencil, the caps of a window are spread
along a half great circle. We show that the two extreme caps of some window meet (Step~1, an averaging argument,
Lemma~\ref{lem:opposite-caps}), and that the middle caps then contain any common point of these two (Step~2, a linear
condition~\eqref{eq:caps-G}).

For $|t|\le1-s$ put $\Delta(t)=\arcsin(s+t)-\arcsin(s-t)$, $\chi(t)=\arcsin(s+t)+\arcsin(s-t)-2\arcsin s$ and
\[
  W_K(t)=\Delta(t)-K\chi(t)=\pi-(K-1)\arcsin(s+t)-(K+1)\arcsin(s-t),
\]
using $2K\arcsin s=\pi$. Let $f(y)=(1-y^2)^{-1/2}=\arcsin'(y)$ for $|y|<1$; $f$ is even, $f\ge1$, and $f$ is
increasing on $[0,1)$. Call $\mu\ge0$ \emph{admissible} if $\mu<1-s$ and $W_K\ge0$ on $[0,\mu]$.

\begin{lemma}\label{lem:W}
\begin{enumerate}[label=(\alph*)]
  \item If $\mu\ge0$ and $s+\mu\le2\sqrt K/(K+1)$, then $\mu$ is admissible.
  \item For $K=4$, $\mu=\frac35$ is admissible.
\end{enumerate}
\end{lemma}

\begin{proof}
(a) As $(K+1)^2-4K=(K-1)^2>0$, $s+\mu<1$. Let $0\le t\le\mu$. Writing $\pi=(K+1)\arcsin s+(K-1)\arcsin s$,
\[
  W_K(t)=(K+1)\int_{s-t}^{s}f-(K-1)\int_s^{s+t}f\ \ge\ t\bigl[(K+1)-(K-1)f(s+t)\bigr]\ \ge\ 0,
\]
as $f\ge1$, $f$ is increasing on $[s,s+t]\subset[0,1)$, and $f(s+t)\le\frac{K+1}{K-1}$ is equivalent to
$(s+t)^2\le1-(\frac{K-1}{K+1})^2=\frac{4K}{(K+1)^2}$.

(b) Here $s=\sin(\pi/8)<0.382684<\frac25$, so $\frac35<1-s=0.617\ldots$, and $W(t)=W_4(t)=\pi-3\arcsin(s+t)-5\arcsin(s-t)$.
$W(0)=0$, and $W'(t)=5f(s-t)-3f(s+t)$ for $0\le t<1-s$, which is $\ge0$ if and only if
$25(1-(s+t)^2)\ge9(1-(s-t)^2)$, that is, $16t^2+68st-16(1-s^2)\le0$. So $W$ increases up to the positive root
$t^*=(\sqrt{64+225s^2}-17s)/8=0.4175\ldots$ of this quadratic and decreases on $[t^*,1-s)$, hence
$W\ge\min(W(0),W(\frac35))$ on $[0,\frac35]$; and $W(\frac35)>0$: since $\arcsin y=\frac\pi2-\arcsin\sqrt{1-y^2}$ for
$y\in[0,1]$ and $\arcsin z\ge z$ for $z\in[0,1]$,
$W(\frac35)=-\frac\pi2+3\arcsin\sqrt{1-(s+\frac35)^2}+5\arcsin(\frac35-s)\ge-\frac\pi2+3\sqrt{1-(s+\frac35)^2}+5(\frac35-s)>0.07$,
using $s<0.382684$ and $\pi<3.1416$.
\end{proof}

A \emph{labelling} is a pair $(\iota,\zeta)$ of a bijection $\iota:\{0,\dots,K-1\}\to\{1,\dots,K\}$ and signs
$\zeta_0,\dots,\zeta_{K-1}\in\{1,-1\}$; for $k\in\Z_{2K}$ we write $\iota(k)$ for the value of $\iota$ at the residue
of $k$ mod $K$, and put $\zeta_{k+K}=-\zeta_k$.

\begin{lemma}[Two nearly opposite caps]\label{lem:opposite-caps}
Let $(\iota,\zeta)$ be a labelling and $m_1,\dots,m_K\in[-\mu,\mu]$ for an admissible $\mu$, and put $\beta_k=\arcsin(s+\zeta_km_{\iota(k)})$ for
$k\in\Z_{2K}$. Let $\ell_0,\dots,\ell_{K-1}$ be real numbers with $\ell_0+\dots+\ell_{K-1}\ge\pi$, and put
$\ell_{j+K}=\ell_j$, so that $\ell_j$ is defined for $j\in\Z_{2K}$. Then $\Phi_j:=\ell_j-\beta_j-\beta_{j+K+1}\ge0$
for some $j\in\Z_{2K}$.
\end{lemma}

\begin{proof}
Let $\mu_0=\max_i|m_i|\le\mu<1-s$; then $|s+\zeta_km_{\iota(k)}|\le s+\mu_0<1$, so the $\beta_k$ are defined. Put
$A_i=\arcsin(s+m_i)+\arcsin(s-m_i)$ and $\delta_k=\beta_k-\beta_{k+K}$. Then $\beta_k+\beta_{k+K}=A_{\iota(k)}$,
$\delta_{k+K}=-\delta_k$ and $\delta_k=\Delta(\zeta_km_{\iota(k)})$ (as $\beta_{k+K}=\arcsin(s-\zeta_km_{\iota(k)})$),
so $|\delta_k|=\Delta(|m_{\iota(k)}|)$, as $\Delta$ is odd and increasing on $[s-1,1-s]$ (its derivative
$f(s+t)+f(s-t)$ is positive on the open interval). Hence $\Phi_j+\Phi_{j+K}=2\ell_j-A_{\iota(j)}-A_{\iota(j+1)}$ and
$\Phi_j-\Phi_{j+K}=\delta_{j+1}-\delta_j$, so
$\max(\Phi_j,\Phi_{j+K})=\ell_j-\frac12(A_{\iota(j)}+A_{\iota(j+1)})+\frac12|\delta_{j+1}-\delta_j|$. As $j$ runs over
$0,\dots,K-1$, both $\iota(j)$ and $\iota(j+1)$ run over $\{1,\dots,K\}$; averaging over these $j$,
\[
  \max_{j\in\Z_{2K}}\Phi_j\ \ge\ \frac1K\Bigl[\Lambda-\sum_{i=1}^KA_i+\frac12\sum_{j=0}^{K-1}|\delta_{j+1}-\delta_j|\Bigr],
  \qquad\Lambda=\ell_0+\dots+\ell_{K-1} .
\]
Here $\Lambda\ge\pi$ by hypothesis; $\sum_iA_i=2K\arcsin s+\sum_i\chi(m_i)=\pi+\sum_i\chi(m_i)$; and the summands
$|\delta_{j+1}-\delta_j|$ are $K$-periodic in $j$, so for every $a$ their sum over $j=0,\dots,K-1$ equals the sum over
$j=a,\dots,a+K-1$, which is at least $|\delta_{a+K}-\delta_a|=2|\delta_a|$; choosing $a\in\{0,\dots,K-1\}$ with
$|\delta_a|$ maximal gives $\frac12\sum_j|\delta_{j+1}-\delta_j|\ge\max_i\Delta(|m_i|)=\Delta(\mu_0)$. Finally $\chi$ is
even, and $\chi'(t)=f(s+t)-f(s-t)\ge0$ for $0\le t<1-s$ (as $|s-t|\le s+t$), so $\sum_i\chi(m_i)\le K\chi(\mu_0)$.
Therefore
\begin{equation*}
  \max_{j\in\Z_{2K}}\Phi_j\ \ge\ \frac1K\bigl[\Delta(\mu_0)-K\chi(\mu_0)\bigr]=\frac1KW_K(\mu_0)\ \ge\ 0,
\end{equation*}
as $0\le\mu_0\le\mu$ and $\mu$ is admissible.
\end{proof}

\begin{lemma}[Caps]\label{lem:caps}
Let $(\iota,\zeta)$ be a labelling, and let $H_i=\{y\in\R^d:\ip y{u_i}=m_i\}$, $i=1,\dots,K$, be hyperplanes with
$|u_i|=1$ and $\max_i|m_i|\le\mu$ for an admissible $\mu$. For $k\in\Z_{2K}$ put $c_k=\zeta_ku_{\iota(k)}$ and $t_k=s+\zeta_km_{\iota(k)}$. Suppose that for
every $k\in\Z_{2K}$ and $j\in\{k+1,\dots,k+K-2\}$ there are $\gamma,\gamma'\ge0$ with
\begin{equation}\label{eq:caps-G}
  \gamma t_k+\gamma't_{k+K-1}-|c_j-\gamma c_k-\gamma'c_{k+K-1}|\ \ge\ t_j .
\end{equation}
Then some $x\in\Sph^{d-1}$ has $\dist(x,H_i)\ge s$ for $i=1,\dots,K$.
\end{lemma}

\begin{proof}
For $c\in\Sph^{d-1}$ and $-1<t<1$ let $C(c,t)=\{x\in\Sph^{d-1}:\ip xc\ge t\}$, a closed cap of angular radius
$\arccos t=\frac\pi2-\arcsin t$. Then $c_{k+K}=-c_k$, and as $|t_k|\le s+\mu<1$, the cap $C_k=C(c_k,t_k)$ is defined
for $k\in\Z_{2K}$; write $\beta_k=\arcsin t_k$. If $x\in C_k$, then $\zeta_k(\ip x{u_{\iota(k)}}-m_{\iota(k)})\ge s$, so
$\dist(x,H_{\iota(k)})\ge s$. The caps $C_k,\dots,C_{k+K-1}$ belong to
$H_{\iota(k)},\dots,H_{\iota(k+K-1)}$, which are $H_1,\dots,H_K$, each once, so it suffices to find a common point of $K$ consecutive caps.

\emph{Step 1 (two nearly opposite caps meet).} Let $\ell_j=\angle(c_j,c_{j+1})$ for $j\in\Z_{2K}$; then
$\ell_{j+K}=\ell_j$. The caps $C_j$ and $C_{j+K+1}$ have centres $c_j$ and $c_{j+K+1}=-c_{j+1}$, at angle
$\pi-\ell_j$, and radii adding up to $\pi-\beta_j-\beta_{j+K+1}$. Two closed caps whose centres are at angle $\omega$
at most the sum of their radii meet: the point at angle $\min(r,\omega)$ from the first centre, $r$ its radius, on a
shortest great-circle arc to the second centre lies in both (if $\omega=0$ this is the common centre, and if
$\omega=\pi$ any half great circle will do). So $C_j$ and $C_{j+K+1}$ meet if
\[
  \Phi_j:=\ell_j-\beta_j-\beta_{j+K+1}\ \ge\ 0 .
\]
Here $\ell_0+\dots+\ell_{K-1}\ge\pi$, being the length of a path from $c_0$ to $c_K=-c_0$; and
$\beta_k=\arcsin(s+\zeta_km_{\iota(k)})$. So, by Lemma~\ref{lem:opposite-caps}, $\Phi_j\ge0$, and $C_j$ and
$C_{j+K+1}$ meet, for some $j\in\Z_{2K}$.

\emph{Step 2 (the middle caps contain the meeting point).} Take such a $j$, put $k=j+K+1$, so that $k+K-1=j$ in
$\Z_{2K}$, and take $x\in C_k\cap C_{k+K-1}$. For $j'\in\{k+1,\dots,k+K-2\}$ and $\gamma,\gamma'\ge0$ as
in~\eqref{eq:caps-G}, as $|x|=1$,
\begin{align*}
  \ip x{c_{j'}}&=\gamma\ip x{c_k}+\gamma'\ip x{c_{k+K-1}}+\ip x{c_{j'}-\gamma c_k-\gamma'c_{k+K-1}}\\
  &\ge\gamma t_k+\gamma't_{k+K-1}-|c_{j'}-\gamma c_k-\gamma'c_{k+K-1}|\ \ge\ t_{j'} .
\end{align*}
So $x$ lies in $C_k,\dots,C_{k+K-1}$.
\end{proof}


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

That is, the normals are within $\alpha$ of those of the extremal pencil (whose hyperplanes contain the
$(d-2)$-flat $\{e_1,e_2\}^\perp$), and each hyperplane passes within $M$ of the centre. The bound on $M+\alpha$ is $\frac16$ for $d=2$,
$(\sqrt2-1)\sin(\pi/8)=0.1585\ldots$ for $d=3$, and $\sin(\pi/10)/\sqrt5=(5-\sqrt5)/20=0.1381\ldots$ for $d=4$. The
constant $s$ cannot be increased: the pencil itself ($M=\alpha=0$) is a regular pencil of $K$ hyperplanes, with
covering radius $s$ (Section~\ref{sec:intro}). (A pencil is not the set of facet hyperplanes of a simplex, but simplices give the same limit value $\sin(\pi/(2K))$;
see Corollary~\ref{cor:simplex}.)

\begin{proof}
Apply Lemma~\ref{lem:caps} to $H_0,\dots,H_{K-1}$, taken as its $H_1,\dots,H_K$ in this order, with $\iota(k)=k+1$
($k=0,\dots,K-1$), the given signs and $\mu=M$. Reading the indices of $u$ and $m$ mod $K$, this gives
$c_k=\zeta_ku_k$ and $t_k=s+\zeta_km_k$ for $k\in\Z_{2K}$, and $s-M\le t_k\le s+M$.

\emph{$M$ is admissible.} $M\le s\cos(\pi/K)/(1+\cos(\pi/K))<\frac s2$ and $s\le\frac\pi{2K}$, so
$s+M<\frac32s\le\frac{3\pi}{4K}\le\frac{2\sqrt K}{K+1}$; the last inequality, $3\pi(K+1)\le8K^{3/2}$, holds for $K=3$
($12\pi<41$), and its right side minus its left side increases in $K$ (derivative $12\sqrt K-3\pi>0$). So $M$ is
admissible by Lemma~\ref{lem:W}(a).

\emph{The pencil directions.} Define $q_k$ by the formula in the statement for all integers $k$; then $q_{k+K}=-q_k$,
and as $c_{k+K}=-c_k$, the hypothesis gives $|c_k-q_k|\le\alpha$ for all $k\in\Z_{2K}$. For
$v(\theta)=\cos\theta\,e_1+\sin\theta\,e_2$ and reals $a,b,c$ with $\sin(b-a)\ne0$,
\[
  \sin(b-a)\,v(c)=\sin(b-c)\,v(a)+\sin(c-a)\,v(b):
\]
both sides are linear in $(\cos c,\sin c)$ and agree at $c=a$ and $c=b$, and $(\cos a,\sin a)$, $(\cos b,\sin b)$ form a basis of $\R^2$, as
$\sin(b-a)\ne0$. With
$a=k\pi/K$, $b=(k+K-1)\pi/K$ (so $\sin(b-a)=\sin(\pi/K)$) and $c=(k+i)\pi/K$ this gives, for $1\le i\le K-2$,
\[
  q_{k+i}=\gamma_iq_k+\gamma'_iq_{k+K-1},\qquad \gamma_i=\frac{\sin((i+1)\pi/K)}{\sin(\pi/K)}>0,\quad
  \gamma'_i=\frac{\sin(i\pi/K)}{\sin(\pi/K)}>0 .
\]
(For $K=4$: $q_{k+1}=\sqrt2\,q_k+q_{k+3}$ and $q_{k+2}=q_k+\sqrt2\,q_{k+3}$.) Their sum is
$g_i=\gamma_i+\gamma'_i=\sin((2i+1)\pi/(2K))/\sin(\pi/(2K))$ (sum-to-product, and
$\sin(\pi/K)=2\sin(\pi/(2K))\cos(\pi/(2K))$). As $(2i+1)\pi/(2K)\in[\frac{3\pi}{2K},\pi-\frac{3\pi}{2K}]$,
\[
  g_i\ \ge\ g:=\frac{\sin(3\pi/(2K))}{\sin(\pi/(2K))}=3-4s^2=1+2\cos(\pi/K).
\]

\emph{Condition~\eqref{eq:caps-G}.} Let $k\in\Z_{2K}$ and $j=k+i$ with $1\le i\le K-2$, and take
$(\gamma,\gamma')=(\gamma_i,\gamma'_i)$. Then
$\nu=c_j-\gamma c_k-\gamma'c_{k+K-1}=(c_j-q_j)-\gamma(c_k-q_k)-\gamma'(c_{k+K-1}-q_{k+K-1})$ has
$|\nu|\le(1+g_i)\alpha$, and
\[
  \gamma t_k+\gamma't_{k+K-1}-|\nu|-t_j\ \ge\ g_i(s-M)-(1+g_i)\alpha-(s+M)=(g_i-1)s-(g_i+1)(M+\alpha)\ \ge\ 0,
\]
as $(g_i-1)/(g_i+1)\ge(g-1)/(g+1)=\cos(\pi/K)/(1+\cos(\pi/K))$, so that $(g_i-1)s/(g_i+1)\ge s\cos(\pi/K)/(1+\cos(\pi/K))\ge M+\alpha$. This
is~\eqref{eq:caps-G}, so Lemma~\ref{lem:caps} gives $x\in\Sph^{d-1}$ with $\dist(x,H_k)\ge s$ for all $k$. For the
last claim, the facet hyperplanes of $P$ are its spanned hyperplanes, and $x\in\Sph^{d-1}\subset\ball^d$.
\end{proof}
