You are refereeing ONE result. Below are its statement and proof, and the definitions and earlier statements it may use (taken as given; do not re-prove them). Check every step adversarially. Report: (1) verdict CORRECT / CORRECT WITH GAPS / INCORRECT; (2) each problem with location, why it is a problem, and a concrete fix (exact replacement text where possible); (3) separately, purely expository suggestions. Use exact arithmetic (Python Fractions/ints, run with `python3 -I -B`) for any arithmetic you verify, and floating point only for exploration (say so). Do not search the web for the paper's author's own papers. Work only from this packet; do not read other files in the repository. Write any scripts you use into the directory of this packet.

# Result to check: Lemma lem:bang (Bang's sign argument)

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

## Result

\begin{lemma}[Bang's sign argument]\label{lem:bang}
If the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ around hyperplanes $H_i=\{\ip{x}{u_i}=m_i\}$, $i=1,\dots,k$ (not necessarily distinct), with $|u_i|=1$ cover $\ball^d$,
then $\eps\cdot\max_{|v|=1}\sum_i|\ip{u_i}{v}|\ge1$ (the maximum exists by continuity and compactness). In particular, $\eps\ge1/k$.
\end{lemma}

\begin{proof}
This is Bang's argument \cite{Bang}. Let $\eps'>\eps$. Bang's weighted sign lemma with all weights equal to $\eps'$
(\cite[Lemma~2.5]{Verreault}, numbered as in arXiv:2203.05540v2) gives signs $\xi_i=\pm1$ such that
% Verreault, arXiv:2203.05540v2 (final version, 22 Oct 2025), Lemma 2.5 = Bang's lemma (signs eps_i with x = sum eps_j w_j u_j
% satisfying |<x,u_i>-m_i| >= w_i); checked 2026-11-30. In v1 it is Lemma 2.6. Published numbering not seen (403).
$x=\eps'\sum_i\xi_iu_i$ satisfies $\dist(x,H_l)=|\ip x{u_l}-m_l|\ge\eps'>\eps$ for every $l$. (To see this, choose $\xi\in\{\pm1\}^k$ maximising
$f(\xi)=|x|^2-2\eps'\sum_i\xi_im_i$, where $x=x(\xi)=\eps'\sum_i\xi_iu_i$; flipping $\xi_l$ changes $f$ by $4\eps'\xi_l(m_l-\ip x{u_l})+4\eps'^2\le0$, so
$\xi_l(\ip x{u_l}-m_l)\ge\eps'$.) So $x$ lies in no closed
$\eps$-slab, and $|x|>1$. With $y=x/|x|$,
\[
1<|x|=\eps'\sum_i\xi_i\ip{u_i}{y}\le\eps'\max_{|v|=1}\sum_i|\ip{u_i}{v}|.
\]
Let $\eps'\downarrow\eps$. The last claim holds as $\sum_i|\ip{u_i}v|\le k$.
\end{proof}

