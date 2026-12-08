p='main_short.tex'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)

# (e) abstract
rep(r"""Karasev and Polyanskii, both conjectured bounds hold in the limit when all spanned hyperplanes approach the centre,
so a configuration beating either bound by a fixed margin has a spanned hyperplane at distance at least some $\eta_0>0$,
depending only on $d$ and the margin, from the centre. A moment-curve construction reduces the asymptotic upper bounds
to restricted additive bases of cyclic groups; random bases give
$\limsup_nn^d\lambda_d(n)\le(\pi+o(1))\,d!\,d\log d$ as $d\to\infty$. We also""",
r"""Karasev and Polyanskii, both conjectured bounds hold in the limit when all spanned hyperplanes approach the centre,
so a configuration beating either of them needs spanned hyperplanes bounded away from the centre. A moment-curve
construction makes the limiting directions of the spanned hyperplanes prescribed sums of angles; this reduces the
asymptotic upper bounds to restricted additive bases of cyclic groups, and random bases come within a factor
$(2+o(1))\,d\log d$ of the conjectured asymptotic value as $d\to\infty$. We also""")

# (f) intro framing around three questions
rep(r"""Can spanned hyperplanes, by moving away from the centre, beat the regular pencil of $K$ hyperplanes, and how close to
Bang's bound $\frac1K$ can they come? We conjecture that, asymptotically and for simplices, they do not beat it. As""",
r"""We ask three questions. How much better than Bang's bound $\frac1K$ must spanned hyperplanes do (the Main
Theorem~(a), Section~\ref{sec:lower})? Which configurations are extremal; in particular, can spanned hyperplanes, by
moving away from the centre, beat the regular pencil of $K$ hyperplanes (the conjectures below, the Barrier Theorem,
Section~\ref{sec:simplices})? And how do the answers depend on $d$ and $n$: as $n\to\infty$, for simplices, and for
spanned flats of lower dimension (the Main Theorem~(b)--(d), Sections~\ref{sec:upper}, \ref{sec:pd}
and~\ref{sec:flats})? The constructions answer the second question from above: points clustered near a flat give
nearly a pencil, and additive bases spread its directions evenly (Section~\ref{sec:intro-upper}). We conjecture that,
asymptotically and for simplices, spanned hyperplanes do not beat the regular pencil. As""")

# (a) Remark 3.5
rep(r"""$n_0=d^{2+o(1)}$ with $n_0/d^2\to\infty$, so that $\mu\approx d\log d$ while $e^{-d^2/(2n_0)}\to1$, and a sharper
concentration argument.
\end{remark}""",
r"""$n_0=d^{2+o(1)}$ with $n_0/d^2\to\infty$, so that $\mu\approx d\log d$ while $e^{-d^2/(2n_0)}\to1$, and a sharper
concentration argument. The loss is in the seeds, not in the geometry: by the Construction Theorem and
Proposition~\ref{prop:B-blowup}(c), every lower bound for $\sigma_d$, from random or explicit bases, gives the upper bound
$\pi/(2\sigma_d)$ of the Main Theorem~(b), and $\sigma_d=1/d!$ would give the conjectured value $\frac\pi2\,d!$ there.
\end{remark}""")

