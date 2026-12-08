# Referee packet: 1_construction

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

[sec:intro-upper] (section heading) \subsection{Upper bounds: clusters and additive bases}\label{sec:intro-upper}

[prop:B-blowup]
\begin{proposition}\label{prop:B-blowup}
\leavevmode
\begin{enumerate}[label=(\alph*)]
  \item For $n>d$, $p_d(n)$ is well defined and $n\le p_d(n)\le\binom nd$.
  \item \emph{Blow-up of a seed.} If the set $\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ is a seed $(n_0,N_0)$ with
    $n_0\ge d$, then
    $\liminf_{n\to\infty}p_d(n)/n^d\ge N_0/n_0^d$.
  \item Hence $\sigma_d=\lim p_d(n)/n^d$ exists and equals $\sup_{n>d}p_d(n)/n^d\le1/d!$.
\end{enumerate}
\end{proposition}

## The part under review

\section{Geometric constructions}\label{sec:upper}
We write $\angle(x,y)$ for the angle between nonzero vectors $x$ and $y$; the angle between $x$ and a line through
the centre is the smaller of the two angles.

\subsection{Clusters shrinking towards a flat}\label{sec:clusters}

Lemma~\ref{lem:B-lemma2-flats} below, with $j=d-1$ and $E_0=\R^{d-2}\times\{0\}$, is the cluster picture of Section~\ref{sec:intro-upper}:
the $(t_i,0)$ are the projections of the points onto $E_0$, and the $sa_i\in\R^2$, with lifts $a_i$, their components in $E_0^\perp$.

\begin{lemma}[Clusters shrinking towards a flat]\label{lem:B-lemma2-flats}
Let $1\le j\le d-1$, $m=d-j+1$, and write $\R^d=\R^{j-1}\times\R^m$ ($\R^0$ is a point) and $E_0=\R^{j-1}\times\{0\}$. Let
$t_0,\dots,t_j\in\R^{j-1}$ affinely span $\R^{j-1}$, so that their affine dependencies form a line, spanned by some $c$
with $\sum c_i=0$ and $\sum c_it_i=0$. Let $a_0,\dots,a_j\in\R^m$ with $w=\sum c_ia_i\ne0$ ($c$, and so $w$, is determined up to a nonzero factor,
which affects neither $L_w$ nor $\phi_*$ below; for $j=1$, $c$ is a multiple of $(1,-1)$), and for $s>0$ put
$y_i=(t_i,sa_i)$. Then:
\begin{enumerate}[label=(\roman*)]
  \item the $y_i$ are affinely independent;
  \item as $s\to0$, $\dist(\cdot,\mathcal M_s)\to\dist(\cdot,L_w)$ uniformly on bounded sets, where $\mathcal M_s$ is the
    $j$-flat of the $y_i$ and $L_w=E_0\oplus\R(0,w)$;
  \item for $F$ in a finite nonempty set $\mathcal I$, let $t^F_i,c^F,a^F_i$ (independent of $s$) be as above, with the same $j$ and splitting, the $t^F_i$ affinely
    spanning $\R^{j-1}$, and
    $w_F=\sum_ic_i^Fa_i^F\ne0$, and let $\mathcal M^F_s$ be the $j$-flat of the $(t_i^F,sa_i^F)$. Let
    $\Omega\subset\R^d$ be nonempty and compact, and $R_{E_0}(\Omega)=\max_{x\in\Omega}\dist(x,E_0)$.
    Then, as $s\to0$, the covering radius $\max_{x\in\Omega}\min_{F\in\mathcal I}\dist(x,\mathcal M^F_s)$ tends to a limit
    that is at most $R_{E_0}(\Omega)\sin\phi_*$ and equals $\sin\phi_*$ for $\Omega=\ball^d$; here
    $\phi_*=\max_{v\in\Sph^{m-1}}\min_F\angle(v,\R w_F)\in[0,\pi/2]$, a maximum of a continuous function on $\Sph^{m-1}$. For $j=d-1$, $\phi_*=G/2$, where $G$ is the
    largest gap (Section~\ref{sec:intro-upper}) of the directions of the $w_F$ mod $\pi$.
\end{enumerate}
\end{lemma}

