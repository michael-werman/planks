# Referee packet P2: proof of the moment-curve lemma (re-indexed) and the simplex corollary

Check the proof of Lemma B-moment and the proof of Corollary cor:simplex, in particular the new claim that P_s is affinely
independent for every s in (0, 1/sqrt2] (not only small s). Lemma B-lemma2-flats is given.

## Definitions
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



## Given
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
$\pi$ (as a set of distinct values; $G=\pi$ if they all agree mod $\pi$), then $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{lemma}

## Under review
\begin{proof}
The $x_k$ are distinct, as $\cot$ is injective on $(0,\pi)$, so the last components $s/(\mathrm i-x_k)$ are distinct too; and as $|1/(\mathrm i-x_k)|=\sin\theta_k\le1$,
the choice of $\eta$ gives $|y_k(s)|\le1$ for $s^2\le\frac12$. Fix a $d$-subset $F=\{k_0,\dots,k_{d-1}\}$ and apply
Lemma~\ref{lem:B-lemma2-flats} with $j=d-1$ and $E_0=\R^{d-2}\times\{0\}$, base points
$t^F_i=\eta(x_{k_i},\dots,x_{k_i}^{d-2})$, lifts $a^F_i=a_{k_i}$ and weights $c^F_{k_i}$ ($0\le i\le d-1$). By partial fractions (the first equality holds for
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

\begin{corollary}[Simplices]\label{cor:simplex}
For every $d\ge2$ there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within $o(1)$ of the centre and satisfy $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence
$\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
\end{corollary}
\begin{proof}
Take $\theta_k=(k-\frac12)\pi/(d+1)$, $k=1,\dots,d+1$, in Lemma~\ref{lem:B-moment}. The sum over the $d$-subset that
omits $l$ is $\bar\theta-\theta_l$, with $\bar\theta=\sum_k\theta_k$, so the $d+1$ sums are spaced $\pi/(d+1)$ apart modulo $\pi$, and
$G=\pi/(d+1)$. Hence $\rho(P_s)\to\sin(\pi/(2(d+1)))<1$, and each spanned hyperplane passes within $o(1)$ of the centre,
as $\dist(0,\mathcal M^F_s)\to\dist(0,L_{w_F})=0$ by Lemma~\ref{lem:B-lemma2-flats}(ii) at $x=0$.
For small $s$, $P_s$ does not lie in a hyperplane $H_0$: otherwise every $d$ of its points span $H_0$, so
$\mathcal H_{P_s}=\{H_0\}$ and $\rho(P_s)=1+\dist(0,H_0)\ge1$. So $P_s$ is affinely independent for small $s$, hence for
all $s$, as only the last two coordinates of its points depend on $s$, linearly, so the $P_s$ are images of one
another under invertible linear maps.
\end{proof}