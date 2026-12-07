# Referee packet P1: three changed claims

Check each of the three claims below against the given statements. Definitions: K = binom(n,d); for P in the unit
ball, H_P is the set of hyperplanes through affinely independent d-subsets; rho(P) as defined below; lambda_d(n) is
the infimum of rho(P) over n-point P in the unit ball. p_d(n) is the largest N such that some n distinct elements of
Z_N have every residue as a sum of d distinct ones; sigma_d = lim p_d(n)/n^d; a seed (n_0,N_0) is an n_0-subset of
Z_{N_0} with that property, and |A|^d/(d! N) is the ratio for a seed A in Z_N.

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
\begin{lemma}[Bang's sign argument]\label{lem:bang}
If the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ with $k\ge1$ (not necessarily distinct), with $|u_i|=1$, cover $\ball^d$,
then $\eps\cdot\max_{|v|=1}\sum_i|\ip{u_i}{v}|\ge1$ (the maximum exists by continuity and compactness). In particular, $\eps\ge1/k$.
\end{lemma}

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

\begin{proposition}\label{prop:B-random}
$\sigma_d\,d!\ge(1+o(1))/(2d\log d)$ as $d\to\infty$, with $o(1)=O(\log\log d/\log d)$.
\end{proposition}

\begin{proof}[Proof of the Main Theorem~(b)]
By the Construction Theorem and $\sin x\le x$, we have $n^d\lambda_d(n)\le\pi n^d/(2p_d(n))$ for $n>d$. By
Proposition~\ref{prop:B-blowup}(c) and~(a), $\sigma_d\ge p_d(d+1)/(d+1)^d=(d+1)^{1-d}>0$ (as $d+1\le p_d(d+1)\le\binom{d+1}d=d+1$) and $n^d/p_d(n)\to1/\sigma_d$, so
$\limsup_nn^d\lambda_d(n)\le\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$. For $d=2$, Lemma~\ref{lem:B-seed} gives
$\sigma_2\ge7/18$, so $\pi/(2\sigma_2)\le9\pi/7$. Finally, Proposition~\ref{prop:B-random} gives, as $1/(1+o(1))=1+o(1)$,
$1/\sigma_d\le(2+o(1))\,d!\,d\log d$, so $\pi/(2\sigma_d)\le(\pi+o(1))\,d!\,d\log d$ as $d\to\infty$.
\end{proof}

## Claim 1 (Open problem, item (ii); d = 2): check the last sentence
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
height, which Lemma~\ref{lem:two-caps} rules out. For $d=2$ equidistribution would suffice: if the
directions of the lines spanned by $P_n$, counted with multiplicity, become equidistributed modulo $\pi$, then
$\frac1K\sum_F|\ip{u_{H(F)}}v|\to\frac2\pi$ uniformly in $|v|=1$ and Lemma~\ref{lem:bang} gives
$\liminf_nn^2\rho(P_n)\ge\pi$. By averaging over $v$, applied to $k$ lines that lemma never gives more than $\rho(P)\ge\pi/(2k)$; for sets with
no three points collinear $k=K$, so for $d=2$ it cannot give more than $\liminf_nn^2\lambda_2(n)\ge\pi$.


## Claim 2 (Contributions): check that "though only for N=p_d(n) (for all large n) and as d -> infinity" is accurate
Random seeds with the blow-up
(Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give $(2+o(1))\,d\log d$ for the ratio $|A|^d/(d!\,N)$,
the first bound polynomial in $d$ that we know of, though only for $N=p_d(n)$ (for all large $n$) and as $d\to\infty$ (so it does not
answer~\cite[Problem~B.16]{Bajnok}). 

## Claim 3 (inside a proof; e_1, e_2 orthonormal): check the identity and its justification
\emph{The pencil directions.} Define $q_k$ by the formula in the statement for all integers $k$; then $q_{k+K}=-q_k$,
and as $c_{k+K}=-c_k$, the hypothesis gives $|c_k-q_k|\le\alpha$ for all $k\in\Z_{2K}$. For
$v(\theta)=\cos\theta\,e_1+\sin\theta\,e_2$ and reals $a,b,c$ with $\sin(b-a)\ne0$,
\[
  \sin(b-a)\,v(c)=\sin(b-c)\,v(a)+\sin(c-a)\,v(b):
\]
both sides are linear in $(\cos c,\sin c)$ and agree at $c=a$ and $c=b$, and $(\cos a,\sin a)$, $(\cos b,\sin b)$ form a basis of $\R^2$, as
$\sin(b-a)\ne0$. With
$a=k\pi/K$, $b=(k+K-1)\pi/K$ (so $\sin(b-a)=\sin(\pi/K)$) and $c=(k+i)\pi/K$ 