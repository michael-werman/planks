You are refereeing ONE result. Below are its statement and proof, and the definitions and earlier statements it may use (taken as given; do not re-prove them). Check every step adversarially, including edge cases. Report: (1) verdict CORRECT / CORRECT WITH GAPS / INCORRECT; (2) each problem with location, why it is a problem, and a concrete fix (exact replacement text where possible); (3) separately, purely expository suggestions. Use exact arithmetic (Python Fractions/ints, run with `python3 -I -B`) for any arithmetic you verify, and floating point only for exploration (say so). Do not search the web for the paper's author's own papers. Work only from this packet; do not read other files in the repository. Write any scripts you use into the directory of this packet.

# Result to check: The Barrier Theorem (both parts) and Corollary cor:barrier, proved together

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

## Given: Proposition prop:nearcentral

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

## Statement: Barrier Theorem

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

## Result: Corollary cor:barrier and the joint proof

\begin{corollary}[A further barrier bound]\label{cor:barrier}
Let $d\ge2$, let $n_i\to\infty$, and let $P_i\subset\ball^d$ be $n_i$-point sets. If, for every $\eta>0$, at most
$o(n_i^d)$ spanned hyperplanes of $P_i$ are farther than $\eta$ from the centre and, for some $c\in(0,1)$, at most
$o(n_i^{d/2})$ are farther than $1-c$, then $\liminf_{i\to\infty}n_i^d\rho(P_i)\ge\frac\pi2\,d!$.
\end{corollary}

\begin{proof}[Proof of the Barrier Theorem and Corollary~\ref{cor:barrier}]
Write $\eps_i=\rho(P_i)$ and $f_i=f_{\eps_i}$. When $\eps_i<1$ we apply Proposition~\ref{prop:nearcentral} to
$\mathcal H_{P_i}$ and split its sum according to the distances of the hyperplanes from the centre.

\emph{Barrier Theorem~(a).} Pass to a subsequence with $\eps_i\to\eps_*=\liminf\eps_i$, and assume
$\eps_*<1$ (otherwise there is nothing to prove). For large $i$, $\eps_i<1-\delta_i$, so each of the at most $K$
terms is at most $f_i(\delta_i)\ge0$, and $Kf_i(\delta_i)=K[\arccos(\delta_i-\eps_i)-\arccos(\delta_i+\eps_i)]\ge\pi$. The
bracket tends to $\arccos(-\eps_*)-\arccos\eps_*=2\arcsin\eps_*$, so $\eps_*\ge\sin(\pi/(2K))$.

\emph{Barrier Theorem~(b).} Let $K_i=\binom{n_i}d$, let $h_i$ be the number of spanned hyperplanes of $P_i$
farther than $\delta$ from the centre, and let $C_*=\liminf_in_i^d\eps_i$, assumed finite; along a subsequence
$n_i^d\eps_i\to C_*$, so $n_i^d\eps_i\le C_*+1$ for large $i$. Then $\eps_i\to0$, so $\eps_i<1-\delta$ for large $i$.
The at most $K_i$ terms of hyperplanes within $\delta$ of the centre are at most $f_i(\delta)\ge0$, the $h_i$ others at most
$2\arcsin\sqrt{\eps_i}$, so $K_i[\arccos(\delta-\eps_i)-\arccos(\delta+\eps_i)]+h_i\cdot2\arcsin\sqrt{\eps_i}\ge\pi$. As
$2\arcsin y\le\pi y$ for $0\le y\le1$, the second term is at most $\pi h_i\sqrt{C_*+1}\,n_i^{-d/2}\to0$. By the mean
value theorem, the bracket is $2\eps_i/\sqrt{1-y_i^2}$ with $y_i$ between $\delta\pm\eps_i$, so
$n_i^d\eps_i\ge(n_i^d/K_i)\,\frac\pi2\sqrt{1-y_i^2}\,\bigl(1-h_i\cdot2\arcsin\sqrt{\eps_i}/\pi\bigr)\to\frac\pi2\sqrt{1-\delta^2}\,d!$, and $C_*$ is at least
this. This is the bound under the first hypothesis. Under the second, a spanned hyperplane farther than $\delta$ from
the centre contains only points farther than $\delta$, so it is spanned by $d$ of these $a_i=o(\sqrt{n_i})$ points;
there are at most $\binom{a_i}d\le a_i^d/d!=o(n_i^{d/2})$ such hyperplanes, so the first hypothesis holds. Under the
third, for any $\delta'\in(\delta,1)$ and large $i$ no spanned hyperplane is farther than $\delta'$, so the first
hypothesis holds with $\delta'$ and the bound holds with $\delta'$; let $\delta'\downarrow\delta$. Finally, if, for every
$\delta\in(0,1)$, one of the hypotheses holds, the bound holds for every such $\delta$; let $\delta\to0$.

\emph{Corollary~\ref{cor:barrier}.} Define $K_i$, $C_*$ (assumed finite, so $n_i^d\eps_i\le C_*+1$ and $\eps_i\to0$) and the subsequence as in~(b) (they do not depend on
$\delta$), and fix $\eta\in(0,1-c)$. For large $i$, $\eps_i<c/2$; so $\eps_i<1-\eta$ and $1-c\in[0,1-\eps_i]$. Split
the hyperplanes into three classes: within $\eta$ of the centre (at most $K_i$, terms at most $f_i(\eta)$); at distance
in $(\eta,1-c]$ (at most $h_i'$, the number of spanned hyperplanes farther than $\eta$, which is $o(n_i^d)$; terms $f_i(\dist(0,H))\le f_i(1-c)$, as $f_i$ is nondecreasing on
$[0,1-\eps_i]$); farther than $1-c$ (at most $h_i''=o(n_i^{d/2})$, terms at most $2\arcsin\sqrt{\eps_i}$). As $f_i\ge0$ on $[0,1-\eps_i]$, $\pi\le K_if_i(\eta)+h_i'f_i(1-c)+h_i''\cdot2\arcsin\sqrt{\eps_i}$. By the mean value theorem,
$f_i(1-c)=2\eps_i/\sqrt{1-y^2}$ for some $y$ between $1-c\pm\eps_i$; as $\eps_i<c/2$ and $c<1$, $-(1-c/2)<1-\frac32c<y<1-c/2$,
so $f_i(1-c)\le2\eps_i/\sqrt{1-(1-c/2)^2}$, and the middle term is $o(n_i^d)\cdot O(n_i^{-d})\to0$, and the last term tends
to $0$ as in~(b). So, as in~(b) with $\eta$ in place of $\delta$, $C_*\ge\frac\pi2\sqrt{1-\eta^2}\,d!$; let
$\eta\downarrow0$.
\end{proof}
