# Referee packet: 3_lower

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

[sec:simplices] (section heading) \section{Simplices}\label{sec:simplices}

[sec:comp] (section heading) \subsection{Computations}\label{sec:comp}

[sec:intro-results] (section heading) \subsection{Pencils, two conjectures, and results}\label{sec:intro-results}

[cor:simplex]
\begin{corollary}[Simplices]\label{cor:simplex}
For every $d\ge2$ there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre and satisfy $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence
$\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
\end{corollary}

[conj:simplex]
\begin{conjecture}\label{conj:simplex}
For every $d\ge2$, $\lambda_d(d+1)=\sin(\pi/(2(d+1)))$.
\end{conjecture}

[conj:asymp]
\begin{conjecture}\label{conj:asymp}
For every $d\ge2$, $\liminf_{n\to\infty}n^d\lambda_d(n)\ge\frac\pi2\,d!$.
\end{conjecture}

## The part under review

\section{Lower bounds}\label{sec:lower}

This section proves lower bounds for all $n>d$, simplices included; Section~\ref{sec:simplices} treats simplices
in more detail. Bang's sign argument (Lemma~\ref{lem:bang}) gives a unit vector $v$ such that, when $K\eps$ is close
to $1$, the normals of the spanned hyperplanes are, in total, nearly parallel to $v$: their tilts, summed over $d$-subsets, are at most $K-1/\eps$
(Lemma~\ref{lem:tilt}). We then compare two second moments (Section~\ref{sec:alld}). As the spanned hyperplanes pass
through the points and are nearly orthogonal to $v$, the heights $t_p=\ip pv$ of the points and the levels of the
hyperplanes stay close to the mean height (Lemma~\ref{lem:incidences}). But Bang's bound, applied to balls in the
parts of $\ball^d$ below and above that level, needs many hyperplanes that are tilted or whose levels are far from it
(Lemma~\ref{lem:two-caps}). Comparing the two (Lemma~\ref{lem:second-moment}) gives $\frac1{45}$ for all $d$ and $n$
(Proposition~\ref{prop:alld}) and, as $n\to\infty$, the constant $\kappa_d$ of Corollary~\ref{cor:bang-large-n}.
Section~\ref{sec:barrier} treats near-central configurations.

