Definitions: B^d is the closed unit ball. For finite P in R^d, H_P is the set of hyperplanes through the affinely
independent d-subsets of P. rho(P) = max_{x in B^d} min_{H in H_P} dist(x,H) (infinity if H_P is empty).
lambda_d(n) = inf{rho(P): P in B^d, |P| = n}; K = binom(n,d). A hyperplane is central if it passes through 0.

Barrier Theorem (as stated in the paper):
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

Conjectures: (asymptotic) liminf_n n^d lambda_d(n) >= (pi/2) d!; (simplex) lambda_d(d+1) = sin(pi/(2(d+1))).

Claims to check (are they justified by the Barrier Theorem, and not overstated?):
(1) Abstract: 'By the zone theorem and a theorem of Glazyrin, Karasev and Polyanskii, both conjectured bounds hold in the limit when the spanned hyperplanes approach the centre, so configurations beating either bound by a fixed margin need spanned hyperplanes bounded away from it.'
(2) Intro: 'So near-central configurations cannot beat either conjectured bound in the limit, and beating one by a fixed margin needs spanned hyperplanes bounded away from the centre.'
Make the claims precise (what 'fixed margin' and 'bounded away' must mean for each conjecture), say whether they follow, and propose replacement wording if needed.

Task: check the statement and proof (or the claims) line by line. Report CORRECT, or each gap with a concrete fix.
Use only this packet; do not search the web. Label any computation as exact or floating point. At most 300 words.