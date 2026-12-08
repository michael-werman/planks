# Referee packet: 2_additive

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

## The part under review

\section{Additive bases}\label{sec:pd}

This section bounds $p_d(n)$ and $\sigma_d$ (mainly from below), using seeds (Section~\ref{sec:intro-upper}), and
proves the Main Theorem~(b).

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

\begin{proof}
(a) If an $n$-subset of $\Z_N$ has every residue as a sum of $d$ distinct elements, then $n\le N\le\binom nd$, as the
map from $d$-subsets to sums is onto. For $N=n$, $\{0,\dots,n-1\}$ works: its sums of $d$ distinct elements are all
integers from $d(d-1)/2$ to $d(d-1)/2+d(n-d)$ (starting from $\{0,\dots,d-1\}$, raise the largest element step by step
to $n-1$, then the second largest to $n-2$, and so on; each step raises the sum by $1$), and there are
$d(n-d)+1\ge n$ of them, as $(d-1)(n-d-1)\ge0$; so they cover every residue mod $n$. Hence the admissible $N$ form a
nonempty finite set, and $p_d(n)$ is well defined.

(b) is proved in Appendix~\ref{app:blowup}.
% Literature search 2026-11-30: no analogous blow-up lemma for restricted bases of Z_N found (Li-Yip, arXiv:2509.24034,
% have a quotient/product construction for unrestricted bases that multiplies sizes); existence of such limits is open
% in neighbouring problems (Guentuerk-Nathanson for integers). Literature search 2026-12-01: the product of
% seeds of the long version (orders add) is Mrose's for integer bases (checked in the GDZ scan, p. 215);
% no statement for Z_N or for distinct summands found (Bajnok's book, Li-Yip, Jia-Shen abstract, arXiv:2601.21423
% Prop. 8 restates Mrose for integers).

(c) A set realising $p_d(m)$ is a seed $(m,p_d(m))$, so by (b),
$\liminf_np_d(n)/n^d\ge\sup_{m>d}p_d(m)/m^d\ge\limsup_np_d(n)/n^d$. Hence the limit exists and equals the supremum, which
is at most $1/d!$ by (a) and $\binom nd\le n^d/d!$.
\end{proof}

