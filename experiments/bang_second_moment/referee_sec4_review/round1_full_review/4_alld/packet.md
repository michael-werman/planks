You are refereeing ONE result. Below are its statement and proof, and the definitions and earlier statements it may use (taken as given; do not re-prove them). Check every step adversarially. Report: (1) verdict CORRECT / CORRECT WITH GAPS / INCORRECT; (2) each problem with location, why it is a problem, and a concrete fix (exact replacement text where possible); (3) separately, purely expository suggestions. Use exact arithmetic (Python Fractions/ints, run with `python3 -I -B`) for any arithmetic you verify, and floating point only for exploration (say so). Do not search the web for the paper's author's own papers. Work only from this packet; do not read other files in the repository. Write any scripts you use into the directory of this packet.

# Result to check: Proposition prop:alld, and the sentence after it about the next fractions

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

## Result

\begin{proposition}\label{prop:alld}
Let $n>d\ge2$. Then $\binom nd\lambda_d(n)$ is at least $1+\frac1{36}$, at least $1+\frac1{30}$ if $d\ge3$, at least
$1+\frac1{26}$ if $d\ge8$, and at least $1+\frac1{25}$ if $d\ge11$. Hence, as $n^d\ge d!\binom nd$,
$n^d\lambda_d(n)/d!$ satisfies the same bounds.
\end{proposition}

\begin{proof}
Let $P\subset\ball^d$ be an $n$-point set with $\eps=\rho(P)<\infty$ (otherwise there is nothing to prove); then
$\eps>0$. Let $c>0$, $\bar\theta\ge\theta$ and $r\in(0,1)$ with $K\ge(1+c)/r$ and
\begin{equation}\label{eq:alld-crit}
6(2+\bar\theta)\Bigl((1+c)-\frac1{1+c}\Bigr)\le1-r^2-2r^3;
\end{equation}
so $1-r^2-2r^3>0$. If $K\eps<1+c$, then $\eps<r$, and, as $x\mapsto x-1/x$ is increasing and $1-x^2-2x^3$ is
decreasing for $x>0$, Lemma~\ref{lem:second-moment} gives
\[
(1+c)-\frac1{1+c}>K\eps-\frac1{K\eps}>\frac{1-r^2-2r^3}{6(2+\theta)}\ge\frac{1-r^2-2r^3}{6(2+\bar\theta)},
\]
contradicting~\eqref{eq:alld-crit}. So $K\eps\ge1+c$. We use $\theta=\frac{n-d}{n(d-1)}<\frac1{d-1}$, and $\theta=\frac1{(d+1)(d-1)}$ if $n=d+1$. The cases,
each an exact comparison of rationals, are:
\begin{center}
\small
\begin{tabular}{@{}lcccc@{}}
\toprule
Case & $c$ & $\bar\theta$ & $K\ge$ & $r$\\
\midrule
$d=2$, $n=3$ & $1/36$ & $1/3$ & $3$ & $37/108$\\
$d=2$, $n=4$ & $1/36$ & $1/2$ & $6$ & $37/216$\\
$d=2$, $n\ge5$ & $1/36$ & $1$ & $10$ & $37/360$\\
$d\ge3$, $n=d+1$ & $1/30$ & $1/8$ & $4$ & $31/120$\\
$d\ge3$, $n\ge d+2$ & $1/30$ & $1/2$ & $10$ & $31/300$\\
$d\ge8$ & $1/26$ & $1/7$ & $9$ & $3/26$\\
$d\ge11$ & $1/25$ & $1/10$ & $12$ & $13/150$\\
\bottomrule
\end{tabular}
\end{center}
Here $K\ge d+1$, and $K\ge\binom{d+2}2\ge10$ if $n\ge d+2$; for $d\ge3$, the bound $1+\frac1{36}$ follows from $1+\frac1{30}$. Taking the infimum over $P$ gives the bounds on
$\binom nd\lambda_d(n)$, and those on $n^d\lambda_d(n)/d!$ follow as $n^d\ge d!\binom nd$. The comparisons are
confirmed in exact arithmetic by \nolinkurl{check_second_moment.py} in
\href{https://github.com/michael-werman/planks/tree/main/certificates/second_moment}{\nolinkurl{certificates/second_moment/}}
(Section~\ref{sec:comp}).
\end{proof}

## Sentence after the proof (also check it)


The next fractions fail one of these comparisons: $\frac1{35}$ for $d=2$, $n\ge5$; $\frac1{29}$ for $n\ge d+2$; and
$\frac1{25}$ and $\frac1{24}$ in the last two cases. As $n\to\infty$, $\theta\to\frac1{d-1}$, and $\eps\to0$ when $K\eps$
stays bounded:
