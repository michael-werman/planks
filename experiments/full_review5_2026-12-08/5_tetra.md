# Referee packet: 5_tetra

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
Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with the Main Theorem~(c),
$\lambda_3(4)=\sin(\pi/8)$, and
Conjecture~\ref{conj:simplex} holds for $d=3$.
\end{theorem}

The proof (Appendix~\ref{app:tetra}) is computer-assisted. As $\rho(P)$ depends only on the four facet planes, each
given by a unit normal and an offset (three parameters), and orthogonal maps remove three of the twelve, a normalised
tetrahedron is a point of a box $D\subset\R^9$ (the four offsets, the first stereographic coordinate of the second facet normal, and both
stereographic coordinates of the third and fourth; the first normal is $e_3$). We cover
$D$ by boxes, each certified in exact rational arithmetic by one of five tests: three exclude points of $D$ violating
(F), (N) or (O1)--(O3) of Appendix~\ref{app:tetra}, and two show $\rho\ge\sin(\pi/8)$, by a witness point or by
Lemma~\ref{lem:caps}. Near the pencil the search relies on the latter test. At the extremal pencil $\rho=\sin(\pi/8)$ exactly, so a
witness point has no margin there to absorb the variation of the planes over a box. But
Lemma~\ref{lem:caps} asks for inequalities between the normals and offsets of the planes, not for a point, and~\eqref{eq:caps-G} holds
there, for the labelling with $c_k=q_k$ and $t_k=s$, with slack $\sqrt2\sin(\pi/8)$ for
$(\gamma,\gamma')=(\sqrt2,1)$ if $j=k+1$ and $(1,\sqrt2)$ if $j=k+2$, as in the proof of Proposition~\ref{prop:window}
with $K=4$; so, by continuity, Lemma~\ref{lem:caps} applies on every
small enough box near the pencil. No region needs a separate argument.

\section{Proof of Theorem~\ref{thm:tetra}}\label{app:tetra}

Let $s=\sin(\pi/8)$. Planes are written $H=\{y:\ip yu=m\}$ with $|u|=1$, so that $\dist(x,H)=|\ip xu-m|$.

\emph{Outline.} We follow the plan of Section~\ref{sec:tetra}: degenerate sets are handled directly, a tetrahedron
is normalised to a point $p$ of a box $D\subset\R^9$ satisfying (F), (N) and (O1)--(O3) below, and the boxes of a
bisection of $D$ are certified by the tests DOM, ORD, INF (no point of the box satisfies (N), all of (O1)--(O3), or
(F), respectively) and WIT, WIN ($\rho\ge s$ at every point of the box).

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
$\rho(P)$ or~(F). So we may first fix the sign of $(u_1,m_1)$ so that $m_1\ge0$, and rotate $u_1$ to $e_3=(0,0,1)$; then fix the signs of
$(u_2,m_2),(u_3,m_3),(u_4,m_4)$ so that $u_2,u_3,u_4$ have nonnegative third coordinates; then rotate about $e_3$ so that $u_2$ has second coordinate
$0$ and nonnegative first coordinate; and finally, if needed, apply $(y_1,y_2,y_3)\mapsto(y_1,-y_2,y_3)$, which fixes $e_3$, $u_2$, the offsets
and third coordinates, so that $u_3$ has nonnegative second coordinate. A unit vector with nonnegative third coordinate is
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
quantity at $p^0$, and $h_{m_i}$, $h_{a_i}$, $h_{b_i}$ the half-widths in the coordinates $m_i$, $a_i$, $b_i$. For $p\in Q$,
$|m_i-m_i^0|\le h_{m_i}$ and $|u_i-u_i^0|\le r_i$, where $r_1=0$ and, for $i=2,3,4$ with stereographic coordinates
$(a_i,b_i)$ (for $i=2$, $b_2=0$ and $h_{b_2}=0$),
\[
  r_i=\frac{2\sqrt{h_{a_i}^2+h_{b_i}^2}}{1+\min_Qa_i^2+\min_Qb_i^2}.
\]
Indeed $\operatorname{St}$ is conformal, with $|d\operatorname{St}|=2|d(a,b)|/(1+a^2+b^2)$; integrate along the segment
from $(a^0,b^0)$ to $(a,b)=(a_i,b_i)$, which lies in the projection of $Q$, has length at most $\sqrt{h_{a_i}^2+h_{b_i}^2}$, and on which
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
    $\sum\xi_lm_l=\ip y{\sum\xi_lu_l}\le|\sum\xi_lu_l|$, whereas
    $\sum\xi_lm_l\ge\sum(\xi_lm_l^0-|\xi_l|h_{m_l})>|\sum\xi_lu_l^0|+\sum|\xi_l|r_l\ge|\sum\xi_lu_l|$.
    (One $\xi_l$ may vanish; then two of the planes have no common point in $\ball^3$.)
  \item[WIT:] for some $x\in\ball^3$ with rational coordinates ($|x|\le1$ checked exactly), $|\ip x{u_i^0}-m_i^0|-h_{m_i}-|x|r_i\ge s$ for $i=1,\dots,4$. Then, as
    $|\ip x{u_i}-m_i|\ge|\ip x{u_i^0}-m_i^0|-|x|\,|u_i-u_i^0|-|m_i-m_i^0|$,
    $\dist(x,H_i)\ge s$ for all $i$ at every point of $Q$, so $\rho\ge s$ on $Q$.
  \item[WIN:] $\max_Q|m_i|\le\frac35$ for all $i$, and for some labelling $(\iota,\zeta)$ as in Lemma~\ref{lem:caps}
    (with $K=4$ and $s=\sin(\pi/8)$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b); the labelling is fixed for the whole box) and every $k\in\Z_8$ and $j\in\{k+1,k+2\}$ there are $\gamma,\gamma'\ge0$ with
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
is certified. A box all of whose sides are below $2^{-30}$ is not split; such an uncertified box would make the run fail, and none
occurred (in fact no box with all sides below $2^{-5}$ was split). The proof uses only that the run ended with every box certified, not any argument for why it does
(Section~\ref{sec:tetra} explains why the extremal pencil is no obstruction). Floating-point
arithmetic only chooses the coordinate to bisect, which test to try, and its data ($x$, $\xi$, the labelling and $\gamma,\gamma'$); every test is
then checked in exact rational arithmetic (Python integers and fractions), with square roots and $s$ replaced by
rational bounds (less than $10^{-30}$ apart for $s$), each taken in the safe direction for the sign of its net coefficient. A
proposal that fails the exact check leads to a further bisection. The certified boxes are the leaves of the bisection
tree of $D$, so they cover $D$, with disjoint interiors.

\emph{The run} (not needed to follow the proof). It processed $27\,066\,615$ boxes, of which $13\,533\,308$ were certified (DOM $137\,686$, ORD $2\,272\,016$, INF
$2\,923\,504$, WIN $68\,782$, WIT $8\,131\,320$). As consistency checks, there is one more leaf than splits, and the exact leaf
volumes add up to the volume of $D$. It took about 40 minutes on four cores. An independent implementation of the exact
tests (with a sharper radius bound for $\operatorname{St}$, and the same floating-point proposals), with a different
bisection, also certifies all of $D$ ($13\,372\,144$ certified boxes). Programs and logs are in
\href{https://github.com/michael-werman/planks/tree/f9e41446b2baa671420b7ccc2ee67440a3977008/certificates/lambda3_four}{\nolinkurl{certificates/lambda3_four/}}
at commit \texttt{f9e4144}; the logs record the SHA-256 of the scripts they ran (Section~\ref{sec:comp}).

\emph{Conclusion.} Every $p\in D$ satisfying (F), (N) and (O1)--(O3) lies in a certified box. DOM, ORD and INF boxes
contain no point satisfying all these conditions (each test excludes the whole closed box), so $p$ lies in a WIT or WIN box, and $\rho(p)\ge s$. With
the Main Theorem~(c), $\lambda_3(4)=\sin(\pi/8)$.\qed