\begin{proof}
(i) Let $\Lambda=\{\beta\in\R^{j+1}:\sum_i\beta_i=0\}$. For $\beta\in\Lambda$,
$\sum_i\beta_iy_i=\sum_{i\ge1}\beta_i(y_i-y_0)$, so these vectors form the direction space of the affine hull of the
$y_i$, and likewise $\sum_i\beta_it_i=\sum_{i\ge1}\beta_i(t_i-t_0)$. Hence $\beta\mapsto\sum_i\beta_it_i$ maps
$\Lambda$ onto $\R^{j-1}$, with kernel $\R c$; let $T:\R^{j-1}\to\Lambda$ be a linear right inverse, and put
$C(u)=\sum_iT(u)_ia_i\in\R^m$. Every $\beta\in\Lambda$ is $T(u)+\kappa c$ with $u=\sum_i\beta_it_i$, and then
$\sum_i\beta_iy_i=(u,sC(u)+s\kappa w)$. Putting $\mu=s\kappa$, the direction space is the image of the linear map
\[
  B_s:\R^{j-1}\times\R\to\R^d,\qquad B_s(u,\mu)=(u,\mu w+sC(u)),
\]
which is injective, as $w\ne0$. So it has dimension $j$, and the $j+1$ points $y_i$ are affinely independent.

(ii) By (i), $\mathcal M_s=y_0+B_s(\R^{j-1}\times\R)$, and $L_w=p+B_0(\R^{j-1}\times\R)$ with $p=(t_0,0)$. Each
$B_s$, $s\ge0$, is injective, and $B_s\to B_0$ as $s\to0$; so the orthogonal projector
$\Pi_s=B_s(B_s^{\mathsf T}B_s)^{-1}B_s^{\mathsf T}$ onto the image of $B_s$ tends to $\Pi_0$. As
$(I-\Pi_s)(x-y_0)-(I-\Pi_0)(x-p)=(\Pi_0-\Pi_s)(x-y_0)+(I-\Pi_0)(p-y_0)$, $\norm{I-\Pi_0}\le1$ and
$|y_0-p|=s|a_0|$, for $|x|\le R$
\[
\begin{aligned}
  |\dist(x,\mathcal M_s)-\dist(x,L_w)|&=\bigl||(I-\Pi_s)(x-y_0)|-|(I-\Pi_0)(x-p)|\bigr|\\
  &\le|(I-\Pi_s)(x-y_0)-(I-\Pi_0)(x-p)|\\
  &\le\norm{\Pi_s-\Pi_0}(R+|t_0|+s|a_0|)+s|a_0|\to0 .
\end{aligned}
\]

(iii) By (ii), $g_F=\dist(\cdot,\mathcal M^F_s)$ tends uniformly on $\Omega$ to $f_F=\dist(\cdot,L_{w_F})$; as
$(g_F)_F\mapsto\max_\Omega\min_Fg_F$ is $1$-Lipschitz in the sup norm, the covering radius tends to
$\max_{x\in\Omega}\min_Ff_F(x)$. Let $x=(z_1,z_2)\in\Omega\subset\R^{j-1}\times\R^m$, so $|z_2|=\dist(x,E_0)\le
R_{E_0}(\Omega)$. As $L_{w_F}=\R^{j-1}\times\R w_F$, $f_F(x)=\dist(z_2,\R w_F)$. This is $0$ if $z_2=0$, and otherwise
$|z_2|\sin\angle(z_2,\R w_F)$ with the angle in $[0,\pi/2]$, where $\sin$ is increasing. So for $z_2\ne0$,
$\min_Ff_F(x)=|z_2|\sin\min_F\angle(z_2,\R w_F)\le R_{E_0}(\Omega)\sin\phi_*$ (take $v=z_2/|z_2|\in\Sph^{m-1}$), and this also holds for $z_2=0$.
For $\Omega=\ball^d$, $R_{E_0}(\Omega)=1$, and the bound is attained at $x=(0,v)$ for a unit vector $v$ attaining $\phi_*$; this maximum exists, as
$v\mapsto\min_F\angle(v,\R w_F)$ is continuous on $\Sph^{m-1}$. For $j=d-1$, the angle from $v\in\Sph^1$ to $\R w_F$ is the distance in
$\R/\pi\Z$ between their directions. So $\phi_*$ is the largest distance in $\R/\pi\Z$ from a point to the finite set of directions of the $w_F$, which is $G/2$: a point in a gap of length $g$ is within $g/2$
of an end of that gap, and the gap's midpoint is at distance exactly $g/2$.
\end{proof}