# (c) Prop 3.4: plan sentence and split Step 2
rep(r"""\begin{proof}
\emph{Step 1 (parameters).} Let $\delta=1/\log d$""",
r"""\begin{proof}
We choose $n_0$ and the largest modulus $N$ allowed by the first hypothesis of Lemma~\ref{lem:B-random} (Step~1), show
that $N$ is large enough for the other two hypotheses and bound $\mu$ (Step~2), and turn the resulting seed into a
bound on $\sigma_d$ (Step~3).

\emph{Step 1 (parameters).} Let $\delta=1/\log d$""")
rep(r"""\emph{Step 2 (bound on $\mu$; the other hypotheses, for large $d$).} By maximality, and as $2N+2\le4N$,""",
r"""\emph{Step 2 (the hypotheses of Lemma~\ref{lem:B-random}, for large $d$).} \emph{(i) A first bound on $\mu$.} By maximality, and as $2N+2\le4N$,""")
rep(r"""d})\bigr)$. So $\mu=O(d\log d)$ (using $1+\frac1N\le2$), and as $\frac{n_0}d\ge d^2$ and $n_0^2\mu=O(d^7(\log d)^7)$,
for large $d$ we have $n_0^2\le d^{2d}/\mu\le(\frac{n_0}d)^d/\mu\le\binom{n_0}d/\mu=N$. Hence $1+\frac1N\le1+d^{-6}$, so
$\mu\le(2+o(1))\,d\log d$ with $o(1)=O(\log\log d/\log d)$ (the other factors are closer to $1$), and
$\mu d^2/\delta\le(2+o(1))d^3(\log d)^2\le n_0-d+1$. So Lemma~\ref{lem:B-random} gives a seed $(n_0,N)$.""",
r"""d})\bigr)$. So $\mu=O(d\log d)$ (using $1+\frac1N\le2$).
\emph{(ii) $N$ is large: $n_0^2\le N$.} As $\frac{n_0}d\ge d^2$ and $n_0^2\mu=O(d^7(\log d)^7)$,
for large $d$ we have $n_0^2\le d^{2d}/\mu\le(\frac{n_0}d)^d/\mu\le\binom{n_0}d/\mu=N$.
\emph{(iii) The sharp bound on $\mu$, and the second hypothesis.} By~(ii), $1+\frac1N\le1+d^{-6}$, so
$\mu\le(2+o(1))\,d\log d$ with $o(1)=O(\log\log d/\log d)$ (the other factors are closer to $1$), and
$\mu d^2/\delta\le(2+o(1))d^3(\log d)^2\le n_0-d+1$. So all three hypotheses hold, and Lemma~\ref{lem:B-random} gives a seed $(n_0,N)$.""")

# (b) intuition before Lemma two-caps
rep(r"""$\delta_H=m_0-\tau_H$. For a $d$-subset $F$""",
r"""$\delta_H=m_0-\tau_H$. Thus $s_H$ is the sine of the angle between $H$ and the level hyperplanes $\{t(x)=\text{const}\}$
(it vanishes with the tilt $\gamma_H$), $\tau_H$ is the level of $H$, and $\delta_H$ is the distance of this level
from the mean height $m_0$ of the points. Lemma~\ref{lem:incidences} below shows that the $\delta_H$ are small when
the $s_H$ are, and Lemma~\ref{lem:two-caps} that the $s_H$ and $\delta_H$ cannot all be small. For a $d$-subset $F$""")

