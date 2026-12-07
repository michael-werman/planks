# Referee packet P3: upper bound in Theorem flats(c), shortened by reference to the Construction Theorem proof

Check the "Upper bound" part of the proof of Theorem thm:flats(c). Lemmas B-lemma2-flats and B-moment, Proposition
B-blowup and the proof of the Construction Theorem are given. p_d(n) is the largest N such that some n distinct elements
of Z_N have every residue as a sum of d distinct ones; sigma_d = lim p_d(n)/n^d.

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

\begin{thmK}
Let $d\ge2$, $n\ge d$, and let $\theta_1,\dots,\theta_n\in(0,\pi)$ be distinct. If the sums $\sum_{k\in F}\theta_k$ over the
$d$-subsets $F$ have largest gap $G$ mod $\pi$, then $\lambda_d(n)\le\sin(G/2)$. In particular,
$\lambda_d(n)\le\sin(\pi/(2p_d(n)))$ for $n>d$.
\end{thmK}
\begin{proof}[Proof of the Construction Theorem]
The first statement is Lemma~\ref{lem:B-moment}. For the second, let $n>d$; then $N=p_d(n)$ is well defined by
Proposition~\ref{prop:B-blowup}(a). Let $b_1,\dots,b_n$ be distinct elements of $\Z_N$, with
representatives $0\le b_k<N$, such that every residue is a sum of $d$ distinct $b_k$. Put $\theta_k=\pi b_k/N+\theta_0$ with
$0<\theta_0<\pi/N$. These are distinct points of $(0,\pi)$, and their sums
$\sum_{k\in F}\theta_k=d\theta_0+(\pi/N)\sum_{k\in F}b_k$ are, mod $\pi$, the $N$ equally spaced directions
$d\theta_0+l\pi/N$. So $G=\pi/N$, and Lemma~\ref{lem:B-moment} gives $\lambda_d(n)\le\sin(\pi/(2N))$.
\end{proof}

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

## Setup of the section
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

## Under review
\begin{proof}[Proof of Theorem~\ref{thm:flats}(c)]
\emph{Upper bound.} Let $N=p_d(n)$, let $o$, $E$, $r_0$, $\Psi$, $\Omega'$ be as above ($j=d-1$), take the $\theta_k$ of the proof of the
Construction Theorem, whose $d$-sums have largest gap $G=\pi/N$ mod $\pi$, and let $P_s\subset\ball^d\subseteq\Omega'$
be the $n$-point sets of Lemma~\ref{lem:B-moment} for these $\theta_k$. By its proof, $\mathcal H_{P_s}$ consists of the
hyperplanes $\mathcal M^F_s$ of Lemma~\ref{lem:B-lemma2-flats}(iii), with directions of the $w_F$ of largest gap
$\pi/N$. As
$\Psi(P_s)\subset\Omega$, Lemma~\ref{lem:B-lemma2-flats}(iii) for $\Omega'$ gives $\lambda^{(d-1)}_\Omega(n)\le\lim_{s\to0}\rho_{\Omega,d-1}(\Psi(P_s))
=r_0\lim_{s\to0}\rho_{\Omega',d-1}(P_s)\le r_0R_{E_0}(\Omega')\sin\frac\pi{2N}=R_{o,E}(\Omega)\sin\frac\pi{2N}$. Take the
infimum over $o$ and $E$, and use $\sin x\le x$ and $p_d(n)/n^d\to\sigma_d\ge p_d(d+1)/(d+1)^d\ge(d+1)^{1-d}>0$ (Proposition~\ref{prop:B-blowup}(a)
and~(c)).

