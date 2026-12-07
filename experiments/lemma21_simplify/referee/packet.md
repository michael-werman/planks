# Referee packet: Lemma (Clusters shrinking towards a flat), parts (i) and (ii)

Notation: $\ball^d$ closed unit ball, $\dist$ Euclidean distance, $\norm{\cdot}$ operator norm, $\R^0$ a point. Part (iii) of the statement is given for context only; its proof is not under review (it uses (ii)).

## Statement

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

## Proof of (i) and (ii) (to be checked)

(i) and (ii). The map $\lambda\mapsto\sum_i\lambda_it_i$ takes $\Lambda=\{\lambda\in\R^{j+1}:\sum_i\lambda_i=0\}$
onto $\R^{j-1}$, with kernel $\R c$; let $T:\R^{j-1}\to\Lambda$ be a linear right inverse, and put
$C(u)=\sum_iT(u)_ia_i\in\R^m$. Every $\lambda\in\Lambda$ is $T(u)+\kappa c$ with $u=\sum_i\lambda_it_i$, and then
$\sum_i\lambda_iy_i=(u,sC(u)+s\kappa w)$. So the direction space $\{\sum_i\lambda_iy_i:\lambda\in\Lambda\}$ of the
affine hull of the $y_i$ is the image of the linear map
\[
  B_s:\R^{j-1}\times\R\to\R^d,\qquad B_s(u,\mu)=(u,\mu w+sC(u)),
\]
which is injective as $w\ne0$. So this direction space has dimension $j$, which is (i), and
$\mathcal M_s=y_0+B_s(\R^j)$, while $L_w=p+B_0(\R^j)$ with $p=(t_0,0)$. As $s\to0$, $B_s\to B_0$, which is
injective, so the orthogonal projector $\Pi_s=B_s(B_s^{\mathsf T}B_s)^{-1}B_s^{\mathsf T}$ onto $B_s(\R^j)$ tends to
$\Pi_0$; and $y_0\to p$. As $(I-\Pi_s)(x-y_0)-(I-\Pi_0)(x-p)=(\Pi_0-\Pi_s)(x-y_0)+(I-\Pi_0)(p-y_0)$ and
$\norm{I-\Pi_0}\le1$, for $|x|\le R$
\[
  |\dist(x,\mathcal M_s)-\dist(x,L_w)|=\bigl||(I-\Pi_s)(x-y_0)|-|(I-\Pi_0)(x-p)|\bigr|
  \le\norm{\Pi_s-\Pi_0}(R+|y_0|)+|y_0-p|\to0 .
\]
