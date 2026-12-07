You are refereeing ONE result. Below are its statement and proof, and the definitions and earlier statements it may use (taken as given; do not re-prove them). Check every step adversarially, including edge cases. Report: (1) verdict CORRECT / CORRECT WITH GAPS / INCORRECT; (2) each problem with location, why it is a problem, and a concrete fix (exact replacement text where possible); (3) separately, purely expository suggestions. Use exact arithmetic (Python Fractions/ints, run with `python3 -I -B`) for any arithmetic you verify, and floating point only for exploration (say so). Do not search the web for the paper's author's own papers. Work only from this packet; do not read other files in the repository. Write any scripts you use into the directory of this packet.

# Result to check: Proposition prop:alld, and the paragraph after it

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

## Given: Lemma lem:second-moment

\begin{lemma}[Second moments]\label{lem:second-moment}
With $P$ and $\eps$ as above, let $n>d$ and $\theta=\frac{n-d}{n(d-1)}$. Then
\begin{equation}\label{eq:second-moment}
K\eps-\frac1{K\eps}>\frac{1-\eps^2-2\eps^3}{6(2+\theta)}.
\end{equation}
\end{lemma}

## Result

\begin{proposition}\label{prop:alld}
For all $n>d\ge2$, $\binom nd\lambda_d(n)\ge1+\frac1{45}$. Hence, as $n^d\ge d!\binom nd$,
$n^d\lambda_d(n)\ge\frac{46}{45}\,d!$.
\end{proposition}

\begin{proof}
Let $P\subset\ball^d$ be an $n$-point set with $\eps=\rho(P)<\infty$ (otherwise there is nothing to prove); then
$\eps>0$ by Lemma~\ref{lem:tilt}. Suppose that $K\eps<\frac{46}{45}$. As $K=\binom nd\ge d+1\ge3$, $\eps<r:=\frac{46}{135}$;
and $\theta=\frac{n-d}{n(d-1)}<\frac1{d-1}\le1$. As $x\mapsto x-1/x$ is increasing and $1-x^2-2x^3$ is decreasing
for $x>0$, and $1-r^2-2r^3=\frac{1980043}{2460375}>0$, Lemma~\ref{lem:second-moment} gives
\[
\frac{91}{2070}=\frac{46}{45}-\frac{45}{46}>K\eps-\frac1{K\eps}>\frac{1-\eps^2-2\eps^3}{6(2+\theta)}
>\frac{1-r^2-2r^3}{18}=\frac{1980043}{44286750},
\]
which is false, as $91\cdot44286750<1980043\cdot2070$. So $K\eps\ge\frac{46}{45}$, and taking the infimum over $P$
gives the claim. The arithmetic is confirmed in exact arithmetic by \nolinkurl{check_one_case.py} in
\href{https://github.com/michael-werman/planks/tree/main/certificates/second_moment}{\nolinkurl{certificates/second_moment/}}
(Section~\ref{sec:comp}).
\end{proof}

## Paragraph after the proof (also check it; the claim 'gives more for larger d or n' refers to using the exact theta and K in the same lemma)


The same comparison fails for $\frac1{44}$ in place of $\frac1{45}$. With the exact values of $\theta$ and $K$ the
lemma gives more for larger $d$ or $n$; as $n\to\infty$, $\theta\to\frac1{d-1}$ and, if $K\eps$ stays bounded,
$\eps\to0$, so Lemma~\ref{lem:second-moment} gives the following.
