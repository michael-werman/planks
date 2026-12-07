# Referee packet: 6_flats

Paper: "Planks through points" (discrete geometry). LaTeX macros: /home/user/planks/paper1/macros.tex (read-only).
Results cited from other parts of the paper are given as statements only; take them as proved.

## Notation and definitions (from the introduction)

Choose $n$ points in the unit ball $\ball^d$. How small can the largest distance from a point of the ball to the
nearest hyperplane through $d$ of them be? This is a plank problem (a \emph{plank} is the closed region between two
parallel hyperplanes) with each plank centred on a hyperplane through $d$ of the points.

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
at distance at least some $\eta=\eta(d,\eps_0)>0$ from the centre. In the second case this uses~(a) for bounded $n$, as
$n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ for $n>d$ (by $\sin x\ge x-x^3/6$, $\binom nd\ge n$ and
$n^d\ge\frac n{n-1}\,d!\binom nd$, with $n\pi^2\le24n^2\le24\binom nd^2$), and~(b) for large $n$, where there are even at least $cn^{d/2}$ such hyperplanes,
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

Clusters on a circle built from additive bases are not always best. For $n=5$ the Construction Theorem gives
$\lambda_2(5)\le\sin(\pi/18)\approx0.1736$, as $p_2(5)=9$ (the sums of two distinct elements of $\{0,1,2,4,7\}$ cover
$\Z_9$, and $p_2(5)\le9$ by~\cite[Theorem~5]{GS}). A tiny cluster of five points not on a circle does better: the set
$10^{-12}\{(0,0),(10^6,0),(686808,111689),(134167,-477248),(619207,-873598)\}$ has covering radius at most $0.1705$,
checked in exact rational arithmetic
(\href{https://github.com/michael-werman/planks/blob/main/certificates/lambda2_five/cert_lambda2_five.py}{\nolinkurl{certificates/lambda2_five/cert_lambda2_five.py}}),
so $\lambda_2(5)\le0.1705$.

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

[lem:B-lemma2-flats]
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
    largest gap of the set of distinct directions of the $w_F$ mod $\pi$ ($G=\pi$ if the $w_F$ are all parallel).
\end{enumerate}
\end{lemma}

[lem:B-moment]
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
$\pi$ (as a set of distinct values; $G=\pi$ if they all agree mod $\pi$), then $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{lemma}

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

[tab:bounds]
\begin{table}[t]
\centering\small
\renewcommand{\arraystretch}{1.25}
\begin{tabular}{@{}llll@{}}
\toprule
Quantity & \begin{tabular}[t]{@{}l@{}}Lower bound\\ (Bang's in parentheses)\end{tabular} & Upper bound & Conjecture\\
\midrule
\multicolumn{4}{@{}l}{\emph{Large $n$} (bounds for $\liminf_n$ and $\limsup_n$)}\\
\addlinespace
$n^2\lambda_2(n)$, $n\to\infty$ & $2\kappa_2\approx2.056$ \ ($2$) & $\frac{9\pi}7\approx4.04$ & $\ge\pi$\\
\addlinespace
$n^d\lambda_d(n)/d!$, $n\to\infty$ & \begin{tabular}[t]{@{}l@{}}$\kappa_d$; $\kappa_2\approx1.028$,\\ $\kappa_d\uparrow\frac{1+\sqrt{577}}{24}\approx1.043$\\ ($1$)\end{tabular} &
  \begin{tabular}[t]{@{}l@{}}$\frac\pi{2\sigma_d\,d!}\le\frac{\pi(d+1)^{d-1}}{2\,d!}$\\ $(\pi+o(1))\,d\log d$\end{tabular} &
  $\ge\frac\pi2$\\
\addlinespace
\begin{tabular}[t]{@{}l@{}}$n^d\rho(P_n)/d!$,\\ near-central $P_n$\end{tabular} & $\frac\pi2$ \ ($1$) & $\frac\pi{2\sigma_d\,d!}$ & ---\\
\midrule
\multicolumn{4}{@{}l}{\emph{Simplices}, $n=d+1$ (unnormalised)}\\
\addlinespace
$\lambda_d(d+1)$ & \begin{tabular}[t]{@{}l@{}}$\frac12$ if $d=2$\\ $\sin\frac\pi8$ if $d=3$\\ $\frac{46/45}{d+1}$ if $d\ge4$\\ ($\frac1{d+1}$)\end{tabular} & $\sin\frac\pi{2(d+1)}$ &
  $=\sin\frac\pi{2(d+1)}$\\
\bottomrule
\end{tabular}
\caption{Hyperplanes: what is proved and conjectured about $\lambda_d(n)$ and $\rho(P)$ in $\ball^d$, for large $n$
(top) and for simplices (bottom). Row~1 is the case $d=2$ of row~2, times $2!$, with $\sigma_2\ge7/18$ (Lemma~\ref{lem:B-seed}); the large-$n$ lower bounds in rows~1 and~2 are
Corollary~\ref{cor:bang-large-n}, with $\kappa_d$ as there, and that in row~3 is the Barrier Theorem~(b); and ``$(\pi+o(1))\,d\log d$'' is as $d\to\infty$. For near-central $P_n$ the lower bound holds for every
sequence, the upper bound for suitable ones.}\label{tab:bounds}
\end{table}

[lem:bang]
\begin{lemma}[Bang's sign argument]\label{lem:bang}
If the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ with $k\ge1$ (not necessarily distinct), with $|u_i|=1$, cover $\ball^d$,
then $\eps\cdot\max_{|v|=1}\sum_i|\ip{u_i}{v}|\ge1$ (the maximum exists by continuity and compactness). In particular, $\eps\ge1/k$.
\end{lemma}

## The part under review

\section{Lower-dimensional flats and other bodies}\label{sec:flats}

For spanned $j$-flats in a compact set $\Omega$ with nonempty interior, the least covering radius over $n$-point sets has a universal order
of magnitude, $n^{-(j+1)/(d-j)}$ for fixed $d$, $j$ and $\Omega$ (Theorem~\ref{thm:flats}). The exponent
comes from counting: there are at most $\binom n{j+1}\le n^{j+1}$ spanned $j$-flats, and the $\rho$-neighbourhood of a
$j$-flat meets $\Omega$ in volume $O(\rho^{d-j})$, so covering $\Omega$ needs $n^{j+1}\rho^{d-j}$ bounded below. Part~(a)
of the theorem makes this precise, and parts~(b) and~(c) give constructions of this order. For $j<d-1$ our constants are
cruder: the limiting flats of Lemma~\ref{lem:B-lemma2-flats} are then indexed by lines in $\R^m$,
$m\ge3$, which have no additive structure like that of angles mod $\pi$, so we use grids of directions instead of
additive bases (Appendix~\ref{app:flats}).

Throughout, $\Omega\subset\R^d$ is compact with nonempty interior and $1\le j\le d-1$. For a finite $P\subset\R^d$,
$\mathcal F_j(P)$ is the set of $j$-flats through $j+1$ affinely independent points of $P$. Let
$\rho_{\Omega,j}(P)=\max_{x\in\Omega}\min_{\Lambda\in\mathcal F_j(P)}\dist(x,\Lambda)$, with $\rho_{\Omega,j}(P)=\infty$ if
$\mathcal F_j(P)$ is empty, and let $\lambda^{(j)}_\Omega(n)=\inf\{\rho_{\Omega,j}(P):P\subset\Omega,\ |P|=n\}$ for
$n\ge j+1$. By definition $\mathcal F_{d-1}(P)=\mathcal H_P$, so $\lambda^{(d-1)}_{\ball^d}(n)=\lambda_d(n)$ for $n\ge d$.
Let $m=d-j+1$, let $|\Omega|$ be the volume of $\Omega$ and $\omega_k$ that of the unit ball of $\R^k$. The upper
bounds depend on $\Omega$ through how far it reaches from a $(j-1)$-flat through an interior point: let
$R_j(\Omega)$ be the infimum of $R_{o,E}(\Omega)=\max_{x\in\Omega}\dist(x,o+E)$ over $o\in\inter\Omega$ and
$(j-1)$-dimensional linear subspaces $E$. Adding a point (possible, as $\Omega$ has nonempty interior) only adds
flats, so $\lambda^{(j)}_\Omega$ is nonincreasing in $n$.

\emph{Rescaling.} For such $o$ and $E$ fix an orthogonal $Q$ with $QE_0=E$, where $E_0=\R^{j-1}\times\{0\}$, and
$r_0>0$ with $o+r_0\ball^d\subseteq\Omega$, and put $\Psi(x)=o+r_0Qx$ and $\Omega'=\Psi^{-1}(\Omega)$, a compact set
containing $\ball^d$. As $\Psi$ is an affine bijection that multiplies distances by $r_0$, it maps $\mathcal F_j(P)$
onto $\mathcal F_j(\Psi(P))$, so $\rho_{\Omega,j}(\Psi(P))=r_0\,\rho_{\Omega',j}(P)$ for finite $P\subset\R^d$; and, as
$\Psi(E_0)=o+E$, $r_0R_{E_0}(\Omega')=R_{o,E}(\Omega)$, with $R_{E_0}$ as in Lemma~\ref{lem:B-lemma2-flats}(iii).

\begin{theorem}\label{thm:flats}
\leavevmode
\begin{enumerate}[label=(\alph*)]
    \item $\binom n{j+1}\rho_{\Omega,j}(P)^{d-j}\ge|\Omega|/(\omega_j\omega_{d-j}(\frac12\operatorname{diam}\Omega)^j)$
    for every $n$-point $P\subset\R^d$, $n\ge j+1$; in particular
    $\lambda^{(j)}_\Omega(n)\ge\bigl(|\Omega|/(\omega_j\omega_{d-j}(\frac12\operatorname{diam}\Omega)^j\binom n{j+1})\bigr)^{1/(d-j)}$.
  \item $\limsup_{n\to\infty}n^{(j+1)/(d-j)}\lambda^{(j)}_\Omega(n)\le U_{d,j}R_j(\Omega)$, where
    $U_{d,j}=\sqrt{d-j}\,\bigl((d-j+1)(j+1)\bigr)^{(j+1)/(d-j)}$.
  \item For hyperplanes ($j=d-1$) and $n>d$,
    \[
      \lambda^{(d-1)}_\Omega(n)\le R_{d-1}(\Omega)\sin\frac\pi{2p_d(n)},\qquad\text{so}\qquad
      \limsup_nn^d\lambda^{(d-1)}_\Omega(n)\le\frac{\pi R_{d-1}(\Omega)}{2\sigma_d}.
    \]
    If $\Omega$ is a convex body of minimal width $W$, then also
    $\lambda^{(d-1)}_\Omega(n)\ge W/(2\binom nd)$, and hence $n^d\lambda^{(d-1)}_\Omega(n)\ge d!\,W/2$; these lower bounds hold for all $n\ge d$.
\end{enumerate}
Hence, for fixed $d$, $j$ and $\Omega$, $\lambda^{(j)}_\Omega(n)=\Theta(n^{-(j+1)/(d-j)})$ as $n\to\infty$.
\end{theorem}

\begin{proof}[Proof of Theorem~\ref{thm:flats}(a)]
Let $\rho=\rho_{\Omega,j}(P)$. If $\rho=\infty$ there is nothing to prove, as $\binom n{j+1}\ge1$; so let $\rho<\infty$, and let $\Lambda$ be a $j$-flat. The orthogonal projection onto $\Lambda$ is
$1$-Lipschitz, so it maps $\Omega$ onto a compact set of diameter at most $\operatorname{diam}\Omega$, whose $j$-volume
is at most $\omega_j(\frac12\operatorname{diam}\Omega)^j$ by the isodiametric inequality. By Fubini's theorem, the closed
$\rho$-neighbourhood of $\Lambda$ meets $\Omega$ in a set of volume at most
$\omega_j(\frac12\operatorname{diam}\Omega)^j\omega_{d-j}\rho^{d-j}$. These neighbourhoods of the at most $\binom n{j+1}$
flats of $\mathcal F_j(P)$ cover $\Omega$, so
$|\Omega|\le\binom n{j+1}\omega_j(\frac12\operatorname{diam}\Omega)^j\omega_{d-j}\rho^{d-j}$.
\end{proof}

\emph{The grid construction.} The upper bounds (b) and (c) combine three ingredients: the rescaling above, which
replaces $\Omega$ by $\Omega'\supseteq\ball^d$; Lemma~\ref{lem:B-lemma2-flats}, which reduces the covering radius of
clusters to the directions of the vectors $w$ below; and a set of directions, from additive bases for (c) and from a grid
for (b). By Lemma~\ref{lem:B-lemma2-flats}(ii) and~(iii), clusters near $E_0$ give limiting flats
$E_0\oplus\R(0,w)$, and their covering radius is governed by how well the lines $\R w\subset\R^m$ approximate every line
of $\R^m$. Appendix~\ref{app:flats} covers the lines of $\R^m$ by $m$ charts; in a chart, the line through $(p,1)$,
$p\in[-1,1]^{m-1}$, is approximated by the line through $(\xi/\nu,1)$, with $\xi/\nu$ on a grid of step $1/\nu$. Each such
$(\xi,\nu)$, cyclically shifted according to the chart, is the vector $w_T$ of a transversal $T$ that takes one point
from each of the $j+1$ groups of the chart's block; $w_T$ is a sum with one term from each group, and base-$M$ digits
make these sums run over the full grid. The construction has $m$ blocks (one per chart) of $j+1$ groups of $M^{m-1}$
points each, so at most $n_M=m(j+1)M^{m-1}$ points (some may coincide), while each chart gets all
$M^{(j+1)(m-1)}$ transversal sums, a grid of step $1/\nu\approx2M^{-(j+1)}$. So $n$ points give angles of order
$n^{-(j+1)/(m-1)}$, the order of (a), as $m-1=d-j$. This gives Proposition~\ref{prop:flats-constr},
$\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\vartheta_M$ with $\vartheta_M=\sqrt{m-1}/(M^{j+1}-1)$, from which (b) follows by choosing $M$.

\begin{proof}[Proof of Theorem~\ref{thm:flats}(b) and the order]
By Proposition~\ref{prop:flats-constr} in Appendix~\ref{app:flats}, $\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\,\vartheta_M$
for $M\ge2$, with $n_M=m(j+1)M^{m-1}$ and $\vartheta_M=\sqrt{m-1}/(M^{j+1}-1)$. For large $n$ let
$M=\lfloor(n/(m(j+1)))^{1/(m-1)}\rfloor\ge2$; then $n_M\le n$, so $\lambda^{(j)}_\Omega(n)\le R_j(\Omega)\vartheta_M$, as
$\lambda^{(j)}_\Omega$ is nonincreasing. Since $\lfloor y\rfloor/y\to1$ as $y\to\infty$, $M\sim(n/(m(j+1)))^{1/(m-1)}$, and as $m-1=d-j$,
$n^{(j+1)/(d-j)}\vartheta_M\to\sqrt{d-j}\,(m(j+1))^{(j+1)/(d-j)}=U_{d,j}$.
With (a) and $\binom n{j+1}\le n^{j+1}/(j+1)!$ this gives $\lambda^{(j)}_\Omega(n)=\Theta(n^{-(j+1)/(d-j)})$.
\end{proof}

For $j=d-1$, Theorem~\ref{thm:flats}(c) is much stronger than Theorem~\ref{thm:flats}(b): $\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$ (the Main Theorem~(b)), whereas
$U_{d,d-1}=(2d)^d$.

\begin{proof}[Proof of Theorem~\ref{thm:flats}(c)]
\emph{Upper bound.} Let $N=p_d(n)$, let $o$, $E$, $r_0$, $\Psi$, $\Omega'$ be as above ($j=d-1$), take the $\theta_k$ of the proof of the
Construction Theorem, whose $d$-sums have largest gap $G=\pi/N$ mod $\pi$, and let $P_s\subset\ball^d\subseteq\Omega'$
be the $n$-point sets of Lemma~\ref{lem:B-moment} for these $\theta_k$. By that lemma and its proof (the base points lie on a moment curve
with distinct $x_k$, so any $d-1$ of them affinely span $\R^{d-2}$), $\mathcal H_{P_s}$ consists of the hyperplanes
$\mathcal M^F_s$ of Lemma~\ref{lem:B-lemma2-flats}(iii) with $j=d-1$, and the directions $-\sum_{k\in F}\theta_k$ of the
$w_F$ have largest gap $\pi/N$ mod $\pi$ (negation preserves gaps). As
$\Psi(P_s)\subset\Omega$, Lemma~\ref{lem:B-lemma2-flats}(iii) for $\Omega'$ gives $\lambda^{(d-1)}_\Omega(n)\le\lim_{s\to0}\rho_{\Omega,d-1}(\Psi(P_s))
=r_0\lim_{s\to0}\rho_{\Omega',d-1}(P_s)\le r_0R_{E_0}(\Omega')\sin\frac\pi{2N}=R_{o,E}(\Omega)\sin\frac\pi{2N}$. Take the
infimum over $o$ and $E$, and use $\sin x\le x$ and $p_d(n)/n^d\to\sigma_d\ge p_d(d+1)/(d+1)^d\ge(d+1)^{1-d}>0$ (Proposition~\ref{prop:B-blowup}(a)
and~(c)).

\emph{Lower bound.} Let $P\subset\Omega$ have $n$ points and $\rho=\rho_{\Omega,d-1}(P)$. If $\rho=\infty$ there is
nothing to prove; so let $\rho<\infty$. Then $\rho>0$, as finitely many hyperplanes cannot cover $\Omega$, and the closed
$\rho$-slabs around the at most $\binom nd$ hyperplanes of $\mathcal H_P$, planks of width $2\rho$, cover $\Omega$.
So by Bang's plank theorem~\cite{Bang50,Bang} $2\rho\binom nd\ge W$. Take the infimum over $P$, and use
$n^d\ge d!\binom nd$.
\end{proof}

\paragraph{The ball.} $R_j(\ball^d)=1$: for $o=0$, $\dist(x,E)\le|x|\le1$; conversely, for any $o$ and $E$ some unit
$x\perp E$ has $\ip xo\le0$, and then, with $\pi$ the orthogonal projection onto $E^\perp\ni x$, $\dist(x,o+E)=|\pi(x-o)|\ge\ip x{\pi(x-o)}=\ip x{x-o}=1-\ip xo\ge1$.

\begin{remark}[Better constants for the ball]\label{rem:flats-lower}
Known bounds for coverings by neighbourhoods of arbitrary flats~\cite{Bang,BL,AKP} improve Theorem~\ref{thm:flats}(a)
for the ball: if the closed $\rho$-neighbourhoods of $k$ $j$-flats cover $\ball^d$, then $k\rho^{d-j}\ge\beta_{d,j}$,
where $\beta_{d,1}=\beta_{d,d-1}=1$ and $\beta_{d,j}=\Gamma(\frac j2)\Gamma(\frac{d-j}2+1)/\Gamma(\frac d2)$ for
$2\le j\le d-2$. For $j=1$ the Gamma expression exceeds $1$, which one line through the centre rules out; for
$j=d-1$, $d\ge4$, it is below Bang's constant $1$. Applied to the closed $\rho_{\ball^d,j}(P)$-neighbourhoods of the at most $\binom n{j+1}$ flats of
$\mathcal F_j(P)$, this gives $\binom n{j+1}\rho_{\ball^d,j}(P)^{d-j}\ge\beta_{d,j}$ for every $n$-point $P$ (there is
nothing to prove if $\rho_{\ball^d,j}(P)=\infty$). So $\binom n{j+1}\lambda^{(j)}_{\ball^d}(n)^{d-j}\ge\beta_{d,j}$ for
all $n\ge j+1$. With $\binom n{j+1}\le n^{j+1}/(j+1)!$ and Theorem~\ref{thm:flats}(b) (with $R_j(\ball^d)=1$) this
gives, for $1\le j\le d-2$,
\begin{equation}\label{eq:flats-bounds}
  ((j+1)!\,\beta_{d,j})^{1/(d-j)}\le\liminf_nn^{\frac{j+1}{d-j}}\lambda^{(j)}_{\ball^d}(n)
  \le\limsup_nn^{\frac{j+1}{d-j}}\lambda^{(j)}_{\ball^d}(n)\le U_{d,j};
\end{equation}
the case $j=d-1$ is that of Table~\ref{tab:bounds}. For $2\le j\le d-2$ the constant of (a) for the ball is
$\omega_d/(\omega_j\omega_{d-j})=\frac jd\,\beta_{d,j}$, so the bound $k\rho^{d-j}\ge\beta_{d,j}$ improves the constant of (a) by the factor $d/j$ (and the liminf constant
in~\eqref{eq:flats-bounds} by $(d/j)^{1/(d-j)}$).

Sources: $j=1$, the ellipsoid (``moreover'') part of \cite[Theorem~3.1]{BL}; $j=d-1$, Bang's bound
(Lemma~\ref{lem:bang}); $2\le j\le d-2$, \cite[Theorem~8.2]{AKP} with all weights $1$ (for $j=2$,
\cite[Corollary~8.3]{AKP}, extending a proof of Moese~\cite{Moese}).
% BL numbering checked in arXiv:0903.4842v1, AKP numbering in arXiv:1404.0871v3 (2026-11-30); journal versions not seen.
% Checked 2026-12-07 in the same versions: BL Thm 3.1 allows cylinders l + B with B any measurable set (so tubes
% around arbitrary lines), and AKP Thm 8.2 (m >= 2) allows cylinders congruent to X x R^m; with X a (d-j)-ball of
% radius rho and unit weights both give exactly k rho^(d-j) >= beta_{d,j}; Cor 8.3 is the case m = 2.
\end{remark}

\begin{remark}[Ellipsoids]\label{rem:ellipsoid}
The \emph{relative width} of a plank in a convex body $C$ is its width divided by the width of $C$ in the normal
direction of the plank. Let $C=\Phi(\ball^d)$ for an invertible affine map $\Phi(y)=x_0+Ay$. Then $\lambda_d(n)$
is also the infimum, over $n$-point sets $P\subset C$, of the least $\eps$ such that the planks of relative width $\eps$
centred on the hyperplanes through the independent $d$-subsets of $P$ cover $C$ (with value $\infty$ if there are no
such hyperplanes). Indeed, $P\mapsto\Phi^{-1}(P)$ is a bijection from the $n$-point subsets of $C$ to those of
$\ball^d$; we show that this least $\eps$ is $\rho(\Phi^{-1}(P))$. Let $H=\{x:\ip ux=h\}$ with
$|u|=1$, and put $u'=A^{\top}u\ne0$. Then $\Phi^{-1}(H)=\{y:\ip{u'}y=h-\ip u{x_0}\}$,
$\dist(\Phi(y),H)=|u'|\dist(y,\Phi^{-1}(H))$, and $C$ has width $2|u'|$ in the direction $u$. So $\Phi$ maps the slab
of half-width $\eps$ around $\Phi^{-1}(H)$ onto the plank of relative width $\eps$ around $H$; and $\Phi$ maps
$\ball^d$ onto $C$ and the hyperplanes through the independent $d$-subsets of $P'\subset\ball^d$ onto those of
$\Phi(P')$, as $\Phi$ is affine and invertible. With equal Euclidean widths instead, the problem in $C$ becomes one in
$\ball^d$ whose slab around a hyperplane with unit normal $e$ has half-width proportional to $|A^{-\top}e|$; this
depends on $e$ unless $C$ is a ball.
\end{remark}


\section{The grid construction for flats}\label{app:flats}

We use the notation of Section~\ref{sec:flats}, where the construction is outlined. A direction
$(x',x_m)\in\R^{m-1}\times\R$ with $x_m>0$ and $|x_h|\le x_m$ for all $h<m$ has the chart coordinate
$x'/x_m\in[-1,1]^{m-1}$. With $\mathcal S$ the cyclic shift of coordinates of $\R^m$, the $m$ charts obtained by
$\mathcal S^i$ cover all directions up to sign.

\begin{lemma}[Chart sumset]\label{lem:chart-sumset}
For integers $j\ge1$, $m\ge2$, $M\ge2$ let $\mathcal G=\{0,\dots,M-1\}^{m-1}$, $\nu=(M^{j+1}-1)/2$ and
$X=\{k-\nu:0\le k<M^{j+1}\}$. In $\R^m=\R^{m-1}\times\R$ let $\mathcal B_0=\{(g-\nu\mathbf 1,\nu):g\in\mathcal G\}$ and
$\mathcal B_l=\{(M^lg,0):g\in\mathcal G\}$ ($1\le l\le j$). Then $\mathcal B_0+\dots+\mathcal B_j=\{(\xi,\nu):\xi\in
X^{m-1}\}$, and each $p\in[-1,1]^{m-1}$ has some $\xi\in X^{m-1}$ with $|p-\xi/\nu|\le\sqrt{m-1}/(2\nu)$.
\end{lemma}

\begin{proof}
For $b_0=(g_0-\nu\mathbf1,\nu)$ and $b_l=(M^lg_l,0)$, $g_l\in\mathcal G$, $\sum_lb_l=(g_0+Mg_1+\dots+M^jg_j-\nu\mathbf1,\nu)$.
By base-$M$ expansion, in each coordinate $g_0+Mg_1+\dots+M^jg_j$ runs exactly over the integers $0\le k<M^{j+1}$,
independently of the other coordinates. As $2\nu=M^{j+1}-1$, $X/\nu$ is the grid of step $1/\nu$ from $-1$ to $1$, so
some $\xi\in X^{m-1}$ has $|p_h-\xi_h/\nu|\le1/(2\nu)$ for all $h$.
\end{proof}

\begin{proposition}\label{prop:flats-constr}
Let $\Omega$, $j$, $m$ and $R_j(\Omega)$ be as in Section~\ref{sec:flats}, let $M\ge2$ be an integer, and put
$n_M=m(j+1)M^{m-1}$ and $\vartheta_M=\sqrt{m-1}/(M^{j+1}-1)$. Then
$\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\,\vartheta_M$.
\end{proposition}

\begin{proof}
\emph{Reduction to the ball.} Fix $o\in\inter\Omega$ and a $(j-1)$-dimensional linear subspace $E$, and let $Q$, $r_0$, $\Psi$ and $\Omega'$ be as
in Section~\ref{sec:flats}. For $0<s\le s_*$, with $s_*$ chosen below, we find sets $P_s\subset\ball^d$ of at most $n_M$ points with
$\limsup_{s\to0}\rho_{\Omega',j}(P_s)\le R_{E_0}(\Omega')\,\vartheta_M$. Then $\Psi(P_s)\subset\Omega$ and
$\limsup_{s\to0}\rho_{\Omega,j}(\Psi(P_s))\le r_0R_{E_0}(\Omega')\,\vartheta_M=R_{o,E}(\Omega)\,\vartheta_M$.

\emph{The points.} Let $t_l=\eta(l,l^2,\dots,l^{j-1})\in\R^{j-1}$ and $c_l=1/\prod_{l'\ne l}(l-l')$ ($0\le l,l'\le j$), with
$\eta>0$ fixed below. The $t_l$ affinely span $\R^{j-1}$ (Vandermonde), and $\sum_lc_l=\sum_lc_lt_l=0$, since
$\sum_lc_lf(l)$ is the $j$-th divided difference of $f$, which vanishes for polynomials of degree below $j$. With
$\mathcal G$, $\nu$, $X$, $\mathcal B_l$ as in Lemma~\ref{lem:chart-sumset}, $P_s$ has $m$ blocks $i=0,\dots,m-1$ (one
per chart) of $j+1$ groups $l=0,\dots,j$; group $l$ of block $i$ is the set of points $\bigl(t_l,s\mathcal S^ib/c_l\bigr)$,
$b\in\mathcal B_l$. Choose $\eta$ with all $|t_l|<1$ (no condition if $j=1$) and then $s_*>0$ so that for
$0<s\le s_*$ all points lie in $\ball^d$; some of them may coincide.

\emph{Transversals.} One point from each group of block $i$, with $b_l\in\mathcal B_l$, gives a transversal $T$, which
plays the role of $F$ in Lemma~\ref{lem:B-lemma2-flats}(iii) (we write $w_T$ for $w_F$), with $a_l=\mathcal S^ib_l/c_l$, so
$w_T=\mathcal S^i\sum_lb_l$. By Lemma~\ref{lem:chart-sumset}, the $w_T$ of block $i$ are exactly the $\mathcal S^i(\xi,\nu)$,
$\xi\in X^{m-1}$. So $w_T\ne0$ ($\nu>0$), and $T$ spans a flat of $\mathcal F_j(P_s)$ (Lemma~\ref{lem:B-lemma2-flats}(i)).

\emph{$\sin\phi_*\le\vartheta_M$.} Let $v\in\Sph^{m-1}$. For some $i$ and some sign, $u=\pm \mathcal S^{-i}v$ has
$|u_h|\le u_m$ for $h<m$ (so $u_m=\max_h|u_h|>0$), and $u$ is a positive multiple of $q=(p,1)$ with $p\in[-1,1]^{m-1}$. Take $\xi$ as in
Lemma~\ref{lem:chart-sumset} and $q'=(\xi/\nu,1)$. As $|q|\ge1$ and $2\nu=M^{j+1}-1$,
$\sin\angle(v,\R \mathcal S^iq')=\sin\angle(q,\R q')=\dist(q,\R q')/|q|\le|q-q'|\le\sqrt{m-1}/(2\nu)=\vartheta_M$, and $\mathcal S^iq'$ is a
positive multiple of one of the $w_T$. As $\sin$ is increasing on $[0,\pi/2]$, this gives $\sin\phi_*\le\vartheta_M$.

\emph{Covering.} The transversal flats form a subfamily of $\mathcal F_j(P_s)$, and enlarging a family does not increase
its covering radius; so by Lemma~\ref{lem:B-lemma2-flats}(iii)
$\limsup_{s\to0}\rho_{\Omega',j}(P_s)\le R_{E_0}(\Omega')\sin\phi_*\le R_{E_0}(\Omega')\,\vartheta_M$. As
$\lambda^{(j)}_\Omega$ is nonincreasing and $|\Psi(P_s)|=|P_s|\ge j+1$ (a transversal is affinely independent),
$\lambda^{(j)}_\Omega(n_M)\le\lambda^{(j)}_\Omega(|P_s|)\le\rho_{\Omega,j}(\Psi(P_s))$ for $0<s\le s_*$; hence
$\lambda^{(j)}_\Omega(n_M)\le\limsup_{s\to0}\rho_{\Omega,j}(\Psi(P_s))\le R_{o,E}(\Omega)\,\vartheta_M$, and we take the
infimum over $o$ and $E$.
\end{proof}