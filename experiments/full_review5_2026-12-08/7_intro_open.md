# Referee packet: 7_intro_open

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


## Statements cited from elsewhere in the paper (take as given)

[rem:square]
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

[cor:simplex]
\begin{corollary}[Simplices]\label{cor:simplex}
For every $d\ge2$ there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre and satisfy $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence
$\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
\end{corollary}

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

[prop:alld]
\begin{proposition}\label{prop:alld}
For all $n>d\ge2$, $\binom nd\lambda_d(n)\ge1+\frac1{45}$. Hence, as $n^d\ge d!\binom nd$,
$n^d\lambda_d(n)\ge\frac{46}{45}\,d!$.
\end{proposition}

[sec:lower] (section heading) \section{Lower bounds}\label{sec:lower}

[cor:bang-large-n]
\begin{corollary}\label{cor:bang-large-n}
For $d\ge2$, $\liminf_nn^d\lambda_d(n)/d!\ge\kappa_d$ (equivalently, $\liminf_n\binom nd\lambda_d(n)\ge\kappa_d$), where $\kappa_d>1$ is defined by
$\kappa_d-\frac1{\kappa_d}=\frac{d-1}{6(2d-1)}$. So $\kappa_2=\frac{1+\sqrt{1297}}{36}>1+\frac1{36}$, and $\kappa_d$
increases to $\frac{1+\sqrt{577}}{24}>1+\frac1{24}$ as $d\to\infty$.
\end{corollary}

[sec:pd] (section heading) \section{Additive bases}\label{sec:pd}

[prop:three]
\begin{proposition}[Three points]\label{prop:three}
Every triangle with vertices in $\ball^2$ has a point of the unit circle at distance at least $\frac12$ from all three
of its side lines; one such point is the midpoint of one of the arcs into which the endpoints of the chords
$L\cap\ball^2$, $L$ a side line, cut the circle. Hence $\rho(P)\ge\frac12$ for every set $P$ of three points of
$\ball^2$, and $\lambda_2(3)=\frac12$, attained by the inscribed equilateral triangle.
\end{proposition}

[thm:tetra]
\begin{theorem}\label{thm:tetra}
Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with the Main Theorem~(c),
$\lambda_3(4)=\sin(\pi/8)$, and
Conjecture~\ref{conj:simplex} holds for $d=3$.
\end{theorem}

[sec:simplices] (section heading) \section{Simplices}\label{sec:simplices}

[app:tetra] (section heading) \section{Proof of Theorem~\ref{thm:tetra}}\label{app:tetra}

[prop:nearcentral]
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

[sec:barrier] (section heading) \subsection{Near-central configurations: a barrier}\label{sec:barrier}

[rem:boundary]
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

[sec:flats] (section heading) \section{Lower-dimensional flats and other bodies}\label{sec:flats}

[thm:flats]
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

[eq:flats-bounds]
\begin{equation}\label{eq:flats-bounds}
  ((j+1)!\,\beta_{d,j})^{1/(d-j)}\le\liminf_nn^{\frac{j+1}{d-j}}\lambda^{(j)}_{\ball^d}(n)
  \le\limsup_nn^{\frac{j+1}{d-j}}\lambda^{(j)}_{\ball^d}(n)\le U_{d,j};
\end{equation}

[rem:ellipsoid]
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