\subsection{Hyperplanes: moment curves}\label{sec:hyperplanes}

By Lemma~\ref{lem:B-lemma2-flats}, the limiting hyperplane of a $d$-subset $F$ of a cluster is determined by one vector
$w_F\in\R^2$: the affine dependency $c^F$ of the base points of $F$, applied to their lifts. To prescribe the directions
of all the $w_F$ at once, we put the base points at $\eta(x_k,\dots,x_k^{d-2})$, on a scaled moment curve, with
$x_k=-\cot\theta_k$. For a $d$-set $F$ of indices their affine dependencies are spanned by the divided-difference
weights $c^F_k=1/\prod_{l\in F,\,l\ne k}(x_k-x_l)$, which we take as $c^F$, and we take the lifts $1/(\mathrm i-x_k)$ in
$\mathbb C=\R^2$. The whole construction rests on the partial-fraction identity
\begin{equation}\label{eq:pf}
  \sum_{k\in F}\frac{c^F_k}{\mathrm i-x_k}=\frac1{\prod_{k\in F}(\mathrm i-x_k)}
  =\Bigl(\prod_{k\in F}\sin\theta_k\Bigr)\,e^{-\mathrm i\sum_{k\in F}\theta_k}\qquad(0<\theta_k<\pi),
\end{equation}
where the second equality holds as $\mathrm i-x_k=\mathrm i+\cot\theta_k=e^{\mathrm i\theta_k}/\sin\theta_k$. So the
direction of each $w_F$ is, mod $\pi$, minus a sum of $d$ chosen angles, and good constructions come from angles whose
$d$-sums are spread evenly mod $\pi$.

\begin{lemma}[Moment-curve clusters]\label{lem:B-moment}
Let $d\ge2$, $n\ge d$, and let $\theta_1,\dots,\theta_n\in(0,\pi)$ be distinct; put $x_k=-\cot\theta_k$. Identify
$\mathbb C$ with $\R^2$, fix $\eta>0$ with $\eta^2|(x_k,\dots,x_k^{d-2})|^2<\frac12$ for every $k$, and for $s>0$ put
\[
y_k(s)=\bigl(\eta\cdot(x_k,\dots,x_k^{d-2}),\,s/(\mathrm i-x_k)\bigr)\in\R^{d-2}\times\R^2
\]
(the factor $\R^{d-2}$ is absent if $d=2$). For $0<s\le1/\sqrt2$ the $y_k(s)$ are $n$ distinct points of $\ball^d$; let
$P_s$ be the set of these points. Any $d$ of them are affinely independent, and for each $d$-subset
$F$, with base points $\eta(x_k,\dots,x_k^{d-2})$ and lifts $a_k=1/(\mathrm i-x_k)$ ($k\in F$) in
Lemma~\ref{lem:B-lemma2-flats}, the direction of $w_F$ is $-\sum_{k\in F}\theta_k$ mod $\pi$.
If the sums $\sum_{k\in F}\theta_k$ over the $d$-subsets $F$ have largest gap $G$ mod
$\pi$ (Section~\ref{sec:intro-upper}), then $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{lemma}