\subsection{Bang's sign argument and the tilt budget}\label{sec:bang}

\begin{lemma}[Bang's sign argument]\label{lem:bang}
If the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ with $k\ge1$ (not necessarily distinct), with $|u_i|=1$, cover $\ball^d$,
then $\eps\cdot\max_{|v|=1}\sum_i|\ip{u_i}{v}|\ge1$ (the maximum exists by continuity and compactness). In particular, $\eps\ge1/k$.
\end{lemma}

\begin{proof}
This is Bang's argument \cite{Bang}. Let $\eps'>\eps$. Bang's weighted sign lemma with all weights equal to $\eps'$
(\cite[Lemma~2.5]{Verreault}, numbered as in arXiv:2203.05540v2) gives signs $\xi_i=\pm1$ such that
% Verreault, arXiv:2203.05540v2 (final version, 22 Oct 2025), Lemma 2.5 = Bang's lemma (signs eps_i with x = sum eps_j w_j u_j
% satisfying |<x,u_i>-m_i| >= w_i); checked 2026-11-30. In v1 it is Lemma 2.6. Published numbering not seen (403).
$x=\eps'\sum_i\xi_iu_i$ satisfies $\dist(x,H_l)=|\ip x{u_l}-m_l|\ge\eps'>\eps$ for every $l$. (To see this, choose $\xi\in\{\pm1\}^k$ maximising
$f(\xi)=|x|^2-2\eps'\sum_i\xi_im_i$, where $x=x(\xi)=\eps'\sum_i\xi_iu_i$; flipping $\xi_l$ changes $f$ by $4\eps'\xi_l(m_l-\ip x{u_l})+4\eps'^2\le0$, so
$\xi_l(\ip x{u_l}-m_l)\ge\eps'$.) So $x$ lies in no closed
$\eps$-slab, and $|x|>1$. With $y=x/|x|$,
\[
1<|x|=\eps'\sum_i\xi_i\ip{u_i}{y}\le\eps'\max_{|v|=1}\sum_i|\ip{u_i}{v}|.
\]
Let $\eps'\downarrow\eps$. The last claim holds as $\sum_i|\ip{u_i}v|\le k$.
\end{proof}

From now on, up to the end of Section~\ref{sec:alld}, $d\ge2$ and $P\subset\ball^d$ is an $n$-point set with
$\eps=\rho(P)<\infty$; $F$ ranges over the $d$-subsets of $P$, and $H(F)$ is the hyperplane of an independent $F$. For
$H\in\mathcal H_P$ write $H=\{\ip x{u_H}=m_H\}$ with $|u_H|=1$.

\begin{lemma}[Tilt budget]\label{lem:tilt}
For $P$ and $\eps$ as above, $\eps>0$, and there is a unit vector $v$ with $\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\ge1/\eps$. For any unit vector $v$,
orient each $H$, replacing $(u_H,m_H)$ by $(-u_H,-m_H)$ if needed, so that $\cos\psi_H:=\ip{u_H}v\ge0$ (either orientation if $\ip{u_H}v=0$) with $\psi_H\in[0,\pi/2]$, call $\gamma_H=1-\cos\psi_H\in[0,1]$
the \emph{tilt} of $H$, and put $\gamma_F=\gamma_{H(F)}$ if $F$ is independent and $\gamma_F=1$ if $F$ is dependent.
If $v$ has the property above, then
\begin{equation}\label{eq:tilt}
\sum_F\gamma_F\le K-\frac1\eps .
\end{equation}
The vector $-v$ has the same property, with the
same $\psi_H$, $\gamma_H$ and $\gamma_F$ (take $-u_H$, $-m_H$ in place of $u_H$, $m_H$).
\end{lemma}

\begin{proof}
As $\eps<\infty$, the list of the hyperplanes $H(F)$, $F$ independent, with repetition, is nonempty. Every
$x\in\ball^d$ is within $\eps$ of some $H\in\mathcal H_P$, so the closed $\eps$-slabs around these hyperplanes cover
$\ball^d$, and Lemma~\ref{lem:bang} gives $\eps\cdot\max_{|v|=1}\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\ge1$. Hence
$\eps>0$, as $\eps\ge0$, and every maximising $v$ satisfies $\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\ge1/\eps$. Now let
$v$ be any unit vector with this property. After the orientation, $\cos\psi_H=|\ip{u_H}v|$; so, as there are $K$ sets
$F$ and $\gamma_F=1$ for dependent $F$, $\sum_F\gamma_F=K-\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\le K-1/\eps$.
The last claim holds as $|\ip u{-v}|=|\ip uv|$.
\end{proof}

Up to the end of Section~\ref{sec:alld}, also fix $v$ as in Lemma~\ref{lem:tilt}, and orient the hyperplanes with respect to $v$ as there
(Lemma~\ref{lem:two-caps} below holds for every unit vector $v$ with this orientation);
the \emph{height} of $x$ is $t(x)=\ip{x}{v}$, and $t_p=t(p)$ for $p\in P$.

\subsection{Two second moments}\label{sec:alld}

Let $m_0$ be the mean of the heights $t_p$. For $H\in\mathcal H_P$ put $s_H=\sin\psi_H$ and
$\tau_H=m_H\cos\psi_H$ (the \emph{level} of $H$: the height of its point nearest the centre), and
$\delta_H=m_0-\tau_H$. For a $d$-subset $F$ put $(s_F,\tau_F)=(s_{H(F)},\tau_{H(F)})$ if $F$ is independent and
$(s_F,\tau_F)=(1,0)$ if $F$ is dependent, and $\delta_F=m_0-\tau_F$. Below, $\sum_F$ runs over all
$K$ $d$-subsets, dependent ones included.

\emph{Localisation.} Let $H\in\mathcal H_P$. If $y\in\ball^d$ and $\dist(y,H)\le\eps$, then
$|t(y)-\tau_H|\le s_H+\eps$; and $|t_p-\tau_F|\le s_F$ for every $d$-subset $F$ and $p\in F$. Indeed, write $u=u_H$,
$a=\cos\psi_H$ and $c_H=m_Hu$, and let $y'=y-(\ip yu-m_H)u\in H$. Then $y'-c_H\perp u$ and
$|y'-c_H|^2=|y|^2-\ip yu^2\le1$, and $|v-au|^2=1-a^2=s_H^2$; so, as $t(c_H)=\tau_H$,
$|t(y')-\tau_H|=|\ip{y'-c_H}{v}|=|\ip{y'-c_H}{v-au}|\le s_H$. Also $|t(y)-t(y')|=a|\ip yu-m_H|\le\eps$. For
independent $F$ and $p\in F$, take $H=H(F)$ and $y=p=y'$; for dependent $F$, $|t_p|\le1$.

\begin{lemma}[Two balls]\label{lem:two-caps}
If $\eps<1$, then $\sum_{H\in\mathcal H_P}(s_H^2+\delta_H^2)>\frac1{6\eps}\bigl(1-\eps^2-2\eps^3\bigr)$.
\end{lemma}

\begin{proof}
Put $L_H=s_H+\delta_H$ and $U_H=s_H-\delta_H$. We show:
for every $j\ge1$ with $(2j-1)\eps<1+m_0$, at least $j$ hyperplanes $H\in\mathcal H_P$ have
$L_H\ge1+m_0-(2j-1)\eps$. Let $0<w<1+m_0-(2j-1)\eps$ (such $w$ exist), let $N_w$ be the number of $H$ with
$L_H\ge w$, and put $R=\frac12(1+m_0-w-\eps)$; then $R>(j-1)\eps$ by the choice of $w$, and $R<1$ as $m_0\le1$ and $w,\eps>0$. The ball
$Q=\{x:|x+(1-R)v|\le R\}$ lies in $\ball^d$, and $t(x)\le2R-1=m_0-w-\eps$ for $x\in Q$. If $y\in Q$ is within $\eps$ of
some $H$ with $L_H<w$, then, by localisation, $t(y)\ge\tau_H-s_H-\eps=m_0-L_H-\eps>m_0-w-\eps$, which is impossible.
So the closed $\eps$-slabs around the $N_w$ hyperplanes with $L_H\ge w$ cover $Q$. The map $x\mapsto(x+(1-R)v)/R$
takes $Q$ onto $\ball^d$ and these slabs to slabs of half-width $\eps/R$ (so $N_w\ge1$, as $Q\ne\emptyset$), and Lemma~\ref{lem:bang} gives
$N_w\ge R/\eps>j-1$, that is, $N_w\ge j$. As this holds for every such $w$ and $\mathcal H_P$ is finite, the claim
follows. Replacing $v$ by $-v$ (Lemma~\ref{lem:tilt}) negates the heights, $m_0$, the $\tau_H$ and the $\delta_H$, and
so swaps $L_H$ and $U_H$: for every $j\ge1$ with $(2j-1)\eps<1-m_0$, at least $j$ hyperplanes have
$U_H\ge1-m_0-(2j-1)\eps$.

Let $\Phi(\alpha)=\sum_{j\ge1}\bigl((\alpha-(2j-1)\eps)_+\bigr)^2$ for $\alpha\ge0$, where $x_+=\max\{x,0\}$ and
$x_+^2=(x_+)^2$. If the $L_H$ are listed in decreasing order, the claim shows that the $j$th exists and is at least
$1+m_0-(2j-1)\eps>0$ for every $j\ge1$ with $(2j-1)\eps<1+m_0$, so $\sum_H(L_H)_+^2\ge\Phi(1+m_0)$; likewise
$\sum_H(U_H)_+^2\ge\Phi(1-m_0)$. As $|m_0|\le1$ and $\Phi$ is convex, $\Phi(1+m_0)+\Phi(1-m_0)\ge2\Phi(1)$. As
$s_H\ge0$, $(L_H)_+^2+(U_H)_+^2\le(s_H+|\delta_H|)^2+(s_H-|\delta_H|)^2=2(s_H^2+\delta_H^2)$. Hence
$\sum_H(s_H^2+\delta_H^2)\ge\Phi(1)$. Let $J$ be the largest $j$ with $(2j-1)\eps<1$; then $J\ge1$ and
$1-\eps\le2J\eps<1+\eps$, and $\Phi(1)=\sum_{j\le J}(1-b_j)^2$ with $b_j=(2j-1)\eps$. As
$\int_{b_j-\eps}^{b_j+\eps}(1-x)^2\,dx=2\eps(1-b_j)^2+\frac23\eps^3$ and these intervals tile
$[0,2J\eps]\supseteq[0,1-\eps]$,
\[
\tfrac13(1-\eps^3)=\int_0^{1-\eps}(1-x)^2\,dx\le2\eps\,\Phi(1)+\tfrac23J\eps^3<2\eps\,\Phi(1)+\tfrac13(1+\eps)\eps^2,
\]
so $\Phi(1)>\frac1{6\eps}(1-\eps^2-2\eps^3)$.
\end{proof}

\begin{lemma}[Incidences]\label{lem:incidences}
Let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then $\sum_F\delta_F^2\le(1+\theta_{n,d})\sum_Fs_F^2$.
\end{lemma}

\begin{proof}
Put $X_p=t_p-m_0$, so $\sum_pX_p=0$, and for each $F$ let $A_F=\frac1d\sum_{p\in F}X_p^2$ and
$\bar X_F=\frac1d\sum_{p\in F}X_p$. As $t_p-\tau_F=X_p+\delta_F$, localisation gives
\[
s_F^2\ge\frac1d\sum_{p\in F}(X_p+\delta_F)^2=A_F+2\delta_F\bar X_F+\delta_F^2 .
\]
Let $q=\frac{n-d}{d(n-1)}\in(0,1)$. As $2\delta_F\bar X_F\ge-q\delta_F^2-\bar X_F^2/q$, this gives
$(1-q)\delta_F^2\le s_F^2-A_F+\bar X_F^2/q$. Each point lies in $\binom{n-1}{d-1}$ sets $F$ and each pair of points in
$\binom{n-2}{d-2}$; as $\sum_{p\ne p'}X_pX_{p'}=-\sum_pX_p^2$ and
$\binom{n-1}{d-1}-\binom{n-2}{d-2}=\binom{n-2}{d-1}=\frac{n-d}{n-1}\binom{n-1}{d-1}$,
\[
\sum_F\bar X_F^2=\frac1{d^2}\binom{n-2}{d-1}\sum_pX_p^2=\frac qd\binom{n-1}{d-1}\sum_pX_p^2=q\sum_FA_F .
\]
Summing over $F$ gives $(1-q)\sum_F\delta_F^2\le\sum_Fs_F^2$, and $\frac1{1-q}=\frac{d(n-1)}{n(d-1)}=1+\theta_{n,d}$.
\end{proof}

\begin{lemma}[Second moments]\label{lem:second-moment}
With $P$ and $\eps$ as above, let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then
\begin{equation}\label{eq:second-moment}
K\eps-\frac1{K\eps}>\frac{1-\eps^2-2\eps^3}{6(2+\theta_{n,d})}.
\end{equation}
\end{lemma}

\begin{proof}
If $\eps\ge1$, the left side is nonnegative (as $K\ge1$) and the right side is negative; so let $\eps<1$.

\emph{Tilts.} For every $F$, $s_F^2=2\gamma_F-\gamma_F^2$ (for independent $F$, as
$\sin^2\psi=(1-\cos\psi)(1+\cos\psi)$; for dependent $F$, as $\gamma_F=1$). Let $\bar\gamma=\frac1K\sum_F\gamma_F$ and
$z=1-\frac1{K\eps}$; then $0\le\bar\gamma\le z<1$, as $\gamma_F\ge0$ and by~\eqref{eq:tilt}. By Cauchy--Schwarz,
$\sum_F\gamma_F^2\ge K\bar\gamma^2$, and $y\mapsto2y-y^2$ is increasing on $[0,1]$, so
\begin{equation}\label{eq:sm-tilt}
\textstyle\sum_Fs_F^2\le K(2\bar\gamma-\bar\gamma^2)\le K(2z-z^2)=K\Bigl(1-\frac1{(K\eps)^2}\Bigr)=\frac1\eps\Bigl(K\eps-\frac1{K\eps}\Bigr).
\end{equation}

\emph{Conclusion.} For each $H\in\mathcal H_P$ choose an independent $F_H$ with $H(F_H)=H$; distinct hyperplanes get
distinct sets, and $(s_H,\delta_H)=(s_{F_H},\delta_{F_H})$. So, by Lemmas~\ref{lem:two-caps}
and~\ref{lem:incidences} and~\eqref{eq:sm-tilt},
\[
\frac{1-\eps^2-2\eps^3}{6\eps}<\sum_H(s_H^2+\delta_H^2)\le\sum_F(s_F^2+\delta_F^2)\le(2+\theta_{n,d})\sum_Fs_F^2
\le\frac{2+\theta_{n,d}}\eps\Bigl(K\eps-\frac1{K\eps}\Bigr),
\]
which is~\eqref{eq:second-moment}.
\end{proof}

\begin{proposition}\label{prop:alld}
For all $n>d\ge2$, $\binom nd\lambda_d(n)\ge1+\frac1{45}$. Hence, as $n^d\ge d!\binom nd$,
$n^d\lambda_d(n)\ge\frac{46}{45}\,d!$.
\end{proposition}

\begin{proof}
Let $P\subset\ball^d$ be an $n$-point set with $\eps=\rho(P)<\infty$ (otherwise there is nothing to prove); then
$\eps>0$ by Lemma~\ref{lem:tilt}. Suppose that $K\eps<\frac{46}{45}$. As $K=\binom nd\ge d+1\ge3$, $\eps<r:=\frac{46}{135}$;
and $\theta_{n,d}=\frac{n-d}{n(d-1)}<\frac1{d-1}\le1$, so $6(2+\theta_{n,d})<18$. As $x\mapsto x-1/x$ is increasing and $1-x^2-2x^3$ is decreasing
for $x>0$, and $1-r^2-2r^3=\frac{1980043}{2460375}>0$, Lemma~\ref{lem:second-moment} gives
\[
\frac{91}{2070}=\frac{46}{45}-\frac{45}{46}>K\eps-\frac1{K\eps}>\frac{1-\eps^2-2\eps^3}{6(2+\theta_{n,d})}
>\frac{1-r^2-2r^3}{18}=\frac{1980043}{44286750},
\]
which is false, as $91\cdot44286750<1980043\cdot2070$. So $K\eps\ge\frac{46}{45}$, and taking the infimum over $P$
gives the claim. The arithmetic is confirmed exactly by \nolinkurl{check_one_case.py} in
\href{https://github.com/michael-werman/planks/tree/d9f6e6a851f15e8d1b1f4f505f05de591cb8cbef/certificates/second_moment}{\nolinkurl{certificates/second_moment/}}
(Section~\ref{sec:comp}).
\end{proof}

This comparison (with $K\ge3$ and $\theta_{n,d}<1$) fails for $\frac1{44}$ in place of $\frac1{45}$. With the exact values of
$\theta_{n,d}$ and $K$ the same argument gives a somewhat larger constant for each $d$ and $n$. As $n\to\infty$, $\theta_{n,d}\to\frac1{d-1}$ and, if $K\eps$ stays bounded,
$\eps\to0$, so Lemma~\ref{lem:second-moment} gives the following.

\begin{corollary}\label{cor:bang-large-n}
For $d\ge2$, $\liminf_nn^d\lambda_d(n)/d!\ge\kappa_d$ (equivalently, $\liminf_n\binom nd\lambda_d(n)\ge\kappa_d$), where $\kappa_d>1$ is defined by
$\kappa_d-\frac1{\kappa_d}=\frac{d-1}{6(2d-1)}$. So $\kappa_2=\frac{1+\sqrt{1297}}{36}>1+\frac1{36}$, and $\kappa_d$
increases to $\frac{1+\sqrt{577}}{24}>1+\frac1{24}$ as $d\to\infty$.
\end{corollary}

\begin{proof}
Fix $d$, let $n>d$ with $K\ge4$ (true unless $(d,n)=(2,3)$), and let $P$ be any set as in the proof of
Proposition~\ref{prop:alld}. Put $g=\frac{d-1}{6(2d-1)}$, $c_K=(1-4K^{-2}-16K^{-3})g$ and
$x_K=\frac12\bigl(c_K+\sqrt{c_K^2+4}\bigr)$, the positive root of $x-\frac1x=c_K$. As $c_K<g<\frac1{12}<\frac32=2-\frac12$,
$x_K<2$. If $K\eps\ge2$, then $K\eps>x_K$. If $K\eps<2$, then $\eps<2/K$, so $1-\eps^2-2\eps^3>1-4K^{-2}-16K^{-3}>0$; as $\theta_{n,d}<\frac1{d-1}$ gives
$6(2+\theta_{n,d})<6\bigl(2+\frac1{d-1}\bigr)=1/g$, Lemma~\ref{lem:second-moment} gives $K\eps-\frac1{K\eps}>c_K$, and so $K\eps>x_K$, as
$x\mapsto x-\frac1x$ is increasing on $(0,\infty)$ and $K\eps>0$. So $K\eps>x_K$ in either case, and
$K\lambda_d(n)\ge x_K$. As $n^d\lambda_d(n)/d!\ge K\lambda_d(n)$ and $x_K\to\kappa_d=\frac12\bigl(g+\sqrt{g^2+4}\bigr)$
as $n\to\infty$, the first claim follows. For the values: $g$ increases to $\frac1{12}$ and $\kappa_d$ increases with
$g$; for $d=2$, $g=\frac1{18}$, and $\frac{1+\sqrt{1297}}{36}>\frac{37}{36}$ as $\sqrt{1297}>36$; similarly
$\frac{1+\sqrt{577}}{24}>\frac{25}{24}$ as $\sqrt{577}>24$.
\end{proof}



\subsection{Near-central configurations: a barrier}\label{sec:barrier}

We prove the Barrier Theorem of Section~\ref{sec:intro-results} and Corollary~\ref{cor:barrier} from
Proposition~\ref{prop:nearcentral}, a direct consequence of the covering theorem of Glazyrin, Karasev and Polyanskii
for spherical segments (parts of the sphere between two parallel hyperplanes)~\cite[Corollary~1.15]{GKP}. For
$n=d+1$ the bound of the Barrier Theorem~(a) is attained in the limit (Corollary~\ref{cor:simplex} and
Figure~\ref{fig:d3}).

\begin{proposition}[Slabs near and far from the centre]\label{prop:nearcentral}
Let $d\ge2$ and $0\le\eps<1$, and for $\mu\ge0$ put
$w_\eps(\mu)=\arccos(\min(1,\mu-\eps))-\arccos(\min(1,\mu+\eps))$. If the closed $\eps$-slabs around the hyperplanes
of a finite family $\mathcal H$ in $\R^d$ cover $\Sph^{d-1}$ (in particular, if the hyperplanes have covering radius at
most $\eps$), then
\[
  \sum_{H\in\mathcal H}w_\eps(\dist(0,H))\ \ge\ \pi .
\]
Here $0\le w_\eps\le2\arcsin\sqrt\eps$, and on $[0,1-\eps]$ the function
$w_\eps(\mu)=f_\eps(\mu):=\arccos(\mu-\eps)-\arccos(\mu+\eps)$ is nondecreasing.
\end{proposition}

\begin{proof}
Finitely many hyperplanes do not cover $\Sph^{d-1}$, so $\eps>0$. Write the slab around $H$ as
$\{x:|\ip xu-m|\le\eps\}$ with $|u|=1$ and $m=\dist(0,H)\ge0$ (change the sign of $(u,m)$ if needed). A slab with
$m-\eps\ge1$ meets $\Sph^{d-1}$ at most in $u$. The other slabs are closed and cover the complement of a finite set,
which is dense, so they cover $\Sph^{d-1}$. Each of them has $-1<m-\eps<1$ (as $m\ge0$ and $\eps<1$) and meets
$\Sph^{d-1}$ in $\{x:\phi_-\le\angle(x,u)\le\phi_+\}$, where $\phi_+=\arccos(m-\eps)\in(0,\pi)$ and
$\phi_-=\arccos(\min(1,m+\eps))\in[0,\phi_+)$. Let $\phi_0=(\phi_-+\phi_+)/2\in(0,\pi)$ and $H'=\{\ip xu=\cos\phi_0\}$, so that
$\Sph^{d-1}\cap H'=\{x:\angle(x,u)=\phi_0\}$. The set $\{x:\phi_-\le\angle(x,u)\le\phi_+\}$ is the closed geodesic
$(\phi_+-\phi_-)/2$-neighbourhood of $\Sph^{d-1}\cap H'$, since the geodesic distance from
$x$ to $\Sph^{d-1}\cap H'$ is $|\angle(x,u)-\phi_0|$ (triangle inequality for angles, with equality on a great circle
through $u$ and $x$). So it is a spherical segment of width
$\phi_+-\phi_-=w_\eps(m)$~\cite[Definition~1.14]{GKP}, and segments covering $\Sph^{d-1}$ have total width at least
$\pi$~\cite[Corollary~1.15]{GKP}. (For $d=2$ this is elementary: in $\Sph^1$ each segment here, of width $\omega'$, is two arcs
of length $\omega'$ (possibly abutting), so the total width is at least $2\pi/2=\pi$.) The discarded slabs add terms $w_\eps\ge0$.

Finally, $w_\eps\ge0$ as $\arccos$ is decreasing. On $[0,1-\eps]$, $w_\eps=f_\eps$ is continuous, and
$f_\eps'(\mu)=(1-(\mu+\eps)^2)^{-1/2}-(1-(\mu-\eps)^2)^{-1/2}\ge0$ on $[0,1-\eps)$, as $|\mu+\eps|\ge|\mu-\eps|$; so
$f_\eps$ is nondecreasing there. On $[1-\eps,\infty)$, $w_\eps(\mu)=\arccos(\min(1,\mu-\eps))$ is nonincreasing. Hence
$w_\eps\le w_\eps(1-\eps)=\arccos(1-2\eps)=2\arcsin\sqrt\eps$.
\end{proof}

\begin{corollary}[A further barrier bound]\label{cor:barrier}
Let $d\ge2$, let $n_i\to\infty$, and let $P_i\subset\ball^d$ be $n_i$-point sets. If, for every $\eta>0$, at most
$o(n_i^d)$ spanned hyperplanes of $P_i$ are farther than $\eta$ from the centre and, for some $c_0\in(0,1)$, at most
$o(n_i^{d/2})$ are farther than $1-c_0$, then $\liminf_{i\to\infty}n_i^d\rho(P_i)\ge\frac\pi2\,d!$.
\end{corollary}

\begin{proof}[Proof of the Barrier Theorem and Corollary~\ref{cor:barrier}]
Write $\eps_i=\rho(P_i)$ and $f_i=f_{\eps_i}$. When $\eps_i<1$ we apply Proposition~\ref{prop:nearcentral} to
$\mathcal H_{P_i}$ and split its sum according to the distances of the hyperplanes from the centre.

\emph{Barrier Theorem~(a).} Recall: $n>d$ is fixed, $K=\binom nd$, and every spanned hyperplane of $P_i$ passes
within $\delta_i$ of the centre, where $\delta_i\to0$. Pass to a subsequence with $\eps_i\to\eps_*=\liminf\eps_i$, and assume
$\eps_*<1$ (otherwise there is nothing to prove). For large $i$, $\eps_i<1-\delta_i$, so each of the at most $K$
terms is at most $f_i(\delta_i)\ge0$, and $Kf_i(\delta_i)=K[\arccos(\delta_i-\eps_i)-\arccos(\delta_i+\eps_i)]\ge\pi$. The
bracket tends to $\arccos(-\eps_*)-\arccos\eps_*=2\arcsin\eps_*$, so $\eps_*\ge\sin(\pi/(2K))$. (Alternatively, by
compactness: for large $i$, $\eps_i<1$, so $\mathcal H_{P_i}\ne\emptyset$; list its hyperplanes with repetitions to make
$K$, as $\{\ip xu=m\}$ with $|u|=1$ and $|m|\le\delta_i$. Along a further subsequence the pairs $(u,m)$ converge, to
central hyperplanes $H_1,\dots,H_K$, and as $\bigl||\ip xu-m|-|\ip x{u'}-m'|\bigr|\le|u-u'|+|m-m'|$ on $\ball^d$, the
distance functions converge uniformly; so $\eps_*=\max_{x\in\ball^d}\min_k\dist(x,H_k)\ge\sin(\pi/(2K))$ by the zone
theorem, applied to the distinct $H_k$.)

\emph{Barrier Theorem~(b).} Recall the three hypotheses, for a fixed $\delta\in[0,1)$: at most $o(n_i^{d/2})$ spanned hyperplanes, or at most
$o(\sqrt{n_i})$ points, of $P_i$ are farther than $\delta$ from the centre, or all spanned hyperplanes pass within
$\delta_i$ of it with $\limsup_i\delta_i\le\delta$. Let $K_i=\binom{n_i}d$, let $h_i$ be the number of spanned hyperplanes of $P_i$
farther than $\delta$ from the centre, and let $C_*=\liminf_in_i^d\eps_i$, assumed finite; along a subsequence
$n_i^d\eps_i\to C_*$, so $n_i^d\eps_i\le C_*+1$ for large $i$. Then $\eps_i\to0$, so $\eps_i<1-\delta$ for large $i$.
The at most $K_i$ terms of hyperplanes within $\delta$ of the centre are at most $f_i(\delta)\ge0$, the $h_i$ others at most
$2\arcsin\sqrt{\eps_i}$, so $K_i[\arccos(\delta-\eps_i)-\arccos(\delta+\eps_i)]+h_i\cdot2\arcsin\sqrt{\eps_i}\ge\pi$. As
$2\arcsin y\le\pi y$ for $0\le y\le1$, the second term is at most $\pi h_i\sqrt{C_*+1}\,n_i^{-d/2}\to0$. By the mean
value theorem, the bracket is $2\eps_i/\sqrt{1-y_i^2}$ with $y_i$ between $\delta\pm\eps_i$, so
$n_i^d\eps_i\ge(n_i^d/K_i)\,\frac\pi2\sqrt{1-y_i^2}\,\bigl(1-h_i\cdot2\arcsin\sqrt{\eps_i}/\pi\bigr)\to\frac\pi2\sqrt{1-\delta^2}\,d!$, and $C_*$ is at least
this. This is the bound under the first hypothesis. Under the second, a spanned hyperplane farther than $\delta$ from
the centre contains only points farther than $\delta$, so it is spanned by $d$ of these $a_i=o(\sqrt{n_i})$ points;
there are at most $\binom{a_i}d\le a_i^d/d!=o(n_i^{d/2})$ such hyperplanes, so the first hypothesis holds. Under the
third, for any $\delta'\in(\delta,1)$ and large $i$ no spanned hyperplane is farther than $\delta'$, so the first
hypothesis holds with $\delta'$ and the bound holds with $\delta'$; let $\delta'\downarrow\delta$. Finally, if, for every
$\delta\in(0,1)$, one of the hypotheses holds, the bound holds for every such $\delta$; let $\delta\to0$.

\emph{Corollary~\ref{cor:barrier}.} Define $K_i$, $C_*$ (assumed finite, so $n_i^d\eps_i\le C_*+1$ and $\eps_i\to0$) and the subsequence as in~(b) (they do not depend on
$\delta$), and fix $\eta\in(0,1-c_0)$. For large $i$, $\eps_i<c_0/2$; so $\eps_i<1-\eta$ and $1-c_0\in[0,1-\eps_i]$. Split
the hyperplanes into three classes: within $\eta$ of the centre (at most $K_i$, terms at most $f_i(\eta)$); at distance
in $(\eta,1-c_0]$ (at most $h_i'$, the number of spanned hyperplanes farther than $\eta$, which is $o(n_i^d)$; terms $f_i(\dist(0,H))\le f_i(1-c_0)$, as $f_i$ is nondecreasing on
$[0,1-\eps_i]$); farther than $1-c_0$ (at most $h_i''=o(n_i^{d/2})$, terms at most $2\arcsin\sqrt{\eps_i}$). As $f_i\ge0$ on $[0,1-\eps_i]$, $\pi\le K_if_i(\eta)+h_i'f_i(1-c_0)+h_i''\cdot2\arcsin\sqrt{\eps_i}$. By the mean value theorem,
$f_i(1-c_0)=2\eps_i/\sqrt{1-y_i^2}$ for some $y_i$ between $1-c_0\pm\eps_i$; as $\eps_i<c_0/2$ and $c_0<1$, $-(1-c_0/2)<1-\frac32c_0<y_i<1-c_0/2$,
so $f_i(1-c_0)\le2\eps_i/\sqrt{1-(1-c_0/2)^2}$, and the middle term is $o(n_i^d)\cdot O(n_i^{-d})\to0$, and the last term tends
to $0$ as in~(b). So, as in~(b) with $\eta$ in place of $\delta$, $C_*\ge\frac\pi2\sqrt{1-\eta^2}\,d!$; let
$\eta\downarrow0$.
\end{proof}

\begin{remark}[Four points]\label{rem:square}
For $d=2$ and $n=4$, the natural extension $\lambda_d(n)=\sin(\pi/(2\binom nd))$ of Conjecture~\ref{conj:simplex} (here
$\binom42=6$) fails: by the Barrier Theorem~(a), four-point sets in $\ball^2$ whose spanned lines all tend to
the centre have $\liminf\rho\ge\sin(\pi/12)$, but the square $P$ with vertices $(\pm h,\pm h)$, $h=1/\sqrt{10+4\sqrt2}$,
has $\rho(P)=h<0.2528<0.2588<\sin(\pi/12)=(\sqrt6-\sqrt2)/4$. Indeed, the symmetry group of $P$ permutes its six lines
$x_1=\pm h$, $x_2=\pm h$, $x_2=\pm x_1$, so it suffices to take $x\in\ball^2$ with $0\le x_2\le x_1$ and check the lines
$x_2=h$ and $x_2=x_1$. If $x$ is farther than $h$ from both, then $x_2>2h$ and $x_1>x_2+\sqrt2\,h$, so
$|x|^2>(4+(2+\sqrt2)^2)h^2=1$. So $\rho(P)\le h$, with equality at $(0,1)$ (distances $h,h,1-h,1+h,1/\sqrt2,1/\sqrt2$
to the six lines), and $\lambda_2(4)\le h<\sin(\pi/12)$. The Main Theorem~(a) gives only
$\lambda_2(4)\ge\frac{23}{135}>0.170$; we do not know whether the square is optimal for $n=4$. On the scale of
Conjecture~\ref{conj:asymp}, the square beats six central lines ($16\sin(\pi/12)\approx4.14$) but not $\pi$:
$n^2\rho(P)=16h\approx4.044$.
\end{remark}