You are refereeing ONE result. Below are its statement and proof, and the definitions and earlier statements it may use (taken as given; do not re-prove them). Check every step adversarially. Report: (1) verdict CORRECT / CORRECT WITH GAPS / INCORRECT; (2) each problem with location, why it is a problem, and a concrete fix (exact replacement text where possible); (3) separately, purely expository suggestions. Use exact arithmetic (Python Fractions/ints, run with `python3 -I -B`) for any arithmetic you verify, and floating point only for exploration (say so). Do not search the web for the paper's author's own papers. Work only from this packet; do not read other files in the repository. Write any scripts you use into the directory of this packet.

# Result to check: Corollary cor:bang-large-n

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

Up to the end of Section~\ref{sec:alld}, $v$ is as in Lemma~\ref{lem:tilt}, and $\pm v$ are the \emph{poles}. The \emph{height} of $x$ is $t(x)=\ip{x}{v}$. For $p\in P$ write $t_p=t(p)$.

## Given: Lemma lem:second-moment

\begin{lemma}[Second moments]\label{lem:second-moment}
With $P$ and $\eps$ as above, let $n>d$ and $\theta=\frac{n-d}{n(d-1)}$. Then
\begin{equation}\label{eq:second-moment}
K\eps-\frac1{K\eps}>\frac{1-\eps^2-2\eps^3}{6(2+\theta)}.
\end{equation}
\end{lemma}

## Note: 'P as in the proof of Proposition prop:alld' refers to this sentence of that proof

Let $P\subset\ball^d$ be an $n$-point set with $\eps=\rho(P)<\infty$ (otherwise there is nothing to prove); then $\eps>0$.

## Sentence before the corollary


The next fractions fail one of these comparisons: $\frac1{35}$ for $d=2$, $n\ge5$; $\frac1{29}$ for $n\ge d+2$; and
$\frac1{25}$ and $\frac1{24}$ in the last two cases. As $n\to\infty$, $\theta\to\frac1{d-1}$, and $\eps\to0$ when $K\eps$
stays bounded:

## Result

\begin{corollary}\label{cor:bang-large-n}
For $d\ge2$, $\liminf_nn^d\lambda_d(n)/d!\ge\kappa_d$, where $\kappa_d>1$ is defined by
$\kappa_d-\frac1{\kappa_d}=\frac{d-1}{6(2d-1)}$. So $\kappa_2=\frac{1+\sqrt{1297}}{36}>1+\frac1{36}$, and $\kappa_d$
increases to $\frac{1+\sqrt{577}}{24}>1+\frac1{24}$ as $d\to\infty$.
\end{corollary}

\begin{proof}
Fix $d$, let $n>d$ with $K\ge4$, and let $P$ be as in the proof of Proposition~\ref{prop:alld}. If $K\eps<2$, then
$\eps<2/K$, so $1-\eps^2-2\eps^3>1-4K^{-2}-16K^{-3}>0$, and, by Lemma~\ref{lem:second-moment} and
$\theta<\frac1{d-1}$, $K\eps-\frac1{K\eps}>\frac{(1-4K^{-2}-16K^{-3})(d-1)}{6(2d-1)}$. So $K\lambda_d(n)$ is at least
the minimum of $2$ and the root $\ge1$ of $x-\frac1x=\frac{(1-4K^{-2}-16K^{-3})(d-1)}{6(2d-1)}$, which tends to $\kappa_d<2$ as $n\to\infty$;
and $n^d\lambda_d(n)/d!\ge K\lambda_d(n)$. The values follow from
$\kappa_d=\frac12\bigl(g+\sqrt{g^2+4}\bigr)$ with $g=\frac{d-1}{6(2d-1)}$, which increases to $\frac1{12}$; for $d=2$,
$g=\frac1{18}$, and $\frac{1+\sqrt{1297}}{36}>\frac{37}{36}$ as $\sqrt{1297}>36$; similarly
$\frac{1+\sqrt{577}}{24}>\frac{25}{24}$ as $\sqrt{577}>24$.
\end{proof}
