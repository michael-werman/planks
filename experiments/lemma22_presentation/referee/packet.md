# Referee packet: Lemma (Moment-curve clusters)

Notation: $\ball^d$ closed unit ball; $\rho(P)=\max_{x\in\ball^d}\min_{H\in\mathcal H_P}\dist(x,H)$, where $\mathcal H_P$ is the set of hyperplanes through the affinely independent $d$-subsets of $P$; $\lambda_d(n)=\inf\{\rho(P):P\subset\ball^d,|P|=n\}$. The largest gap of finitely many directions mod $\pi$ is the length of the longest arc into which they cut $\R/\pi\Z$ ($\pi$ if all agree).

## Lemma used (proved elsewhere; take as given)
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
  \item for $F$ in a finite nonempty set $\mathcal I$, let $t^F_i,c^F,a^F_i$ (independent of $s$) be as above, with
    $w_F=\sum_ic_i^Fa_i^F\ne0$, and let $\mathcal M^F_s$ be the $j$-flat of the $(t_i^F,sa_i^F)$. Let
    $\Omega\subset\R^d$ be nonempty and compact, and $R_{E_0}(\Omega)=\max_{x\in\Omega}\dist(x,E_0)$.
    Then, as $s\to0$, the covering radius $\max_{x\in\Omega}\min_F\dist(x,\mathcal M^F_s)$ tends to a limit
    that is at most $R_{E_0}(\Omega)\sin\phi_*$ and equals $\sin\phi_*$ for $\Omega=\ball^d$; here
    $\phi_*=\max_{y\in\Sph^{m-1}}\min_F\angle(y,\R w_F)\in[0,\pi/2]$. For $j=d-1$, $\phi_*=G/2$, where $G$ is the
    largest gap of the directions of the $w_F$ mod $\pi$ ($G=\pi$ if the $w_F$ are all parallel).
\end{enumerate}
\end{lemma}

## Lead-in paragraph, statement and proof (to be checked)
By Lemma~\ref{lem:B-lemma2-flats}, the limiting hyperplane of a $d$-subset $F$ of a cluster is determined by one vector
$w_F\in\R^2$: the affine dependency $c^F$ of the base points of $F$, applied to their lifts. To prescribe the directions
of all the $w_F$ at once, we put the base points on a moment curve, whose affine dependencies are spanned by the
divided-difference weights $c^F_k=1/\prod_{l\in F,\,l\ne k}(x_k-x_l)$, and take the lifts $1/(\mathrm i-x_k)$ in
$\mathbb C=\R^2$. The whole construction rests on the partial-fraction identity
\begin{equation}\label{eq:pf}
  \sum_{k\in F}\frac{c^F_k}{\mathrm i-x_k}=\frac1{\prod_{k\in F}(\mathrm i-x_k)}
  =\Bigl(\prod_{k\in F}\sin\theta_k\Bigr)\,e^{-\mathrm i\sum_{k\in F}\theta_k}\qquad(x_k=-\cot\theta_k,\ 0<\theta_k<\pi),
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
$\pi$, then $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{lemma}

By Lemma~\ref{lem:B-lemma2-flats}(ii), as $s\to0$ the hyperplane through the $y_k(s)$, $k\in F$, tends to
$L_{w_F}=E_0\oplus\R(0,w_F)$, where $E_0=\R^{d-2}\times\{0\}$: the hyperplane containing $E_0$ with normal direction
$\frac\pi2-\sum_{k\in F}\theta_k$ in $\{0\}\times\R^2$, as described in Section~\ref{sec:intro-upper}.

\begin{proof}
The $x_k$ are distinct, so the last components $s/(\mathrm i-x_k)$ are; and as $|1/(\mathrm i-x_k)|=\sin\theta_k\le1$,
the choice of $\eta$ gives $|y_k(s)|\le1$ for $s^2\le\frac12$. Fix a $d$-subset $F$, listed in any order; we apply
Lemma~\ref{lem:B-lemma2-flats} with $j=d-1$, base points $t^F_k=\eta(x_k,\dots,x_k^{d-2})$ and lifts $a^F_k=a_k$,
$k\in F$, and with the weights $c^F_k$ ($k\in F$) above. By partial fractions (the first equality holds for
$z\notin\{x_k\}$, the second for $|z|>\max_k|x_k|$),
\[
\frac1{\prod_{k\in F}(z-x_k)}=\sum_{k\in F}\frac{c^F_k}{z-x_k}=\sum_{e\ge0}\Bigl(\sum_{k\in F}c^F_kx_k^e\Bigr)z^{-e-1}.
\]
The left side is $O(|z|^{-d})$, so $\sum_kc^F_kx_k^e=0$ for $0\le e\le d-2$: $c^F$ is an affine dependency of the
$t^F_k$, which affinely span $\R^{d-2}$ (Vandermonde; trivially if $d=2$), so it spans their dependencies. Setting
$z=\mathrm i$ gives~\eqref{eq:pf}, so $w_F=\sum_{k\in F}c^F_ka_k\ne0$ has argument $-\sum_{k\in F}\theta_k$, as
$\prod_{k\in F}\sin\theta_k>0$. So, by Lemma~\ref{lem:B-lemma2-flats}(i),
any $d$ of the $y_k(s)$ are affinely independent; hence $\mathcal H_{P_s}$ is the set of the $\mathcal M^F_s$
(repetitions do not affect $\rho$), and $\rho(P_s)$ is the covering radius of Lemma~\ref{lem:B-lemma2-flats}(iii) with
$\Omega=\ball^d$. The directions of the $w_F$ have largest gap $G$ mod $\pi$ (negation preserves gaps), so
$\rho(P_s)\to\sin(G/2)$, and $\lambda_d(n)\le\rho(P_s)$ gives the last claim.
\end{proof}

