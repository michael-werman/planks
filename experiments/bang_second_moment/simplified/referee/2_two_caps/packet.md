You are refereeing ONE result. Below are its statement and proof, and the definitions and earlier statements it may use (taken as given; do not re-prove them unless they are marked as part of what you check). Check every step adversarially, including edge cases (dependent d-subsets, coincident hyperplanes, n=d+1, eps close to 1, m_0 near +-1). Report: (1) verdict CORRECT / CORRECT WITH GAPS / INCORRECT; (2) each problem with location, why it is a problem, and a concrete fix (exact replacement text where possible); (3) separately, purely expository suggestions. Use exact arithmetic (Python Fractions/ints, run with `python3 -I -B`) for any arithmetic you verify, and floating point only for exploration (say so). Do not search the web for the paper's author's own papers. Work only from this packet; do not read other files in the repository. Write any scripts you use into the directory of this packet.

# Result to check: Lemma lem:two-caps, together with the 'Localisation' paragraph before it (check both)

Macros: \ball = B (closed unit ball), \Sph = S (unit sphere), \eps = varepsilon, \ip{a}{b} = <a,b>, \R, \Z as usual.

## Definitions

\paragraph{Notation.} We write $\ball^d$ for the closed unit ball, $\Sph^{d-1}$ for the unit sphere and $\Z_N=\Z/N\Z$;
logarithms are natural. For finite $P\subset\R^d$, $\mathcal H_P$ is the set of hyperplanes through the
\emph{independent} (affinely independent) $d$-subsets of $P$; the others are \emph{dependent}. The \emph{covering radius
in} a compact $\Omega$ of affine subspaces $H_1,\dots,H_k$ is $\max_{x\in\Omega}\min_i\dist(x,H_i)$; for $\Omega=\ball^d$ it is
their \emph{covering radius}. For $P\subset\ball^d$ let
\[
  \rho(P)=\max_{x\in\ball^d}\,\min_{H\in\mathcal H_P}\dist(x,H)
\]
with $\rho(P)=\infty$ if $\mathcal H_P$ is empty. The maximum is attained, so $\rho(P)$ is the least $t$ such that the
closed slabs of half-width $t$ around the spanned hyperplanes cover $\ball^d$. Let
$\lambda_d(n)=\inf\{\rho(P):P\subset\ball^d,\ |P|=n\}$ and $K=\binom nd$.

## Given: Lemma lem:bang