\begin{proof}
The $x_k$ are distinct, as $\cot$ is injective on $(0,\pi)$, so the last components $s/(\mathrm i-x_k)$ are distinct too; and as $|1/(\mathrm i-x_k)|=\sin\theta_k\le1$,
the choice of $\eta$ gives $|y_k(s)|\le1$ for $s^2\le\frac12$. Fix a $d$-subset $F=\{k_0,\dots,k_{d-1}\}$ and apply
Lemma~\ref{lem:B-lemma2-flats} with $j=d-1$ and $E_0=\R^{d-2}\times\{0\}$, base points
$t^F_i=\eta(x_{k_i},\dots,x_{k_i}^{d-2})$, lifts $a^F_i=a_{k_i}$ and weights $c^F_{k_i}$ in the role of the $c_i$ ($0\le i\le d-1$). By partial fractions (the first equality holds for
$z\notin\{x_k\}$, the second for $|z|>\max_k|x_k|$),
\[
\frac1{\prod_{k\in F}(z-x_k)}=\sum_{k\in F}\frac{c^F_k}{z-x_k}=\sum_{e\ge0}\Bigl(\sum_{k\in F}c^F_kx_k^e\Bigr)z^{-e-1}.
\]
The left side is $O(|z|^{-d})$, so $\sum_kc^F_kx_k^e=0$ for $0\le e\le d-2$: $c^F$ is an affine dependency of the
$t^F_i$, which affinely span $\R^{d-2}$ (Vandermonde; trivially if $d=2$), and $c^F\ne0$, so it spans their dependencies. As the $x_k$ are real, the first
equality holds at $z=\mathrm i$; this gives~\eqref{eq:pf}, so $w_F=\sum_{k\in F}c^F_ka_k\ne0$ has argument $-\sum_{k\in F}\theta_k$, as
$\prod_{k\in F}\sin\theta_k>0$. So, by Lemma~\ref{lem:B-lemma2-flats}(i),
any $d$ of the $y_k(s)$ are affinely independent; hence $\mathcal H_{P_s}$ is the set of the $\mathcal M^F_s$
(repetitions do not affect $\rho$), and $\rho(P_s)$ is the covering radius of Lemma~\ref{lem:B-lemma2-flats}(iii) with
$\Omega=\ball^d$. The directions of the $w_F$ have largest gap $G$ mod $\pi$ (negation preserves gaps), so
$\rho(P_s)\to\sin(G/2)$, and letting $s\to0$ in $\lambda_d(n)\le\rho(P_s)$ gives the last claim.
\end{proof}

\begin{proof}[Proof of the Construction Theorem]
The first statement is Lemma~\ref{lem:B-moment}. For the second, let $n>d$; then $N=p_d(n)$ is well defined by
Proposition~\ref{prop:B-blowup}(a). Let $b_1,\dots,b_n$ be distinct elements of $\Z_N$, with
representatives $0\le b_k<N$, such that every residue is a sum of $d$ distinct $b_k$. Put $\theta_k=\pi b_k/N+\theta_0$ with
$0<\theta_0<\pi/N$. These are distinct points of $(0,\pi)$, and their sums
$\sum_{k\in F}\theta_k=d\theta_0+(\pi/N)\sum_{k\in F}b_k$ are, mod $\pi$, the $N$ equally spaced directions
$d\theta_0+l\pi/N$. So $G=\pi/N$, and Lemma~\ref{lem:B-moment} gives $\lambda_d(n)\le\sin(\pi/(2N))$.
\end{proof}

\begin{corollary}[Simplices]\label{cor:simplex}
For every $d\ge2$ there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre and satisfy $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence
$\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
\end{corollary}

\begin{proof}
Take $\theta_k=(k-\frac12)\pi/(d+1)$, $k=1,\dots,d+1$, in Lemma~\ref{lem:B-moment}. The sum over the $d$-subset that
omits $l$ is $\bar\theta-\theta_l$, with $\bar\theta=\sum_k\theta_k$, so the $d+1$ sums are spaced $\pi/(d+1)$ apart modulo $\pi$, and
$G=\pi/(d+1)$. Hence $\rho(P_s)\to\sin(\pi/(2(d+1)))<1$, and each spanned hyperplane passes within a distance $\delta(s)\to0$ of the centre,
as $\dist(0,\mathcal M^F_s)\to\dist(0,L_{w_F})=0$ by Lemma~\ref{lem:B-lemma2-flats}(ii) at $x=0$.
For small $s$, $P_s$ does not lie in a hyperplane $H_0$: otherwise every $d$ of its points span $H_0$ (any $d$ of them are affinely independent by Lemma~\ref{lem:B-moment}), so
$\mathcal H_{P_s}=\{H_0\}$ and $\rho(P_s)=1+\dist(0,H_0)\ge1$. So $P_s$ is affinely independent for small $s$, hence for
all $s$, as the invertible linear map $(u,v)\mapsto(u,(s'/s)v)$ of $\R^{d-2}\times\R^2$ sends $y_k(s)$ to $y_k(s')$.
\end{proof}