# (d) six-arc lemma
old_intro=r"""the sum of the two arguments, reduces the claim to linear inequalities between the arc lengths.
"""
rep(old_intro, r"""the sum of the two arguments, reduces the claim to linear inequalities between the arc lengths. We first prove
these inequalities, a statement about six numbers that does not involve the geometry.

\begin{lemma}[Six arcs]\label{lem:sixarc}
Let $t_0,\dots,t_5\ge0$ with $t_0+\dots+t_5=1$, indices mod~$6$, and let $w_i=t_i+t_{i+1}+t_{i+2}$ (the \emph{blocks};
$w_{k-2}$, $w_{k-1}$ and $w_k$ are the three blocks containing $t_k$). Then there is $k$ such that $\tau=t_k$ satisfies
\begin{equation}\label{eq:sixarc-G}
  6\tau\ge1\quad\text{and}\quad 3w\le6\tau+1,\quad \tau+2w\ge1,\quad 3\tau+w\ge1\qquad
  \text{for }w=w_{k-2},w_{k-1},w_k.
\end{equation}
\end{lemma}

\begin{proof}
Write a block containing $t_k$ as $w=\tau+u$, and let $v=1-w$ be the sum of the three $t_i$ outside it. Then the last two
conditions in~\eqref{eq:sixarc-G} say $v\le2\tau+u$ and $v\le3\tau$, that is, $v\le2\tau+\min(\tau,u)$. Given $6\tau\ge1$, they hold if
$w\ge\frac12$, as then $v\le\frac12\le3\tau$ and $v\le\frac12\le w=\tau+u\le2\tau+u$.

\emph{A large arc.} Suppose first that $\tau=\max_it_i\ge\frac13$, and choose $k$ with $t_k=\tau$. Then $6\tau\ge2$,
every block satisfies $3w\le3\le6\tau+1$, and each of the three blocks containing $t_k$ satisfies $w\ge\tau\ge\frac13$,
so $v=1-w\le\frac23\le2\tau\le2\tau+\min(\tau,u)$. So $k$ satisfies~\eqref{eq:sixarc-G}. From now on
$t_i<\frac13$ for all $i$.

\emph{Normalisation.} The statement is invariant under shifting the indices and under the reversal $t_i\mapsto t_{2-i}$,
which maps $w_i$ to $w_{-i}$ and the blocks containing $t_k$ to those containing $t_{2-k}$. So we may assume $w_0\ge w_i$ for all $i$, and, applying the reversal, which
exchanges $t_0$ and $t_2$ and fixes $w_0$, also $t_0\ge t_2$. Write $(t_0,\dots,t_5)=(p,q,r,x,y,z)$ and $h=3p+2(y+z)-1$. The
normalised $t$ form the union of the four pieces
\[
  \text{I: }q\ge p;\qquad\text{II: }p\ge q,\ h\ge0;\qquad\text{III: }p\ge q\ge r,\ h\le0;\qquad
  \text{IV: }p\ge r\ge q,\ h\le0
\]
(each also defined by $t\ge0$, $\sum_it_i=1$, $w_0\ge w_1,\dots,w_5$, $p\ge r$ and $t_i<\frac13$), and we show that~\eqref{eq:sixarc-G} holds with $k=1$ on I and III, $k=0$ on II
and $k=2$ on IV. In this notation the conditions $w_0\ge w_i$ read $p\ge x$, $p+q\ge x+y$,
$p+q+r\ge\frac12\ge x+y+z$, $q+r\ge y+z$ and $r\ge z$.

In I and II let $\tau=\max(p,q,r)$ ($\tau=q$ in I, $\tau=p$ in II). Then $3\tau\ge w_0\ge\frac12$, so $6\tau\ge1$, and
every block satisfies $3w\le3w_0\le9\tau<6\tau+1$. In III and IV let $\tau=\max(q,r)$ ($\tau=q$ in III, $\tau=r$ in
IV). Here $h\le0$, which reads $q+r+x\ge2p+y+z$. Hence $1-w_1=p+y+z\le w_1-p$, so $w_1\ge\frac12$; and, as $x\le p$,
$q+r\ge p+y+z\ge x+y+z$. So $1-p=(q+r)+(x+y+z)\le2(q+r)\le4\tau$, and $p<\frac13$ gives $6\tau>1$; and every block
satisfies $3w\le3w_0\le3p+6\tau<6\tau+1$. In each piece $\tau=t_k$ with $k$ as stated, and $w_0$ (in III and IV also
$w_1$) is a block containing $t_k$ with $w\ge\frac12$ ($w_0$ contains $t_0,t_1,t_2$ and $w_1$ contains $t_1,t_2$). So it remains to check $v\le2\tau+\min(\tau,u)$ for the other
blocks containing $t_k$.

\emph{The four pieces.}
\begin{itemize}
\item I ($k=1$, $\tau=q\ge p\ge r$): for $w_1=q+(r+x)$, $v=p+y+z\le q+(q+r)$ and $r\le\min(q,r+x)$; for
$w_5=q+(z+p)$, $v=r+x+y\le p+(p+q)\le2q+p$ and $p\le\min(q,z+p)$.
\item II ($k=0$, $\tau=p$): for $w_4=p+(y+z)$, $v=q+r+x\le3p$, and $v\le2p+y+z$ is $h\ge0$; for $w_5=p+(z+q)$,
$v=r+x+y\le p+(p+q)$ and $q\le\min(p,z+q)$.
\item III ($k=1$, $\tau=q\ge r$): the remaining block is $w_5=q+(z+p)$, where $z+p\ge q$ and
$v=r+x+y\le r+(q+r)\le3q$ (as $x+y\le x+y+z\le q+r$).
\item IV ($k=2$, $\tau=r\ge q$): the remaining block is $w_2=r+(x+y)$, and $v=p+q+z$. From $q+r\ge p+y+z$ we get
$v\le2q+r-y\le3r$ (as $q\le r$ and $y\ge0$), and from $q+r+x\ge2p+y+z$ we get $v\le2q+r+x-p-y\le2r+x+y$, as $2q\le p+r$.
\end{itemize}
So~\eqref{eq:sixarc-G} holds with $k=1$ on I and III, $k=0$ on II and $k=2$ on IV.
\end{proof}
""")
# remove the old combinatorial part from the Prop proof
i=s.index(r"""\emph{A linear condition.} Let $w_i=t_i+t_{i+1}+t_{i+2}$ (a \emph{block}).""")
j=s.index(r"""So I and III lie in $\mathcal G_1$, II in $\mathcal G_0$ and IV in $\mathcal G_2$, which proves the claim.""")
j2=j+len(r"""So I and III lie in $\mathcal G_1$, II in $\mathcal G_0$ and IV in $\mathcal G_2$, which proves the claim.""")
old=s[i:j2]
assert s.count(r"\label{eq:sixarc-G}")==2
new=r"""\emph{A linear condition.} With $w_i$ the blocks of Lemma~\ref{lem:sixarc}, the two arguments of $F^1_k$, $F^2_k$ and $F^3_k$ have
sums $w_k$, $w_{k-2}$ and $w_{k-1}$, the three blocks containing $t_k$, and both arguments are at least
$\frac{t_k}2$. As \eqref{eq:sixarc-star} persists when $c$ increases, the above, applied with $c$ the smaller argument
and $w$ the block (which satisfy $c\le\frac w2$ and $w\le1$), shows that $t\in \mathcal G_k$ if $\tau=t_k$
satisfies~\eqref{eq:sixarc-G}. By Lemma~\ref{lem:sixarc} some $k$ does, which proves the claim."""
s=s[:i]+new+s[j2:]
rep(r"""an exact enumeration of the vertices of the four pieces of its proof (taken without the condition $t_i<\frac13$ of that proof)""",
r"""an exact enumeration of the vertices of the four pieces of the proof of Lemma~\ref{lem:sixarc} (taken without the condition $t_i<\frac13$ of that proof)""")
rep(r"""$t=(\frac16,\dots,\frac16)$ (in I and II)""", r"""$t=(\frac16,\dots,\frac16)$ (in pieces I and II of the proof of Lemma~\ref{lem:sixarc})""")