[lem:B-seed]
\begin{lemma}[A seed in $\Z_{56}$, after Haanp\"a\"a]\label{lem:B-seed}
Every residue of $\Z_{56}$ is a sum of two distinct elements of $\mathcal A_{56}=\{0,1,12,15,22,29,32,43,44,48,50,52\}$.
Hence $p_2(12)\ge56$ and $\sigma_2\ge56/144=7/18$.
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
$\pi$ (Section~\ref{sec:intro-upper}), then $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{lemma}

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
    largest gap (Section~\ref{sec:intro-upper}) of the directions of the $w_F$ mod $\pi$.
\end{enumerate}
\end{lemma}

[sec:hyperplanes] (section heading) \subsection{Hyperplanes: moment curves}\label{sec:hyperplanes}

[lem:B-random]
\begin{lemma}[Random seeds]\label{lem:B-random}
Let $d\ge3$ and $0<\delta\le\frac14$, and let $n_0,N$ be positive integers with $\mu:=\binom{n_0}d/N\ge(1+2\delta)\log(2N)$,
$\mu d^2\le\delta(n_0-d+1)$ and $n_0^2\le N$. Then some $n_0$-subset of $\Z_N$ is a seed $(n_0,N)$ (for this $d$).
\end{lemma}

[prop:B-random]
\begin{proposition}\label{prop:B-random}
$\sigma_d\,d!\ge(1+o(1))/(2d\log d)$ as $d\to\infty$, with $o(1)=O(\log\log d/\log d)$.
\end{proposition}

[cor:barrier]
\begin{corollary}[A further barrier bound]\label{cor:barrier}
Let $d\ge2$, let $n_i\to\infty$, and let $P_i\subset\ball^d$ be $n_i$-point sets. If, for every $\eta>0$, at most
$o(n_i^d)$ spanned hyperplanes of $P_i$ are farther than $\eta$ from the centre and, for some $c_0\in(0,1)$, at most
$o(n_i^{d/2})$ are farther than $1-c_0$, then $\liminf_{i\to\infty}n_i^d\rho(P_i)\ge\frac\pi2\,d!$.
\end{corollary}

[sec:upper] (section heading) \section{Geometric constructions}\label{sec:upper}

[lem:second-moment]
\begin{lemma}[Second moments]\label{lem:second-moment}
With $P$ and $\eps$ as above, let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then
\begin{equation}\label{eq:second-moment}
K\eps-\frac1{K\eps}>\frac{1-\eps^2-2\eps^3}{6(2+\theta_{n,d})}.
\end{equation}
\end{lemma}

[lem:two-caps]
\begin{lemma}[Two balls]\label{lem:two-caps}
If $\eps<1$, then $\sum_{H\in\mathcal H_P}(s_H^2+\delta_H^2)>\frac1{6\eps}\bigl(1-\eps^2-2\eps^3\bigr)$.
\end{lemma}

[lem:bang]
\begin{lemma}[Bang's sign argument]\label{lem:bang}
If the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ with $k\ge1$ (not necessarily distinct), with $|u_i|=1$, cover $\ball^d$,
then $\eps\cdot\max_{|v|=1}\sum_i|\ip{u_i}{v}|\ge1$ (the maximum exists by continuity and compactness). In particular, $\eps\ge1/k$.
\end{lemma}

[rem:flats-lower]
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

## The part under review

\begin{abstract}
We study coverings of the unit ball $\ball^d$ by equal planks centred on the hyperplanes spanned by affinely independent $d$-subsets of $n$
points of $\ball^d$, with $\lambda_d(n)$ the infimum of the half-width needed. Bang's plank theorem gives
$\binom nd\lambda_d(n)\ge1$; we prove $\binom nd\lambda_d(n)\ge1+\frac1{45}$ for all $n>d\ge2$, so for $n>d$ Bang's
bound is never sharp. We conjecture that, as $n\to\infty$ and for simplices ($n=d+1$), spanned hyperplanes do no better than
equally many hyperplanes through the centre, whose optimum is given by the zone theorem. For simplices this value,
$\sin(\pi/(2(d+1)))$, is an upper bound for all $d$ and is exact for $d=2,3$: $\lambda_2(3)=\frac12$ and, by a
computer-assisted proof in exact arithmetic, $\lambda_3(4)=\sin(\pi/8)$. By the zone theorem and a theorem of Glazyrin,
Karasev and Polyanskii, both conjectured bounds hold in the limit when all spanned hyperplanes approach the centre,
so a configuration beating either bound by a fixed margin has a spanned hyperplane at distance at least some $\eta_0>0$,
depending only on $d$ and the margin, from the centre. A moment-curve construction reduces the asymptotic upper bounds
to restricted additive bases of cyclic groups; random bases give
$\limsup_nn^d\lambda_d(n)\le(\pi+o(1))\,d!\,d\log d$ as $d\to\infty$. We also determine the optimal order of magnitude
for spanned lower-dimensional flats and for other bodies.
\end{abstract}

\noindent\textbf{Keywords.} Plank problem; covering by slabs; spanned hyperplanes; zone conjecture; restricted additive bases;
moment curve.

\noindent\textbf{Mathematics Subject Classification (2020).} 52C17, 52A40, 52C35, 11B13.
% MSC 2020 titles checked 2026-11-30 against msc2020.org/MSC_2020.csv.

\section{Introduction and results}\label{sec:intro}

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

\paragraph{Status, flats and other bodies.} Conjecture~\ref{conj:asymp} is open even for $d=2$
($\liminf_nn^2\lambda_2(n)\ge\pi$): we do not know whether spanned hyperplanes far from the centre help for large $n$.
For $d=2$, $\rho=\frac12$ is reached by three quite different
kinds of triangle: near-central ones and tiny ones at a boundary point, both in the limit (Corollary~\ref{cor:simplex},
Remark~\ref{rem:boundary}), and the inscribed equilateral one. For $d\ge4$, the lower bound of Conjecture~\ref{conj:simplex}
holds in the limit for near-central sequences of simplices (the Barrier Theorem~(a)) and near the extremal pencil
(Proposition~\ref{prop:window}), but in general only in the weaker form of
Table~\ref{tab:bounds}. For a compact $\Omega\subset\R^d$ with nonempty interior, the least covering radius in $\Omega$ of the
$j$-flats spanned by $n$ points of $\Omega$ ($1\le j\le d-1$) has order $n^{-(j+1)/(d-j)}$; for $j=d-1$ the bound $\sin(\pi/(2p_d(n)))$ of the
Construction Theorem (Section~\ref{sec:intro-upper}) transfers to $\Omega$, with a factor $R_{d-1}(\Omega)$ defined in Section~\ref{sec:flats}, and Bang's
bound to convex $\Omega$ (Theorem~\ref{thm:flats};
explicit constants for the ball in~\eqref{eq:flats-bounds}, Section~\ref{sec:flats}; ellipsoids in
Remark~\ref{rem:ellipsoid}).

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
sequence, the upper bound for suitable ones (the clusters of Lemma~\ref{lem:B-moment} with $s=s_n\to0$ fast enough).}\label{tab:bounds}
\end{table}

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

\subsection{Related work and contributions}\label{sec:related}

According to its zbMATH review, Frankl and Maehara~\cite{FM} study
\[
\rho^{\mathrm{FM}}_d(n)=\inf_X\sup_H\min_{x\ne y}|\operatorname{pr}_H(x)-\operatorname{pr}_H(y)|/|x-y|
\]
over $n$-point $X\subset\R^d$ and hyperplanes $H$ ($\operatorname{pr}_H$ the orthogonal projection). The supremum is the
covering radius of the central lines parallel to those spanned by $X$ (the limits of the lines spanned by $sX$ as
$s\to0$), so $\rho^{\mathrm{FM}}_d(n)$ is the cluster version of our problem for lines (for $d=2$, of $\lambda_2(n)$).
The review states $\rho^{\mathrm{FM}}_2(3)=\frac12$, $\rho^{\mathrm{FM}}_2(4)=\sin15^\circ$,
$\rho^{\mathrm{FM}}_3(4)=1/\sqrt2$ and bounds for $\rho^{\mathrm{FM}}_2(n)$, and states a conjecture that the regular simplex
is extremal for $\rho^{\mathrm{FM}}_d(d+1)$; unlike Conjecture~\ref{conj:simplex}, this concerns lines spanned by
clusters, not hyperplanes spanned by arbitrary points. We could not obtain~\cite{FM}, but attribute to it the cluster
case of $\lambda_2(3)=\frac12$, the cluster value $\sin(\pi/12)$ for $n=4$ and the planar bound
$\lambda_2(n)\le\sin(\pi/(2p_2(n)))$, which appear to be in it.
% TODO (author): obtain [FM] (Ryukyu Math. J. 8 (1995) 27-35, ISSN 1344-008X; not online: zbMATH flags an open version
% but gives no link; not in the Ryukyu repository, 2026-12-02) and settle what it contains.

\paragraph{Planks and directions.} Directions determined by point sets have been studied since Scott's
question~\cite{Scott} (see~\cite{Ungar}, and~\cite{PPS,PPS2} in $3$-space); here what matters is how evenly they are
spread. Other constrained plank theorems are in~\cite{Polyanskii,Balitskiy,GKP,GKP2} (see~\cite[Section~4]{Verreault}).
According to its zbMATH review, Hunter~\cite{Hunter} characterises equality in Bang's inequality in two special planar cases, and Bakaev and
Yehudayoff~\cite{BY} prove volume stability for plank covers leaving a small uncovered hole. Neither strictly improves
Bang's bound for complete covers; the Main Theorem~(a) does so for planks centred on spanned hyperplanes. Lower bounds
for covers by neighbourhoods of arbitrary flats (cylinders) are due to Bezdek and Litvak~\cite{BL} and Akopyan, Karasev
and Petrov~\cite{AKP}; Theorem~\ref{thm:flats}(a) is the elementary volume form of such bounds.

\paragraph{Additive bases and covering codes.} The number $p_2(n)$ is Graham and Sloane's $n_\gamma(n)$~\cite{GS}, Haanp\"a\"a's $n'_{ss}(n)$~\cite{Haanpaa} and OEIS A004131~\cite{OEIS}
(values for $n\le11$; the OEIS entry cites~\cite{FM}).
% [GS] checked 2026-11-30 against the scan at neilsloane.com/doc/RLG/073.pdf: n_gamma (subsets {0=a_1<...<a_k} of Z_n,
% every r a_i+a_j with i<j) defined p. 382; Theorem 1(2), p. 385: (5/18)(k-1)^2 < n_gamma(k).
See also~\cite{HHO} (the packing counterpart) and~\cite{Mrose,Kohonen} (additive $2$-bases of $\Z$).
% TODO verify ref: HHO and Kohonen are described from their titles only (abstracts not reached 2026-12-07); Mrose was checked in a scan.
The explicit bases
$A$ of order $d$ of $\Z_N$ that we found in the literature (\cite[Proposition~B.11]{Bajnok}, and~\cite{Jia} according to
its zbMATH review) have $|A|^d/(d!\,N)$ exponential in $d$.
Seeds are analogues of parity-check matrices of linear covering codes (on covering codes see~\cite{GS85,CHLL}), and
% TODO verify ref: GS85 and CHLL checked only bibliographically; the parity-check analogy is ours.
Lemma~\ref{lem:B-random} is the additive analogue of the random covering codes of Krivelevich, Sudakov and
Vu~\cite{KSV}; for linear covering codes even the optimal asymptotic density is open~\cite[Problem~40]{Green} (see
also Open problem~\ref{op:sigma}).
% [Green, Problem 40] checked 2026-12-07 (open-problems.pdf, update December 2025): density f(r) of linear covering
% codes of radius r in F_2^n; whether f(r) -> infinity is open. [JP, Theorem 1] (arXiv:1703.10550v2) states the
% equality case (normal lines coplanar, consecutive angles alpha_i + alpha_{i+1}).

\paragraph{Contributions.} To our knowledge the following are new: the improvement of Bang's bound (Main
Theorem~(a), i.e.\ Proposition~\ref{prop:alld}, and Corollary~\ref{cor:bang-large-n}), the value of $\lambda_3(4)$
(Theorem~\ref{thm:tetra}), the bound near the extremal pencil (Proposition~\ref{prop:window}) and the order of
magnitude for flats (Theorem~\ref{thm:flats}); and, apart from what~\cite{FM} may contain, the
moment-curve construction for hyperplanes in all dimensions (Lemma~\ref{lem:B-moment}), with the Construction Theorem
and the Main Theorem~(b) and~(c) for $d\ge3$; and the blow-up of seeds (Proposition~\ref{prop:B-blowup}(b); we found no
analogue for $\Z_N$ with distinct summands), giving the existence of $\sigma_d$. Random seeds with the blow-up
(Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give $|A|^d/(d!\,N)\le(2+o(1))\,d\log d$,
the first bound of polynomial order in $d$ that we know of, though only for $N=p_d(n)$ (for all large $n$) and as $d\to\infty$ (so it does not
answer~\cite[Problem~B.16]{Bajnok}). The near-central barrier (the Barrier Theorem, Proposition~\ref{prop:nearcentral} and
Corollary~\ref{cor:barrier}) is a short consequence of~\cite[Corollary~1.15]{GKP}, and Lemma~\ref{lem:B-random}
is a variant of S\'andor's random bases~\cite[Theorem~1.2]{Sandor}, which concern fixed $d$ and $N\to\infty$ and allow
repeated summands; we need distinct summands and explicit dependence on $d$.

\section{Open problems and numerical evidence}\label{sec:open}

\paragraph{The conjectures.}
\begin{enumerate}
\item\label{op:dim} Conjecture~\ref{conj:asymp} (bounds in Table~\ref{tab:bounds}; true for near-central
configurations by the Barrier Theorem, in particular for the clusters of Section~\ref{sec:upper} at fixed $n$ as $s\to0$, by
part~(a) and the inequality $n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ of Section~\ref{sec:intro}). Even
$\liminf_nn^2\lambda_2(n)>2\kappa_2$ (Corollary~\ref{cor:bang-large-n}) would be progress; in the plane one might try the arcs and the chord identity of the proof of
Proposition~\ref{prop:three}, or the covering of the circle by the arcs of the slabs.
\item\label{op:simplex} Conjecture~\ref{conj:simplex} for $d\ge4$ (status in Section~\ref{sec:intro-results}), and a
proof by hand for $d=3$. The planar proof uses the cyclic order of the chord endpoints on the circle and the chord
identity $\dist(X,YZ)=\frac12|XY|\,|XZ|$ for $X,Y,Z$ on the unit circle, neither available for $d\ge3$; the computer-assisted proof for $d=3$ searches a $9$-dimensional space, and for
$d=4$ the $14$-dimensional space of five facet hyperplanes is probably out of reach of the same method.
\end{enumerate}
\paragraph{Structure of near-optimal configurations.}
\begin{enumerate}[resume]
\item\label{op:stability} Stability. Let $P_n\subset\ball^d$ be $n$-point sets with
$n^d\rho(P_n)-n^d\lambda_d(n)\to0$.
(i) For every $\delta>0$, do all but $o(n^d)$ spanned hyperplanes pass within $\delta$ of the centre and, for some
$c_0\in(0,1)$, all but $o(n^{d/2})$ within $1-c_0$? If so, Corollary~\ref{cor:barrier} gives the lower bound of
Conjecture~\ref{conj:asymp}.
(ii) If so, do the normals of all but $o(n^d)$ spanned hyperplanes approach a great circle, with equidistributed
directions, as in our constructions? For fixed $n$ and spanned hyperplanes near the centre, the equality case
of~\cite[Theorem~1]{JP} suggests that such configurations are close to pencils; for $n\to\infty$ this would be a
stability version of the zone theorem, uniform in the number of zones. The proof of Lemma~\ref{lem:second-moment} is a stability argument of this kind for
Bang's bound: if $K\eps$ is close to $1$, the spanned hyperplanes are nearly parallel and the points nearly at one
height, which Lemma~\ref{lem:two-caps} rules out. For $d=2$ equidistribution would give the bound $\pi$ of Conjecture~\ref{conj:asymp}: if the
directions of the lines spanned by $P_n$, counted with multiplicity, become equidistributed modulo $\pi$, then
$\frac1K\sum_F|\ip{u_{H(F)}}v|\to\frac2\pi$ uniformly in $|v|=1$ and Lemma~\ref{lem:bang} gives
$\liminf_nn^2\rho(P_n)\ge\pi$. By averaging over $v$, applied to $k$ lines that lemma never gives more than $\rho(P)\ge\pi/(2k)$; for sets with
no three points collinear $k=K$, so for $d=2$ it cannot give more than $\liminf_nn^2\lambda_2(n)\ge\pi$.
\item\label{op:limit} Does $\lim_n n^d\lambda_d(n)$ exist?
\end{enumerate}
\paragraph{Additive combinatorics.}
\begin{enumerate}[resume]
\item\label{op:sigma} Determine $\sigma_d$ (bounds: Lemma~\ref{lem:B-seed}, Propositions~\ref{prop:B-random}
and~\ref{prop:B-blowup}(c)). Is $\sigma_d\,d!$ bounded away from $0$? If so, then with Bang's bound
$\limsup_nn^d\lambda_d(n)=\Theta(d!)$ as $d\to\infty$ (for linear covering codes see Section~\ref{sec:related}). The
bound $\sigma_d\,d!\le1$ comes only from $p_d(n)\le\binom nd$. For $d=2$ this is strict for $n\ge5$
(\cite[Theorem~5]{GS}; \cite[Theorem~2.1]{Haanpaa} for all abelian groups), but we know of no asymptotic upper bound
below $\frac12$ for $\sigma_2$.
% [GS, Theorem 5] (p. 386): n_gamma(k) = binom(k,2) iff k = 2, 3, 4; checked 2026-11-30.
% Literature search 2026-11-30: no upper bound N <= c k^2 with c < 1/2 is known for 2-bases of Z_N, restricted or
% unrestricted (Bajnok's book: "no progress"; B. Green's open problems list, Problem 33); integer bounds (Yu 0.4585,
% Klotz 0.4802) do not transfer.
\end{enumerate}
\paragraph{Flats.}
\begin{enumerate}[resume]
\item\label{op:flats} For $1\le j\le d-2$, does $\lim_nn^{(j+1)/(d-j)}\lambda^{(j)}_{\ball^d}(n)$ exist, and what is it?
The bounds of~\eqref{eq:flats-bounds} are far apart, and the grid construction uses only a small fraction of the
spanned flats. The inequality $k\rho^{d-j}\ge1$ (that of Remark~\ref{rem:flats-lower} with $\beta_{d,j}$ replaced by $1$) holds for $j\in\{1,2,d-1\}$
($\beta_{d,j}=1$) but is open for $3\le j\le d-2$ ($\beta_{d,j}<1$, by strict log-convexity of $\Gamma$). There it is the
case of equal round tubes in a conjecture of Akopyan, Karasev and Petrov~\cite[Conjecture~8.4]{AKP}, which restates a
problem of Bezdek~\cite{Bezdek}.
\end{enumerate}

\subsection{Computations}\label{sec:comp}

\begin{sloppypar}
Two results depend on a computer; all other proofs, including their numerical steps, are by hand.
\begin{itemize}[nosep,leftmargin=*]
\item \emph{Computer-dependent results.} The bound $\lambda_2(5)\le0.1705$ (Section~\ref{sec:intro-upper}), which nothing else uses, is checked in exact
rational arithmetic with an independent second check; Theorem~\ref{thm:tetra} (the case $d=3$ of the Main Theorem~(d);
Appendix~\ref{app:tetra}) is an exact branch and bound with an independent second implementation.
\item \emph{Confirmation only.} Exact rational arithmetic confirms the arithmetic of the hand proofs of
Proposition~\ref{prop:alld}, Corollary~\ref{cor:bang-large-n} and Lemma~\ref{lem:B-seed}. For
Proposition~\ref{prop:three}, an exact enumeration of the vertices of the four pieces of its proof (taken without the condition $t_i<\frac13$), with the sine
products checked at them, confirms that each piece lies in the set where its candidate arc works, and two independent exact branch-and-bound checks away from the
equality cases (the second also with interval arithmetic) confirm the statement; none is used in the proof.
\item \emph{Evidence only (floating point).} All the rest, such as the search for simplices below.
\end{itemize}
Programs and logs are in
\href{https://github.com/michael-werman/planks/tree/main/certificates}{\nolinkurl{certificates/}}, and every script,
path, parameter and runtime is listed in
\href{https://github.com/michael-werman/planks/blob/main/paper1/COMPUTATIONS.md}{\nolinkurl{paper1/COMPUTATIONS.md}}.
\end{sloppypar}

\emph{Simplices (floating point; evidence only).} For Conjecture~\ref{conj:simplex} with $d=3,4$ we minimised $\rho$
over simplices numerically. The best values found are $0.38307$ for $d=3$ and $0.31170$ for $d=4$, against
$\sin(\pi/8)=0.38268\ldots$ and $\sin(\pi/10)=0.30902\ldots$ (ratios $1.0010$ and $1.0087$); nothing below the
conjectured values was found. The best simplices have all vertices close to a line ($d=3$) or a $2$-plane ($d=4$)
through the centre, as in Corollary~\ref{cor:simplex}.

% TODO (author): Zenodo DOI and commit; cite the archived version here and in the Data and code availability statement.