\begin{lemma}[A seed in $\Z_{56}$, after Haanp\"a\"a]\label{lem:B-seed}
Every residue of $\Z_{56}$ is a sum of two distinct elements of $\mathcal A_{56}=\{0,1,12,15,22,29,32,43,44,48,50,52\}$.
Hence $p_2(12)\ge56$ and $\sigma_2\ge56/144=7/18$.
\end{lemma}

\begin{proof}
The residues $b$ with $b\in\mathcal A_{56}\setminus\{0\}$ and $b+1$ with $b\in\mathcal A_{56}\setminus\{0,1\}$ are the
sums $0+b$ and $1+b$ ($20$ residues, as $44=0+44=1+43$); the other $36$ residues $r=a+b$ (mod $56$, with $a<b$ in $\mathcal A_{56}$) are listed by $a$, as $b\mapsto r$:
\[\begin{array}{@{}l@{\quad}l@{}}
  12 & 15{\mapsto}27,\ 22{\mapsto}34,\ 29{\mapsto}41,\ 43{\mapsto}55,\ 44{\mapsto}0,\ 48{\mapsto}4,\ 50{\mapsto}6,\ 52{\mapsto}8\\
  15 & 22{\mapsto}37,\ 32{\mapsto}47,\ 43{\mapsto}2,\ 44{\mapsto}3,\ 48{\mapsto}7,\ 50{\mapsto}9,\ 52{\mapsto}11\\
  22 & 32{\mapsto}54,\ 44{\mapsto}10,\ 48{\mapsto}14,\ 52{\mapsto}18\\
  29 & 32{\mapsto}5,\ 44{\mapsto}17,\ 48{\mapsto}21,\ 52{\mapsto}25\\
  32 & 43{\mapsto}19,\ 44{\mapsto}20,\ 48{\mapsto}24,\ 50{\mapsto}26,\ 52{\mapsto}28\\
  43 & 44{\mapsto}31,\ 48{\mapsto}35,\ 52{\mapsto}39\\
  44 & 48{\mapsto}36,\ 50{\mapsto}38,\ 52{\mapsto}40\\
  48 & 50{\mapsto}42\\
  50 & 52{\mapsto}46\\
\end{array}\]
The bound on $\sigma_2$ follows from Proposition~\ref{prop:B-blowup}(c).
\end{proof}

The set $\mathcal A_{56}$ is Haanp\"a\"a's example with $12$ elements~\cite[Table~4]{Haanpaa}, where $p_2(12)=56$ is
shown~\cite[Table~1]{Haanpaa}.
% Checked 2026-12-07: Haanpaa's n'_ss(k) is the largest n such that Z_n has a k-element strict sum cover (sums of two
% distinct elements); Table 1 gives n'_ss(12) = 56 (non-strict: 63), Table 4 lists A_56.

\begin{lemma}[Random seeds]\label{lem:B-random}
Let $d\ge3$ and $0<\delta\le\frac14$, and let $n_0,N$ be positive integers with $\mu:=\binom{n_0}d/N\ge(1+2\delta)\log(2N)$,
$\mu d^2\le\delta(n_0-d+1)$ and $n_0^2\le N$. Then some $n_0$-subset of $\Z_N$ is a seed $(n_0,N)$ (for this $d$).
\end{lemma}

\emph{Idea of the proof.} For random $x_1,\dots,x_{n_0}\in\Z_N$, Suen's
inequality~\cite{Suen,Janson} bounds by $1/(2N)$ the probability that a fixed residue is not a sum of $d$ distinct
$x_i$: the first hypothesis makes the expected number $\mu$ of representations large, and the second keeps overlapping
$d$-sets negligible. The union bound over residues and $n_0^2\le N$ finish the proof; the details are in Appendix~\ref{app:random}.

\begin{proposition}\label{prop:B-random}
$\sigma_d\,d!\ge(1+o(1))/(2d\log d)$ as $d\to\infty$, with $o(1)=O(\log\log d/\log d)$.
\end{proposition}

\begin{proof}
\emph{Step 1 (parameters).} Let $\delta=1/\log d$ (so $\delta\le\frac14$ and $1+2\delta\le\frac32$ for $d\ge55$; the other hypotheses are verified in Step~2 for all sufficiently large $d$), $n_0=\lceil d^3(\log d)^3\rceil$,
and $N\ge1$ the largest integer with $\mu:=\binom{n_0}d/N\ge(1+2\delta)\log(2N)$, the first hypothesis of
Lemma~\ref{lem:B-random}. $N=1$ satisfies it, as $\binom{n_0}d\ge n_0>\frac32\log2$, and every $N$ satisfying it has
$N\le\binom{n_0}d$ (trivially if $N=1$, and as $\log(2N)>1$ otherwise); so a largest $N$ exists, and $N\le n_0^d/d!\le(\frac{en_0}d)^d$.

\emph{Step 2 (bound on $\mu$; the other hypotheses, for large $d$).} By maximality, and as $2N+2\le4N$,
\[
  \mu<(1+2\delta)\bigl(1+\tfrac1N\bigr)\log(2N+2)\le(1+2\delta)\bigl(1+\tfrac1N\bigr)\bigl(\log4+d\log\tfrac{en_0}d\bigr),
\]
where $\log\frac{en_0}d\le1+2\log d+3\log\log d+\log(1+d^{-3}(\log d)^{-3})=2\log d\,\bigl(1+O(\frac{\log\log d}{\log
d})\bigr)$. So $\mu=O(d\log d)$ (using $1+\frac1N\le2$), and as $\frac{n_0}d\ge d^2$ and $n_0^2\mu=O(d^7(\log d)^7)$,
for large $d$ we have $n_0^2\le d^{2d}/\mu\le(\frac{n_0}d)^d/\mu\le\binom{n_0}d/\mu=N$. Hence $1+\frac1N\le1+d^{-6}$, so
$\mu\le(2+o(1))\,d\log d$ with $o(1)=O(\log\log d/\log d)$ (the other factors are closer to $1$), and
$\mu d^2/\delta\le(2+o(1))d^3(\log d)^2\le n_0-d+1$. So Lemma~\ref{lem:B-random} gives a seed $(n_0,N)$.

\emph{Step 3 (bound on $\sigma_d$).} Thus $p_d(n_0)\ge N$; as $n_0>d$, Proposition~\ref{prop:B-blowup}(c) and
$\binom{n_0}d\,d!/n_0^d=\prod_{i<d}(1-i/n_0)\ge1-d^2/(2n_0)$ give
$\sigma_d\,d!\ge N\,d!/n_0^d=\binom{n_0}d\frac{d!}{n_0^d}\big/\mu\ge\bigl(1-\frac{d^2}{2n_0}\bigr)\big/\mu\ge(1+o(1))/(2d\log d)$,
with the same $o(1)$, as $1-\frac{d^2}{2n_0}$ is closer to $1$.
\end{proof}



\begin{remark}[Origin of the factor $2$]
The factor $2$ in Proposition~\ref{prop:B-random} gives $\pi$ in place of $\frac\pi2$ in the Main Theorem~(b). Heuristically, within the method of
Lemma~\ref{lem:B-random}: as $\mu\gtrsim\log N\approx d\log(n_0/d)$,
the second hypothesis of Lemma~\ref{lem:B-random} forces $n_0\ge d^{3+o(1)}$, so $\mu\gtrsim(2+o(1))d\log d$, while
$\sigma_d\,d!\gtrsim\binom{n_0}d\frac{d!}{n_0^d}/\mu\approx e^{-d^2/(2n_0)}/\mu$. Removing it by this method would need
$n_0=d^{2+o(1)}$ with $n_0/d^2\to\infty$, so that $\mu\approx d\log d$ while $e^{-d^2/(2n_0)}\to1$, and a sharper
concentration argument.
\end{remark}

\begin{proof}[Proof of the Main Theorem~(b)]
By the Construction Theorem and $\sin x\le x$, we have $n^d\lambda_d(n)\le\pi n^d/(2p_d(n))$ for $n>d$. By
Proposition~\ref{prop:B-blowup}(c) and~(a), $\sigma_d\ge p_d(d+1)/(d+1)^d=(d+1)^{1-d}>0$ (as $d+1\le p_d(d+1)\le\binom{d+1}d=d+1$) and $n^d/p_d(n)\to1/\sigma_d$, so
$\limsup_nn^d\lambda_d(n)\le\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$. For $d=2$, Lemma~\ref{lem:B-seed} gives
$\sigma_2\ge7/18$, so $\pi/(2\sigma_2)\le9\pi/7$. Finally, Proposition~\ref{prop:B-random} gives, as $1/(1+o(1))=1+o(1)$,
$1/\sigma_d\le(2+o(1))\,d!\,d\log d$, so $\pi/(2\sigma_d)\le(\pi+o(1))\,d!\,d\log d$ as $d\to\infty$.
\end{proof}

\section{Proof of Proposition~\ref{prop:B-blowup}(b)}\label{app:blowup}

\emph{Idea of the proof.} Each seed element $l_j$ is replaced by an arithmetic progression of length about $\nu$ in $\Z_M$, where
$M=a_1\cdots a_d\approx\nu^d$, whose generator is $\equiv j^{k-1}\pmod{a_k}$ for each $k$. For each of the chosen
$d$-sets $J_r$ of seed indices (one per residue $r$), these generators form a Vandermonde system that is invertible
mod $M$, so a box of side about $\nu$ maps onto $\Z_M$. The last step is the following lemma.

\begin{lemma}\label{lem:box-cosets}
Let $M\ge1$, let $\chi:\Z^d\to\Z_M$ be a surjective homomorphism, and let $\Theta$ be an integral $d\times d$ matrix with
$\det\Theta\ne0$ and $\Theta\Z^d\subseteq\ker\chi$. Let $T_k$ be the $\ell^1$-norm of row $k$ of $\Theta$, let $T$ be an
integer with $T\ge1+\max_kT_k$, and let $B_T=\{0,\dots,T-1\}^d$. Then $\chi(B_T)=\Z_M$.
\end{lemma}

\begin{proof}
Let $T^-_k$ be the sum of the negative entries of row $k$ of $\Theta$. As $\det\Theta\ne0$, a coset $z_0+\Theta\Z^d$
($z_0\in\Z^d$) contains $z=z_0-\Theta\lfloor\Theta^{-1}z_0\rfloor=\Theta v$ with
$v=\Theta^{-1}z_0-\lfloor\Theta^{-1}z_0\rfloor\in[0,1)^d$, and each $z_k=\sum_s\Theta_{ks}v_s$ is an integer (as
$z\in z_0+\Theta\Z^d\subseteq\Z^d$) in $[T^-_k,T^-_k+T_k]$. So, with $b=(T^-_1,\dots,T^-_d)$
and as $T-1\ge T_k$ for every $k$, the box $b+B_T$ meets every coset of $\Theta\Z^d$, hence of $\ker\chi$. So
$\chi(b+B_T)=\chi(\Z^d)=\Z_M$ and, translating, $\chi(B_T)=\Z_M$.
\end{proof}

\begin{proof}[Proof of Proposition~\ref{prop:B-blowup}(b)]
\emph{Set-up.} For each $r\in\Z_{N_0}$ fix a $d$-subset $J_r\subset\{1,\dots,n_0\}$ with $\sum_{j\in J_r}l_j=r$, and let
$\mathcal J=\{J_r\}$. Put $t_j=j$ and $u_j=(1,t_j,\dots,t_j^{d-1})$ ($1\le j\le n_0$), and for
$J=\{j_1<\dots<j_d\}$ let $V_J$ be the $d\times d$ matrix with columns $u_{j_1},\dots,u_{j_d}$, that is, $(V_J)_{ks}=t_{j_s}^{k-1}$;
let $D_J=\abs{\det V_J}$, a positive integer (a Vandermonde determinant in distinct integers), and
$W_0=\lcm(N_0,(d-1)!,D_J:J\in\mathcal J)$. The seed, the sets $J_r$, $W_0$ and $C_0$ below are fixed; only $\nu$ varies.

\emph{Moduli.} For $\nu\ge1$ with $\nu\equiv1\pmod{W_0}$ put $a_k=\nu+(k-1)W_0$ ($1\le k\le d$) and $M=a_1\cdots a_d$. Each
$a_k$ is $\equiv1\pmod{W_0}$, so it is coprime to $W_0$ and hence to $N_0$ and to every $D_J$. A prime dividing $a_i$ and
$a_j$, $i<j$, divides $(j-i)W_0$ but not $W_0$, so it divides $j-i\le d-1$ and hence $(d-1)!$, which divides $W_0$: a
contradiction. So the $a_k$ are pairwise coprime, and $\gcd(M,N_0)=1$.

\emph{The homomorphisms $\chi_J$.} By the Chinese remainder theorem, $\Z_M\cong\prod_k\Z_{a_k}$; let $g_j\in\Z_M$ satisfy
$g_j\equiv(u_j)_k\pmod{a_k}$ for every $k$, and for $J\in\mathcal J$ let $\chi_J:\Z^d\to\Z_M$, $\chi_J(z)=\sum_sz_sg_{j_s}$,
whose $k$-th component is $(V_Jz)_k\bmod a_k$. As $\det V_J$ is invertible mod $M$, for any $y\in\Z^d$ every integer vector
$z\equiv(\det V_J)^{-1}\adj(V_J)\,y\pmod M$, with $(\det V_J)^{-1}$ an integer inverse mod $M$, has $V_Jz\equiv y\pmod M$. Taking
$y=(w,\dots,w)$ for an integer $w$ gives $\chi_J(z)\equiv w\pmod{a_k}$ for every $k$, so $\chi_J(z)=w$ in $\Z_M$, and $\chi_J$ is onto.

\emph{A sublattice of the kernel.} With $\Upsilon=\operatorname{diag}(0,\dots,d-1)$ and $a=(a_1,\dots,a_d)$ we have
$\operatorname{diag}(a)=\nu I+W_0\Upsilon$, and $\Theta_J=V_J^{-1}\operatorname{diag}(a)V_J=\nu I+W_0V_J^{-1}\Upsilon V_J$ is
integral, as $V_J^{-1}=\adj(V_J)/\det V_J$ and $D_J\mid W_0$. Coordinate $k$ of $V_J\Theta_Jz=\operatorname{diag}(a)V_Jz$
is $\equiv0\pmod{a_k}$, so $\Theta_J\Z^d\subseteq\ker\chi_J$.

\emph{A box meets every coset.} Let $T_{J,k}$ be the $\ell^1$-norm of row $k$ of $\Theta_J$, $T=1+\max_{J,k}T_{J,k}$
and $B_T=\{0,\dots,T-1\}^d$. For $J\in\mathcal J$, $\chi_J$ is onto, $\Theta_J$ is integral with $\det\Theta_J=M\ne0$
and $\Theta_J\Z^d\subseteq\ker\chi_J$, and $T\ge1+\max_kT_{J,k}$; so Lemma~\ref{lem:box-cosets} (with $\chi=\chi_J$ and
$\Theta=\Theta_J$) gives $\chi_J(B_T)=\Z_M$; that is, with $X_j=\{i\,g_j:0\le i<T\}\subset\Z_M$, $X_{j_1}+\dots+X_{j_d}=\Z_M$ for every
$J\in\mathcal J$. Also $T\le\nu+C_0$ with $C_0=1+W_0\max_{J,k}\sum_s\abs{(V_J^{-1}\Upsilon V_J)_{ks}}$ independent of $\nu$.

\emph{Lift.} As $\gcd(N_0,M)=1$, $\Z_{N_0}\times\Z_M\cong\Z_{N_0M}$. Let $S=\{(l_j,x):1\le j\le n_0,\ x\in X_j\}$, so
$\abs S\le n_0T$. Given $(r,w)$, write $w=x_1+\dots+x_d$ with $x_s\in X_{j_s}$, where $J_r=\{j_1<\dots<j_d\}$; then
$(r,w)=\sum_s(l_{j_s},x_s)$, and the summands are distinct because their first coordinates are. Adding elements keeps
this property, so $p_d(n)\ge N_0M\ge N_0\nu^d$ whenever $n\ge d+1$ and $n_0(\nu+C_0)\le n\le N_0M$. For
$n\ge\max\{d+1,n_0(1+C_0)\}$ take the largest $\nu\equiv1\pmod{W_0}$ with $n_0(\nu+C_0)\le n$; then $\nu\ge1$ and
$\nu\ge n/n_0-C_0-W_0$, and $p_d(n)\ge N_0M\ge N_0\nu^d$ (by the above if $n\le N_0M$, and as $p_d(n)\ge n$ by
Proposition~\ref{prop:B-blowup}(a) otherwise). So $p_d(n)/n^d\ge N_0(1/n_0-(C_0+W_0)/n)^d$ for $n\ge n_0(C_0+W_0)$
(which implies $n\ge\max\{d+1,n_0(1+C_0)\}$, as $C_0,W_0\ge1$ and $n_0\ge d\ge1$), and
$\liminf p_d(n)/n^d\ge N_0/n_0^d$.
\end{proof}



\section{Proof of Lemma~\ref{lem:B-random}}\label{app:random}

We use Suen's inequality~\cite{Suen} in Janson's form~\cite[Theorem~2]{Janson}: if events $A_i$ have a dependency
graph $\Gamma$ (for disjoint index sets $I,I'$ with no edge of $\Gamma$ between them, the families $(A_i)_{i\in I}$ and
$(A_{i'})_{i'\in I'}$ are independent), then $\Pr(\text{no }A_i)\le\exp(-\mu+\bar\Delta e^{2\bar\delta})$, where
$\mu=\sum_i\Pr(A_i)$, $\bar\Delta$ is the sum of $\Pr(A_i\cap A_{i'})$ over the edges $\{i,i'\}$ of $\Gamma$ (unordered
pairs, as in~\cite{Janson}), and $\bar\delta=\max_i\sum_{i'\sim i}\Pr(A_{i'})$.

\begin{proof}[Proof of Lemma~\ref{lem:B-random}]
Let $x_1,\dots,x_{n_0}$ be independent and uniform in $\Z_N$, fix $b\in\Z_N$, and for each $d$-subset
$J\subseteq\{1,\dots,n_0\}$ let $A_J$ be the event $\sum_{i\in J}x_i=b$. Then $\Pr(A_J)=1/N$, so Janson's $\mu$ is the
$\mu=\binom{n_0}d/N$ of the lemma, and for $J\ne J'$, conditioning on $(x_j)_{j\ne i}$ for some $i\in J\setminus J'$
gives $\Pr(A_J\cap A_{J'})=1/N^2$. Join $J\ne J'$ by an edge if $J\cap J'\ne\emptyset$. If two disjoint families of
$d$-sets have no edge between them, the unions of their members are disjoint, so the two families of events are
independent: this is a dependency graph. We have $n_0\ge2d$ (so that $d/(n_0-d+1)\le1$ below and Bernoulli's
inequality applies), since $\mu\ge(1+2\delta)\log(2N)\ge\log2$ (as $N\ge1$) and hence $n_0-d+1\ge\mu d^2/\delta\ge4\log2\cdot d^2\ge d+1$. Each $J$ meets
$\binom{n_0}d-\binom{n_0-d}d-1\le\binom{n_0}d d^2/(n_0-d+1)$ other $d$-sets, since
$\binom{n_0-d}d/\binom{n_0}d=\prod_{i<d}\frac{n_0-d-i}{n_0-i}\ge\bigl(1-\frac d{n_0-d+1}\bigr)^d\ge1-\frac{d^2}{n_0-d+1}$.
Hence $\bar\delta\le\mu d^2/(n_0-d+1)\le\delta$ and
$\bar\Delta\le\frac12\binom{n_0}d\cdot\binom{n_0}d\frac{d^2}{n_0-d+1}\cdot\frac1{N^2}\le\frac{\delta\mu}2$. Suen's
inequality gives
$\Pr(\text{no }A_J)\le\exp(-\mu+\bar\Delta e^{2\bar\delta})\le\exp(-\mu(1-\frac\delta2e^{2\delta}))\le\exp(-\log(2N))=\frac1{2N}$,
since $e^{2\delta}\le e^{1/2}<1.65$ gives
$(1+2\delta)(1-\frac\delta2e^{2\delta})\ge(1+2\delta)(1-0.825\delta)=1+1.175\delta-1.65\delta^2\ge1$ (in particular $1-\frac\delta2e^{2\delta}>0$). By the union
bound over $b$, some residue is not a sum of $x_i$ over $d$ distinct indices with probability at most $\frac12$, while
$\Pr(x_i=x_j\text{ for some }i<j)\le\binom{n_0}2/N<\frac12$. So some outcome has distinct $x_i$ whose sums of $d$
distinct elements cover $\Z_N$.
\end{proof}