\begin{lemma}[Bang's sign argument]\label{lem:bang}
If the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ (not necessarily distinct), with $|u_i|=1$, cover $\ball^d$,
then $\eps\cdot\max_{|v|=1}\sum_i|\ip{u_i}{v}|\ge1$ (the maximum exists by continuity and compactness). In particular, $\eps\ge1/k$.
\end{lemma}

## Conventions

From now on, up to the end of Section~\ref{sec:alld}, $d\ge2$ and $P\subset\ball^d$ is an $n$-point set with
$\eps=\rho(P)<\infty$; $F$ ranges over the $d$-subsets of $P$, and $H(F)$ is the hyperplane of an independent $F$. For
$H\in\mathcal H_P$ write $H=\{\ip x{u_H}=m_H\}$ with $|u_H|=1$.

In the same range, $v$ is as in Lemma~\ref{lem:tilt}, the \emph{height} of $x$ is $t(x)=\ip{x}{v}$, and $t_p=t(p)$ for $p\in P$.

## Given: Lemma lem:tilt

\begin{lemma}[Tilt budget]\label{lem:tilt}
For $P$ and $\eps$ as above, $\eps>0$, and there is a unit vector $v$ with $\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\ge1/\eps$. For such a $v$,
orient each $H$, replacing $(u_H,m_H)$ by $(-u_H,-m_H)$ if needed, so that $\cos\psi_H:=\ip{u_H}v\ge0$ with $\psi_H\in[0,\pi/2]$, call $\gamma_H=1-\cos\psi_H\in[0,1]$
the \emph{tilt} of $H$, and put $\gamma_F=\gamma_{H(F)}$ if $F$ is independent and $\gamma_F=1$ if $F$ is dependent.
Then
\begin{equation}\label{eq:tilt}
\sum_F\gamma_F\le K-\frac1\eps .
\end{equation}
The vector $-v$ has the same property, with the
same $\psi_H$, $\gamma_H$ and $\gamma_F$ (take $-u_H$, $-m_H$ in place of $u_H$, $m_H$).
\end{lemma}

## Result: notation and localisation paragraph (check it)

Let $m_0$ be the mean of the heights $t_p$. For $H\in\mathcal H_P$ put $s_H=\sin\psi_H$ and
$\tau_H=m_H\cos\psi_H$ (the \emph{level} of $H$: the height of its point nearest the centre), and
$\delta_H=m_0-\tau_H$. For a $d$-subset $F$ put $(s_F,\tau_F)=(s_{H(F)},\tau_{H(F)})$ if $F$ is independent and
$(s_F,\tau_F)=(1,0)$ if $F$ is dependent, and $\delta_F=m_0-\tau_F$. We bound
$\sum_H(s_H^2+\delta_H^2)$ from below by covering two caps (Lemma~\ref{lem:two-caps}) and from above through the points
on the hyperplanes (Lemma~\ref{lem:incidences}); the tilt budget then gives Lemma~\ref{lem:second-moment}.

\emph{Localisation.} Let $H\in\mathcal H_P$. If $y\in\ball^d$ and $\dist(y,H)\le\eps$, then
$|t(y)-\tau_H|\le s_H+\eps$; and $|t_p-\tau_F|\le s_F$ for every $d$-subset $F$ and $p\in F$. Indeed, write $u=u_H$,
$a=\cos\psi_H$ and $c_H=m_Hu$, and let $y'=y-(\ip yu-m_H)u\in H$. Then $y'-c_H\perp u$ and
$|y'-c_H|^2=|y|^2-\ip yu^2\le1$, and $|v-au|^2=1-a^2=s_H^2$; so, as $t(c_H)=\tau_H$,
$|t(y')-\tau_H|=|\ip{y'-c_H}{v}|=|\ip{y'-c_H}{v-au}|\le s_H$. Also $|t(y)-t(y')|=a|\ip yu-m_H|\le\eps$. For
independent $F$ and $p\in F$, take $H=H(F)$ and $y=p=y'$; for dependent $F$, $|t_p|\le1$.

## Result: the lemma

\begin{lemma}[Two caps]\label{lem:two-caps}
If $\eps<1$, then $\sum_{H\in\mathcal H_P}(s_H^2+\delta_H^2)>\frac1{6\eps}\bigl(1-\eps^2-2\eps^3\bigr)$.
\end{lemma}

\begin{proof}
Put $L_H=s_H+\delta_H$ and $U_H=s_H-\delta_H$. We show:
for every $j\ge1$ with $(2j-1)\eps<1+m_0$, at least $j$ hyperplanes $H\in\mathcal H_P$ have
$L_H\ge1+m_0-(2j-1)\eps$. Let $0<w<1+m_0-(2j-1)\eps$ (such $w$ exist), let $N_w$ be the number of $H$ with
$L_H\ge w$, and put $R=\frac12(1+m_0-w-\eps)$; then $(j-1)\eps<R<1$, as $m_0\le1$ and $w,\eps>0$. The ball
$Q=\{x:|x+(1-R)v|\le R\}$ lies in $\ball^d$, and $t(x)\le2R-1=m_0-w-\eps$ for $x\in Q$. If $y\in Q$ is within $\eps$ of
some $H$ with $L_H<w$, then, by localisation, $t(y)\ge\tau_H-s_H-\eps=m_0-L_H-\eps>m_0-w-\eps$, which is impossible.
So the closed $\eps$-slabs around the $N_w$ hyperplanes with $L_H\ge w$ cover $Q$. The map $x\mapsto(x+(1-R)v)/R$
takes $Q$ onto $\ball^d$ and these slabs to slabs of half-width $\eps/R$, so Lemma~\ref{lem:bang} gives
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