# (f) related work: contributions, additive part
rep(r"""moment-curve construction for hyperplanes in all dimensions (Lemma~\ref{lem:B-moment}), with the Construction Theorem
and the Main Theorem~(b) and~(c) for $d\ge3$; and the blow-up of seeds (Proposition~\ref{prop:B-blowup}(b); we found no
analogue for $\Z_N$ with distinct summands), giving the existence of $\sigma_d$. Random seeds with the blow-up
(Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give $|A|^d/(d!\,N)\le(2+o(1))\,d\log d$,
the first bound of polynomial order in $d$ that we know of,""",
r"""moment-curve construction for hyperplanes in all dimensions (Lemma~\ref{lem:B-moment}), with the Construction Theorem
and the Main Theorem~(b) and~(c) for $d\ge3$. For restricted additive bases (distinct summands), what is new is that
the limiting density $\sigma_d$ exists and is positive, by the blow-up of seeds (Proposition~\ref{prop:B-blowup}(b); we
found no analogue for $\Z_N$ with distinct summands), and that it is bounded explicitly in $d$: random seeds with the
blow-up (Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give
$|A|^d/(d!\,N)\le(2+o(1))\,d\log d$, the first bound of polynomial order in $d$ that we know of,""")

# (f) Remark 6.3 shortened
i=s.index(r"""\begin{remark}[Ellipsoids]\label{rem:ellipsoid}""")
j=s.index(r"\end{remark}",i)+len(r"\end{remark}")
s=s[:i]+r"""\begin{remark}[Ellipsoids]\label{rem:ellipsoid}
The \emph{relative width} of a plank in a convex body $C$ is its width divided by the width of $C$ in the normal
direction of the plank. If $C=\Phi(\ball^d)$ for an invertible affine map $\Phi$, then $\lambda_d(n)$ is also the
infimum, over $n$-point sets $P\subset C$, of the least $\eps$ such that the planks of relative width $\eps$ centred on
the hyperplanes through the independent $d$-subsets of $P$ cover $C$. Indeed, $\Phi$ preserves affine independence,
and it maps parallel hyperplanes to parallel hyperplanes, preserving the ratios of their distances; so it maps the
supporting hyperplanes of $\ball^d$ parallel to a hyperplane $H$ onto those of $C$ parallel to $\Phi(H)$, and the slab of
half-width $\eps$ around $H$ onto the plank of relative width $\eps$ around $\Phi(H)$. With equal Euclidean widths
instead, the problem in $C$ becomes one in $\ball^d$ with half-widths depending on the normal direction, unless $C$ is
a ball.
\end{remark}"""+s[j:]
open(p,'w').write(s)
print("ok")
