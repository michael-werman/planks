# Referee packet: claims changed in the fifth review

Paper on planks centred on spanned hyperplanes. For each claim, check that the text is correct and accurately worded,
taking the other given statements as proved. Lemmas cited but not given may be taken as proved as stated in the text.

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



## Claim 1: Corollary (Simplices) and its proof (wording of statement and proof changed)

\begin{corollary}[Simplices]\label{cor:simplex}
For every $d\ge2$ there are $(d+1)$-point sets $P_s\subset\ball^d$ ($0<s\le1/\sqrt2$), affinely independent, whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre, and with $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$. Hence
$\lambda_d(d+1)\le\sin(\pi/(2(d+1)))$.
\end{corollary}
Take $\theta_k=(k-\frac12)\pi/(d+1)$, $k=1,\dots,d+1$, in Lemma~\ref{lem:B-moment}. The sum over the $d$-subset that
omits $l$ is $\bar\theta-\theta_l$, with $\bar\theta=\sum_k\theta_k$, so the $d+1$ sums are consecutive at spacing $\pi/(d+1)$ and span an arc of length $d\pi/(d+1)$; mod $\pi$ all $d+1$
gaps are $\pi/(d+1)$, and $G=\pi/(d+1)$. Hence $\rho(P_s)\to\sin(\pi/(2(d+1)))<1$, and each spanned hyperplane passes within a distance $\delta(s)=\max_F\dist(0,\mathcal M^F_s)\to0$ of the centre,
as $\dist(0,\mathcal M^F_s)\to\dist(0,L_{w_F})=0$ by Lemma~\ref{lem:B-lemma2-flats}(ii) at $x=0$.
For small $s$, $P_s$ does not lie in a hyperplane $H_0$: otherwise every $d$ of its points span $H_0$ (any $d$ of them are affinely independent by Lemma~\ref{lem:B-moment}), so
$\mathcal H_{P_s}=\{H_0\}$ and $\rho(P_s)=1+\dist(0,H_0)\ge1$. So $P_s$ is affinely independent for small $s$, hence for
all $s$, as the invertible linear map $(u,v)\mapsto(u,(s'/s)v)$ of $\R^{d-2}\times\R^2$ sends $y_k(s)$ to $y_k(s')$.


### Context (take as given)

\begin{lemma}[Moment-curve clusters]\label{lem:B-moment}
Let $d\ge2$, $n\ge d$, and let $\theta_1,\dots,\theta_n\in(0,\pi)$ be distinct; put $x_k=-\cot\theta_k$. Identify
$\mathbb C$ with $\R^2$, fix $\eta>0$ with $\eta^2|(x_k,\dots,x_k^{d-2})|^2<\frac12$ for every $k$, and for $s>0$ put
\[
y_k(s)=\bigl(\eta\cdot(x_k,\dots,x_k^{d-2}),\,s/(\mathrm i-x_k)\bigr)\in\R^{d-2}\times\R^2
\]
(the factor $\R^{d-2}$ is absent if $d=2$). For $0<s\le1/\sqrt2$ the $y_k(s)$ are $n$ distinct points of $\ball^d$; let
$P_s$ be the set of these points. Any $d$ of them are affinely independent, and for each $d$-subset
$F$, with weights $c^F_k$, base points $\eta(x_k,\dots,x_k^{d-2})$ and lifts $a_k=1/(\mathrm i-x_k)$ ($k\in F$) in
Lemma~\ref{lem:B-lemma2-flats}, the direction of $w_F$ is $-\sum_{k\in F}\theta_k$ mod $\pi$.
If the sums $\sum_{k\in F}\theta_k$ over the $d$-subsets $F$ have largest gap $G$ mod
$\pi$ (Section~\ref{sec:intro-upper}), then $\rho(P_s)\to\sin(G/2)$ as $s\to0$; in particular $\lambda_d(n)\le\sin(G/2)$.
\end{lemma}

## Claim 2: the paragraph after the Barrier Theorem (contraposition with eta_0)

\paragraph{The near-central barrier.} The conjectured bounds hold for \emph{near-central} sequences of point sets,
whose spanned hyperplanes all tend to the centre.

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

Part~(a) follows from the zone theorem by compactness; we derive both parts from a covering theorem of Glazyrin,
Karasev and Polyanskii~\cite[Corollary~1.15]{GKP} via Proposition~\ref{prop:nearcentral} (Section~\ref{sec:barrier}). So
near-central configurations cannot beat either conjectured bound in the limit (for $(d+1)$-point configurations, and
as $n\to\infty$, respectively). By contraposition, for every $\eps_0>0$ there is $\eta_0=\eta_0(d,\eps_0)>0$ such that every configuration with
$\rho(P)\le\sin(\pi/(2(d+1)))-\eps_0$ and $n=d+1$, or with $n>d$ and $n^d\rho(P)\le\frac\pi2\,d!-\eps_0$, has a spanned hyperplane
at distance at least $\eta_0$ from the centre. In the second case this uses~(a) for bounded $n$, as
$n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ for $n>d$ (by $\sin x\ge x-x^3/6$, $\binom nd\ge n$ and
$n^d\ge\frac n{n-1}\,d!\binom nd$, with $n\pi^2\le24n^2\le24\binom nd^2$), and~(b) for $n\ge n_0(d,\eps_0)$, where (after decreasing $\eta_0$ if necessary) there are even at least $cn^{d/2}$ such hyperplanes,
with $c=c(d,\eps_0)>0$.



## Claim 3: Section 4 opening paragraph (what Lemma incidences shows)

\section{Lower bounds}\label{sec:lower}

This section proves lower bounds for all $n>d$, simplices included; Section~\ref{sec:simplices} treats simplices
in more detail. Bang's sign argument (Lemma~\ref{lem:bang}) gives a unit vector $v$ such that, when $K\eps$ is close
to $1$, the normals of the spanned hyperplanes are, in total, nearly parallel to $v$: their tilts, summed over $d$-subsets, are at most $K-1/\eps$
(Lemma~\ref{lem:tilt}). We then compare two second moments (Section~\ref{sec:alld}). As the spanned hyperplanes pass
through the points and are nearly orthogonal to $v$, the levels of the hyperplanes stay close, in mean square, to the
mean height of the points (heights $t_p=\ip pv$; Lemma~\ref{lem:incidences}). But Bang's bound, applied to balls in the
parts of $\ball^d$ below and above that level, needs many hyperplanes that are tilted or whose levels are far from it
(Lemma~\ref{lem:two-caps}). Comparing the two (Lemma~\ref{lem:second-moment}) gives $K\lambda_d(n)\ge1+\frac1{45}$ for all $d$ and $n$
(Proposition~\ref{prop:alld}) and, as $n\to\infty$, the constant $\kappa_d$ of Corollary~\ref{cor:bang-large-n}.
Section~\ref{sec:barrier} treats near-central configurations.



### Context (take as given)

\begin{lemma}[Incidences]\label{lem:incidences}
With $P$, $\eps$ and $v$ as above, let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then $\sum_F\delta_F^2\le(1+\theta_{n,d})\sum_Fs_F^2$.
\end{lemma}

## Claim 4: Section 5.3 summary of the computer proof, and the tests of Appendix C

\subsection{The exact value for \texorpdfstring{$d=3$}{d=3}}\label{sec:tetra}

\begin{theorem}\label{thm:tetra}
Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with Corollary~\ref{cor:simplex},
$\lambda_3(4)=\sin(\pi/8)$, and
Conjecture~\ref{conj:simplex} holds for $d=3$.
\end{theorem}

The proof (Appendix~\ref{app:tetra}) is computer-assisted. As $\rho(P)$ depends only on the four facet planes, each
given by a unit normal and an offset (three parameters), and orthogonal maps remove three of the twelve, a normalised
tetrahedron corresponds to a point of a box $D\subset\R^9$ (the four offsets, the first stereographic coordinate of the second facet normal, and both
stereographic coordinates of the third and fourth; the first normal is $e_3$). We cover
$D$ by boxes, each certified in exact rational arithmetic by one of five tests: three (DOM, ORD, INF) show that every point of the box violates
(N), one of (O1)--(O3), or (F) of Appendix~\ref{app:tetra}, respectively, and two show $\rho\ge\sin(\pi/8)$, by a witness point or by
Lemma~\ref{lem:caps}. Near the pencil the search relies on the latter test. At the extremal pencil $\rho=\sin(\pi/8)$ exactly, so a
witness point has no margin there to absorb the variation of the planes over a box. But
Lemma~\ref{lem:caps} asks for inequalities between the normals and offsets of the planes, not for a point, and~\eqref{eq:caps-G} holds
there, for the labelling with $c_k=q_k:=\cos(k\pi/4)\,e_1+\sin(k\pi/4)\,e_2$ ($k\in\Z_8$, as in Proposition~\ref{prop:window}) and $t_k=s$, with slack $\sqrt2\sin(\pi/8)$ for
$(\gamma,\gamma')=(\sqrt2,1)$ if $j=k+1$ and $(1,\sqrt2)$ if $j=k+2$, as in the proof of Proposition~\ref{prop:window}
with $K=4$; so, by continuity, the test WIN of Appendix~\ref{app:tetra}, which applies Lemma~\ref{lem:caps}, succeeds on every
small enough box near the pencil. No region needs a separate argument.


### Context (take as given)

\item[DOM:] $\min_Qa_3^2+\min_Qb_3^2>1$, or the same for $(a_4,b_4)$. Then (N) fails on $Q$.
  \item[ORD:] $|\ip{u_i^0}{u_j^0}|+r_i+r_j<(1-\bar a^2)/(1+\bar a^2)$ for some pair $\{i,j\}\ne\{1,2\}$, where
    $\bar a=\max_Qa_2$; or $\min_Q|m_2|>\max_Qm_1$; or $\max_Q|m_3|<\min_Q|m_4|$. Then (O1), (O2) or (O3) fails on
    $Q$: for unit vectors, $\bigl||\ip uv|-|\ip{u^0}{v^0}|\bigr|\le|\ip{u-u^0}v|+|\ip{u^0}{v-v^0}|\le|u-u^0|+|v-v^0|$, and
    $(1-a^2)/(1+a^2)$ decreases on $[0,1]$.
  \item[INF:] for some triple $T$ of indices and some rationals $\xi_l$ ($l\in T$),
    $\sum_{l\in T}(\xi_lm_l^0-|\xi_l|h_{m_l})>|\sum_{l\in T}\xi_lu_l^0|+\sum_{l\in T}|\xi_l|r_l$. Then
    (F) fails on $Q$: a common point $y\in\ball^3$ of the three planes would give
    $\sum\xi_lm_l=\ip y{\sum\xi_lu_l}\le|\sum\xi_lu_l|$, whereas
    $\sum\xi_lm_l\ge\sum(\xi_lm_l^0-|\xi_l|h_{m_l})>|\sum\xi_lu_l^0|+\sum|\xi_l|r_l\ge|\sum\xi_lu_l|$.
    (One $\xi_l$ may vanish; then two of the planes have no common point in $\ball^3$.)
  \item[WIT:] for some $x\in\ball^3$ with rational coordinates ($|x|\le1$ checked exactly), $|\ip x{u_i^0}-m_i^0|-h_{m_i}-|x|r_i\ge s$ for $i=1,\dots,4$. Then, as
    $|\ip x{u_i}-m_i|\ge|\ip x{u_i^0}-m_i^0|-|x|\,|u_i-u_i^0|-|m_i-m_i^0|$,
    $\dist(x,H_i)\ge s$ for all $i$ at every point of $Q$, so $\rho\ge s$ on $Q$.
  \item[WIN:] $\max_Q|m_i|\le\frac35$ for all $i$, and for some labelling $(\iota,\zeta)$ as in Lemma~\ref{lem:caps}
    (with $K=4$ and $s=\sin(\pi/8)$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b); the labelling is fixed for the whole box) and every $k\in\Z_8$ and $j\in\{k+1,k+2\}$ there are $\gamma,\gamma'\ge0$ with
    \[
      \gamma(t_k^0-\tilde h_k-\tilde r_k)+\gamma'(t_{k+3}^0-\tilde h_{k+3}-\tilde r_{k+3})-|c_j^0-\gamma c_k^0-\gamma'c_{k+3}^0|
      \ \ge\ t_j^0+\tilde h_j+\tilde r_j ,
    \]
    where $\tilde h_k=h_{m_{\iota(k)}}$, $\tilde r_k=r_{\iota(k)}$, and $c_k^0,t_k^0$ are $c_k,t_k$ at $p^0$. As
    $t_k\ge t_k^0-\tilde h_k$, $t_j\le t_j^0+\tilde h_j$ and
    $|c_j-\gamma c_k-\gamma'c_{k+3}|\le|c_j^0-\gamma c_k^0-\gamma'c_{k+3}^0|+\tilde r_j+\gamma\tilde r_k+\gamma'\tilde r_{k+3}$,
    condition~\eqref{eq:caps-G} of Lemma~\ref{lem:caps} then holds at every point of $Q$ (with the same $\gamma,\gamma'$),
    so $\rho\ge s$ on $Q$.
\end{itemize}

\emph{The computation.} The program bisects $D$ at exact dyadic midpoints (coordinates in $2^{-50}\Z$) until every box
is certified. A box all of whose sides are below $2^{-30}$ is not split; such an uncertified box would make the run fail, and none
occurred (in fact no box with all sides below $2^{-5}$ was split). The proof uses only that the run ended with every box certified, not any argument for why it does
(Section~\ref{sec:tetra} explains why the extremal pencil is no obstruction). Floating-point
arithmetic only chooses the coordinate to bisect, which test to try, and its data ($x$, $\xi$, the labelling and $\gamma,\gamma'$); every test is
then checked in exact rational arithmetic (Python integers and fractions), with square roots and $s$ replaced by
rational bounds (less than $10^{-30}$ apart for $s$), each taken in the safe direction for the sign of its net coefficient. A
proposal that fails the exact check leads to a further bisection. The certified boxes are the leaves of the bisection
tree of $D$, so they cover $D$, with disjoint interiors.



## Claim 5: Theorem flats (b) and the end of its proof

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

### Context (take as given)

\begin{proof}[Proof of Theorem~\ref{thm:flats}(b) and the order]
By Proposition~\ref{prop:flats-constr} in Appendix~\ref{app:flats}, $\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\,\vartheta_M$
for $M\ge2$, with $n_M=m(j+1)M^{m-1}$ and $\vartheta_M=\sqrt{m-1}/(M^{j+1}-1)$. For large $n$ let
$M=\lfloor(n/(m(j+1)))^{1/(m-1)}\rfloor\ge2$; then $n_M\le n$, so $\lambda^{(j)}_\Omega(n)\le R_j(\Omega)\vartheta_M$, as
$\lambda^{(j)}_\Omega$ is nonincreasing. Since $\lfloor y\rfloor/y\to1$ as $y\to\infty$, $M\sim(n/(m(j+1)))^{1/(m-1)}$, and as $m-1=d-j$,
$n^{(j+1)/(d-j)}\vartheta_M\to\sqrt{d-j}\,(m(j+1))^{(j+1)/(d-j)}=U_{d,j}$. Hence
$\limsup_nn^{(j+1)/(d-j)}\lambda^{(j)}_\Omega(n)\le U_{d,j}R_j(\Omega)$. With (a) and $\binom n{j+1}\le n^{j+1}/(j+1)!$ this gives $\lambda^{(j)}_\Omega(n)=\Theta(n^{-(j+1)/(d-j)})$.

