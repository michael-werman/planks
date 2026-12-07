import re, sys
p='/home/user/planks/paper1/main_short.tex'; s=open(p).read()
def R(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt: sys.exit(f'COUNT {c} != {cnt}: {o[:90]!r}')
    s=s.replace(o,n)
# A1
R(r"""The distances are products of sines, and a one-variable inequality reduces the claim to linear
inequalities between the arc lengths.""",
r"""The distances are products of sines, and an inequality for products of two sines, on a hexagon in the plane of
their arguments, reduces the claim to linear inequalities between the arc lengths.""")
# A2
R(r"""For
Proposition~\ref{prop:three}, an exact enumeration of the vertices of the four pieces of its proof, with the sine
products checked at them, confirms the last step,""",
r"""For
Proposition~\ref{prop:three}, an exact enumeration of the vertices of the four pieces of its proof, with the sine
products checked at them, confirms that each piece lies in the set where its candidate arc works,""")
# A3
R(r"""Clusters on a circle are not always best. For $n=5$""", r"""Clusters on a circle built from additive bases are not always best. For $n=5$""")
# A4
R(r"""Even $K\lambda_d(n)>1$ is not automatic: points may merge in the limit, and then $\lambda_d(n)$ is not attained. It is
attained for $(d,n)=(2,3)$ (Proposition~\ref{prop:three}) and in no other case we know, including $(2,4)$
(Remark~\ref{rem:square}).""",
r"""Even $K\lambda_d(n)>1$ is not automatic: points may merge in the limit, so $\lambda_d(n)$ need not be attained. We know
that it is attained only for $(d,n)=(2,3)$ (Proposition~\ref{prop:three}); for $(2,4)$ we do not even know
$\lambda_2(4)$ (Remark~\ref{rem:square}).""")
# A5
R(r"""For $d\ge4$, the lower bound of Conjecture~\ref{conj:simplex}
holds for near-central simplices (the Barrier Theorem)""",
r"""For $d\ge4$, the lower bound of Conjecture~\ref{conj:simplex}
holds in the limit for near-central sequences of simplices (the Barrier Theorem~(a))""")
# A6 abstract and intro
R(r"""By a theorem of Glazyrin, Karasev and
Polyanskii, both conjectured bounds hold when the spanned hyperplanes approach the centre, so any improvement must
use hyperplanes far from it.""",
r"""By the zone theorem and a theorem of Glazyrin,
Karasev and Polyanskii, both conjectured bounds hold when the spanned hyperplanes approach the centre, so a
configuration beating either bound must use hyperplanes far from it.""")
R(r"""The Barrier Theorem follows from a covering theorem of Glazyrin, Karasev and Polyanskii~\cite[Corollary~1.15]{GKP} via
Proposition~\ref{prop:nearcentral} (Section~\ref{sec:barrier}); so a configuration below either conjectured bound needs
spanned hyperplanes far from the centre.""",
r"""Part~(a) follows from the zone theorem by compactness; we derive both parts from a covering theorem of Glazyrin,
Karasev and Polyanskii~\cite[Corollary~1.15]{GKP} via Proposition~\ref{prop:nearcentral} (Section~\ref{sec:barrier}). So
a configuration below either conjectured bound needs spanned hyperplanes far from the centre.""")
R(r"""bracket tends to $\arccos(-\eps_*)-\arccos\eps_*=2\arcsin\eps_*$, so $\eps_*\ge\sin(\pi/(2K))$.""",
r"""bracket tends to $\arccos(-\eps_*)-\arccos\eps_*=2\arcsin\eps_*$, so $\eps_*\ge\sin(\pi/(2K))$. (Alternatively, by
compactness, along a further subsequence the at most $K$ spanned hyperplanes of $P_i$, listed with repetitions to
make $K$, converge to central hyperplanes $H_1,\dots,H_K$, and their distance functions converge uniformly on $\ball^d$; so
$\eps_*\ge\max_{x\in\ball^d}\min_k\dist(x,H_k)\ge\sin(\pi/(2K))$ by the zone theorem.)""")
# A7
R(r"""let
$P_s\subset\ball^d\subseteq\Omega'$ be the $n$-point sets of Lemma~\ref{lem:B-moment} for the $\theta_k$ of the proof of
the Construction Theorem, for which $G=\pi/N$.""",
r"""let
$l_1,\dots,l_n\in\{0,\dots,N-1\}$ be distinct such that every residue mod $N$ is $\sum_{k\in F}l_k$ for some $d$-subset
$F$, and put $\theta_k=\pi(l_k+\frac12)/N$. These are distinct points of $(0,\pi)$, and the sums
$\sum_{k\in F}\theta_k=\pi(\sum_{k\in F}l_k+\frac d2)/N$ are, mod $\pi$, the $N$ equally spaced points
$\pi(r+\frac d2)/N$, so $G=\pi/N$. Let $P_s\subset\ball^d\subseteq\Omega'$ be the $n$-point sets of
Lemma~\ref{lem:B-moment} for these $\theta_k$.""")
# A8 (and C: q -> b, "the extremal" -> "extremal")
R(r"""Three points of the pieces correspond to the extremal configurations:""", r"""Three points of the pieces correspond to extremal configurations:""")
R(r"""to three lines through $q=(1,0)$ of directions $0,\pm\frac\pi6$. The last
are the limit of the tiny triangles $T_\ell=\{(1-\ell,0),q,(1-\frac\ell2,\frac\ell{2\sqrt3})\}$""",
r"""to three lines through $b=(1,0)$ of directions $0,\pm\frac\pi6$. The last
are the limit of the tiny triangles $T_\ell=\{(1-\ell,0),b,(1-\frac\ell2,\frac\ell{2\sqrt3})\}$""")
R(r"""two of their side lines are limit lines, and the third is parallel to one at distance $\frac\ell2$. So
$\frac12\le\rho(T_\ell)\to\frac12$, by Proposition~\ref{prop:three} and the following bound. For
$x=q+s(-\cos\theta,\sin\theta)\in\ball^2$""",
r"""two of their side lines are limit lines, and the third is parallel to one at distance $\frac\ell2$. The three limit
lines have covering radius at most $\frac12$ (shown below), so $\frac12\le\rho(T_\ell)\le\frac12+\frac\ell2$ by
Proposition~\ref{prop:three}, and $\rho(T_\ell)\to\frac12$. For the limit lines, let
$x=b+s(-\cos\theta,\sin\theta)\in\ball^2$""")
# A9
R(r"""\paragraph{Contributions.} To our knowledge, and apart from what~\cite{FM} may contain, the following are new: the
moment-curve construction""",
r"""\paragraph{Contributions.} To our knowledge the following are new: the improvement of Bang's bound (Main
Theorem~(a), Proposition~\ref{prop:alld} and Corollary~\ref{cor:bang-large-n}), the value of $\lambda_3(4)$
(Theorem~\ref{thm:tetra}), the bound near the extremal pencil (Proposition~\ref{prop:window}) and the order of
magnitude for flats (Theorem~\ref{thm:flats}); and, apart from what~\cite{FM} may contain, the
moment-curve construction""")
# A10
R(r"""We do not know whether other angles do better (Open problems~\ref{op:limit}
and~\ref{op:sigma}).""", r"""We do not know whether other angles do better.""")
# A11 (+ C label rename)
R(r"""The inequality $k\rho^{d-j}\ge1$ of Remark~\ref{prop:flats-lower} holds""",
r"""The inequality $k\rho^{d-j}\ge1$ (that of Remark~\ref{prop:flats-lower} with $\beta_{d,j}$ replaced by $1$) holds""")
s=s.replace('prop:flats-lower','rem:flats-lower')
# A12
R(r"""configurations by the Barrier Theorem, in particular for clusters shrinking towards the centre).""",
r"""configurations by the Barrier Theorem, in particular for the clusters of Section~\ref{sec:upper} as $s\to0$).""")
# A13
R(r"""For $d=2$ this rests
on the \emph{chord rule}: the chord between the points at angles $\alpha$ and $\beta$ on a circle about the centre has
direction $\frac{\alpha+\beta}2+\frac\pi2$ mod $\pi$ (Figure~\ref{fig:sums}). The points of Lemma~\ref{lem:B-moment} lie
on a circle through the centre, and the chord rule gives these directions directly.""",
r"""For $d=2$ this is
the \emph{chord rule}: on any circle, the chord between the points at angles $\alpha$ and $\beta$, measured about the
circle's own centre, has direction $\frac{\alpha+\beta}2+\frac\pi2$ mod $\pi$ (Figure~\ref{fig:sums}). For $d=2$ the
points of Lemma~\ref{lem:B-moment} lie on a circle through the centre of the ball, and the chord rule gives these
directions directly.""")
# A14: shift S -> \mathcal S in Appendix D
a=s.index(r'\section{The grid construction for flats}'); b=s.index(r'\section*{A note on the use of AI}')
seg=s[a:b]; n0=len(re.findall(r'(?<![A-Za-z\\])S\^',seg))
seg=re.sub(r'(?<![A-Za-z\\])S\^', r'\\mathcal S^', seg)
assert seg.count('$S$')==1; seg=seg.replace('$S$',r'$\mathcal S$')
s=s[:a]+seg+s[b:]
print('A14 replaced', n0)
open(p,'w').write(s); print('A done')
