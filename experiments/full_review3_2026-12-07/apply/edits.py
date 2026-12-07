# Third review: scripted edits for A1-A10, B1-B2, C1-C8 (each source string must occur exactly once).
import re, sys
p = sys.argv[1]
s = open(p).read()
R = []
def r(o, n): R.append((o, n))

# ---- A1 abstract and paragraph after the Barrier Theorem
r(r"""depending only on $d$ and the margin, from it. A moment-curve""",
  r"""depending only on $d$ and the margin, from the centre. A moment-curve""")
r(r"""as $n\to\infty$, respectively). By contraposition, a configuration beating one by a fixed margin has a spanned hyperplane
at distance at least some $\eta>0$, depending only on $d$ and the margin, from the centre; for the asymptotic bound and
large $n$ it has at least $cn^{d/2}$ such hyperplanes, for some $c>0$ depending on $d$ and the margin.""",
  r"""as $n\to\infty$, respectively). By contraposition, for $\eps_0>0$, every configuration with
$\rho(P)\le\sin(\pi/(2(d+1)))-\eps_0$ and $n=d+1$, or with $n^d\rho(P)\le\frac\pi2\,d!-\eps_0$, has a spanned hyperplane
at distance at least some $\eta=\eta(d,\eps_0)>0$ from the centre. In the second case this uses~(a) for bounded $n$, as
$n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ for $n>d$ (by $\sin x\ge x-x^3/6$, $\binom nd\ge n$ and
$n^d\ge\frac n{n-1}\,d!\binom nd$), and~(b) for large $n$, where there are even at least $cn^{d/2}$ such hyperplanes,
with $c=c(d,\eps_0)>0$.""")
# ---- A2 Barrier proof hypotheses
r(r"""\emph{Barrier Theorem~(a).} Pass to a subsequence""",
  r"""\emph{Barrier Theorem~(a).} Recall: $n>d$ is fixed, $K=\binom nd$, and every spanned hyperplane of $P_i$ passes
within $\delta_i$ of the centre, where $\delta_i\to0$. Pass to a subsequence""")
r(r"""\emph{Barrier Theorem~(b).} Recall the three hypotheses: at most""",
  r"""\emph{Barrier Theorem~(b).} Recall the three hypotheses, for a fixed $\delta\in[0,1)$: at most""")
# ---- A3 op:dim
r(r"""configurations by the Barrier Theorem, in particular for the clusters of Section~\ref{sec:upper} as $s\to0$). Even""",
  r"""configurations by the Barrier Theorem, in particular for the clusters of Section~\ref{sec:upper} at fixed $n$ as $s\to0$, by
part~(a) and the inequality $n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ of Section~\ref{sec:intro}). Even""")
# ---- A4 Contributions
r(r"""the first polynomial bound we know of, though only for $N=p_d(n)$ and large $d$ (so it does not""",
  r"""the first polynomial bound we know of, though only for some $n$ (with $N=p_d(n)$) and large $d$ (so it does not""")
# ---- A5 op:stability(ii)
r(r"""By averaging over $v$, this is the most that lemma can give for any configuration.""",
  r"""By averaging over $v$, this is the most that lemma can give for any configuration (for $d=2$).""")
# ---- A6 Section tetra
r(r"""Lemma~\ref{lem:caps} asks for linear inequalities between the planes, not for a point,""",
  r"""Lemma~\ref{lem:caps} asks for inequalities between the normals and offsets of the planes, not for a point,""")
# ---- A7 App C splitting rule
r(r"""Boxes are not split below side $2^{-30}$; an uncertified box of that size would make the run fail, and none
occurred.""",
  r"""A box all of whose sides are below $2^{-30}$ is not split; such an uncertified box would make the run fail, and none
occurred (in fact no box with all sides below $2^{-5}$ was split).""")
# ---- A8 App C normalisation signs
r(r"""then fix the signs of
$u_2,u_3,u_4$ so that their third coordinates are nonnegative;""",
  r"""then fix the signs of
$(u_2,m_2),(u_3,m_3),(u_4,m_4)$ so that $u_2,u_3,u_4$ have nonnegative third coordinates;""")
# ---- A9 lem:caps distinctness
r(r"""The caps $C_k,\dots,C_{k+K-1}$ belong to the $K$ distinct hyperplanes
$H_{\iota(k)},\dots,H_{\iota(k+K-1)}$, so it suffices""",
  r"""The caps $C_k,\dots,C_{k+K-1}$ belong to
$H_{\iota(k)},\dots,H_{\iota(k+K-1)}$, which are $H_0,\dots,H_{K-1}$, each once, so it suffices""")
r(r"""so that $K$ consecutive caps (a \emph{window}) belong to $K$ distinct hyperplanes;""",
  r"""so that $K$ consecutive caps (a \emph{window}) belong to the $K$ hyperplanes, one cap each;""")
# ---- A10 cor:simplex
r(r"""($0<s\le1/\sqrt2$), affinely independent for
all small $s$, whose""",
  r"""($0<s\le1/\sqrt2$), affinely independent, whose""")
r(r"""$\mathcal H_{P_s}=\{H_0\}$ and $\rho(P_s)=1+\dist(0,H_0)\ge1$. So it is affinely independent.""",
  r"""$\mathcal H_{P_s}=\{H_0\}$ and $\rho(P_s)=1+\dist(0,H_0)\ge1$. So $P_s$ is affinely independent for small $s$, hence for
all $s$, as only the last two coordinates of its points depend on $s$, linearly, so the $P_s$ are images of one
another under invertible linear maps.""")

# ---- B1 Section 1.3 descriptions
r(r"""See also~\cite{HHO} (the packing counterpart) and~\cite{Mrose,Kohonen} (additive $2$-bases of $\Z$). The explicit bases""",
  r"""See also~\cite{HHO} (the packing counterpart) and~\cite{Mrose,Kohonen} (additive $2$-bases of $\Z$).
% TODO verify ref: HHO and Kohonen are described from their titles only (abstracts not reached 2026-12-07); Mrose was checked in a scan.
The explicit bases""")
r(r"""Seeds are analogues of parity-check matrices of linear covering codes~\cite{GS85,CHLL}, and""",
  r"""Seeds are analogues of parity-check matrices of linear covering codes (on covering codes see~\cite{GS85,CHLL}), and
% TODO verify ref: GS85 and CHLL checked only bibliographically; the parity-check analogy is ours.""")
# ---- B2 pin the certificate link
r(r"""\href{https://github.com/michael-werman/planks/tree/main/certificates/lambda3_four}{\nolinkurl{certificates/lambda3_four/}}
(Section~\ref{sec:comp}).""",
  r"""\href{https://github.com/michael-werman/planks/tree/f9e41446b2baa671420b7ccc2ee67440a3977008/certificates/lambda3_four}{\nolinkurl{certificates/lambda3_four/}}
at commit \texttt{f9e4144}; the logs record the SHA-256 of each script (Section~\ref{sec:comp}).""")

# ---- C1 Section 2
r(r"""the $t_i$ are the projections of the points onto $E_0$, and""",
  r"""the $(t_i,0)$ are the projections of the points onto $E_0$, and""")
r(r"""let $t^F_i,c^F,a^F_i$ (independent of $s$) be as above, with""",
  r"""let $t^F_i,c^F,a^F_i$ (independent of $s$) be as above, with the same $j$ and splitting, the $t^F_i$ affinely
    spanning $\R^{j-1}$, and""")
r(r"""Then, as $s\to0$, the covering radius $\max_{x\in\Omega}\min_F\dist(x,\mathcal M^F_s)$ tends""",
  r"""Then, as $s\to0$, the covering radius $\max_{x\in\Omega}\min_{F\in\mathcal I}\dist(x,\mathcal M^F_s)$ tends""")
r(r"""  |\dist(x,\mathcal M_s)-\dist(x,L_w)|&=\bigl||(I-\Pi_s)(x-y_0)|-|(I-\Pi_0)(x-p)|\bigr|\\
""",
  r"""  |\dist(x,\mathcal M_s)-\dist(x,L_w)|&=\bigl||(I-\Pi_s)(x-y_0)|-|(I-\Pi_0)(x-p)|\bigr|\\
  &\le|(I-\Pi_s)(x-y_0)-(I-\Pi_0)(x-p)|\\
""")
r(r"""If the sums $\sum_{k\in F}\theta_k$ over the $d$-subsets $F$ have largest gap $G$ mod
$\pi$, then""",
  r"""If the sums $\sum_{k\in F}\theta_k$ over the $d$-subsets $F$ have largest gap $G$ mod
$\pi$ (as a set of distinct values; $G=\pi$ if they all agree mod $\pi$), then""")
r(r"""By Lemma~\ref{lem:B-lemma2-flats}(ii), as $s\to0$ the hyperplane through the $y_k(s)$, $k\in F$ (affinely independent
by the proof below), tends, uniformly on bounded sets in the sense of distance functions, to
$L_{w_F}=E_0\oplus\R(0,w_F)$, where $E_0=\R^{d-2}\times\{0\}$.

""", "")
r(r"""so the last components $s/(\mathrm i-x_k)$ are;""",
  r"""so the last components $s/(\mathrm i-x_k)$ are distinct too;""")
r(r"""Fix a $d$-subset $F$ and index its elements $0,\dots,d-1$ in any order; we apply
Lemma~\ref{lem:B-lemma2-flats} with $j=d-1$, base points $t^F_k=\eta(x_k,\dots,x_k^{d-2})$ and lifts $a^F_k=a_k$,
$k\in F$, and with the weights $c^F_k$ ($k\in F$) above.""",
  r"""Fix a $d$-subset $F=\{k_0,\dots,k_{d-1}\}$ and apply
Lemma~\ref{lem:B-lemma2-flats} with $j=d-1$ and $E_0=\R^{d-2}\times\{0\}$, base points
$t^F_i=\eta(x_{k_i},\dots,x_{k_i}^{d-2})$, lifts $a^F_i=a_{k_i}$ and weights $c^F_{k_i}$ ($0\le i\le d-1$).""")
r(r"""$c^F$ is an affine dependency of the
$t^F_k$, which affinely span""",
  r"""$c^F$ is an affine dependency of the
$t^F_i$, which affinely span""")
r(r"""equality holds at $z=\mathrm i$; with $\mathrm i-x_k=e^{\mathrm i\theta_k}/\sin\theta_k$ this gives~\eqref{eq:pf}, so""",
  r"""equality holds at $z=\mathrm i$; this gives~\eqref{eq:pf}, so""")

# ---- C2 Section 3
r(r"""let $n_0,N$ be integers with $\mu:=""", r"""let $n_0,N$ be positive integers with $\mu:=""")
r(r"""(a) If an $n$-subset of $\Z_N$ has every residue as a sum of $d$ distinct elements, then $N\le\binom nd$, as the map
from $d$-subsets to sums is onto.""",
  r"""(a) If an $n$-subset of $\Z_N$ has every residue as a sum of $d$ distinct elements, then $n\le N\le\binom nd$, as the
map from $d$-subsets to sums is onto.""")

# ---- C3 Section 4
r(r"""In the same range, fix $v$ as in""", r"""Up to the end of Section~\ref{sec:alld}, also fix $v$ as in""")
r(r""" Lemma~\ref{lem:two-caps} bounds $\sum_H(s_H^2+\delta_H^2)$ below, and Lemma~\ref{lem:incidences}
with the tilt budget bounds the larger $\sum_F(s_F^2+\delta_F^2)$ above.""", "")
r(r"""The arithmetic is confirmed in exact arithmetic by""", r"""The arithmetic is confirmed exactly by""")

# ---- C4 Section 5
r(r"""And
$\dist(X,YZ)=\frac12|XY|\,|XZ|$: if""",
  r"""And
$\dist(X,YZ)=\frac12|XY|\,|XZ|$ (the \emph{chord identity}): if""")
r(r"""$\tau=(\sqrt{64+225s^2}-17s)/8=0.4175\ldots$ of this quadratic and decreases on $[\tau,1-s)$,""",
  r"""$t^*=(\sqrt{64+225s^2}-17s)/8=0.4175\ldots$ of this quadratic and decreases on $[t^*,1-s)$,""")
r(r"""Throughout this subsection $d\ge2$, $K=d+1$ and""", r"""Throughout this subsection $d\ge2$, $K=d+1$ $(=\binom{d+1}d)$ and""")
r(r"""Theorem~\ref{thm:tetra} (computer-assisted), in Section~\ref{sec:simplices}.""",
  r"""Theorem~\ref{thm:tetra} (computer-assisted), in Section~\ref{sec:simplices} (proof in Appendix~\ref{app:tetra}).""")
r(r"""Near the pencil the search needs the latter test to terminate (termination itself is not used
in the proof).""", r"""Near the pencil the search relies on the latter test.""")
r(r"""constant $s$ cannot be increased: for the pencil itself ($M=\alpha=0$), $\dist(x,H_k)=|\ip y{q_k}|$ with $y$ the
projection of $x$ to the plane of $e_1,e_2$, and the lines orthogonal to the $q_k$ cut this plane into sectors of angle
$\pi/K$; so $\max_{x\in\ball^d}\min_k\dist(x,H_k)=s$, attained at unit vectors bisecting a sector.""",
  r"""constant $s$ cannot be increased: the pencil itself ($M=\alpha=0$) is a regular pencil of $K$ hyperplanes, with
covering radius $s$ (Section~\ref{sec:intro}).""")

# ---- C5 Section 6 and Status paragraph
r(r"""For spanned $j$-flats in a compact body $\Omega$,""", r"""For spanned $j$-flats in a compact set $\Omega$ with nonempty interior,""")
r(r"""This gives Proposition~\ref{prop:flats-constr},
$\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\vartheta_M$, from""",
  r"""This gives Proposition~\ref{prop:flats-constr},
$\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\vartheta_M$ with $\vartheta_M=\sqrt{m-1}/(M^{j+1}-1)$, from""")
r(r"""For $j=d-1$, (c) is much stronger than (b):""", r"""For $j=d-1$, Theorem~\ref{thm:flats}(c) is much stronger than Theorem~\ref{thm:flats}(b):""")
r(r"""and then $\dist(x,o+E)\ge\ip x{x-o}=1-\ip xo\ge1$.""",
  r"""and then, with $\pi$ the orthogonal projection onto $E^\perp\ni x$, $\dist(x,o+E)=|\pi(x-o)|\ge\ip x{\pi(x-o)}=\ip x{x-o}=1-\ip xo\ge1$.""")
r(r"""$\Phi(y)=c+Ay$""", r"""$\Phi(y)=x_0+Ay$""")
r(r"""\{y:\ip{u'}y=h-\ip uc\}""", r"""\{y:\ip{u'}y=h-\ip u{x_0}\}""")
r(r"""the least covering radius in $\Omega$ of the
$j$-flats spanned by $n$ points has order""",
  r"""the least covering radius in $\Omega$ of the
$j$-flats spanned by $n$ points of $\Omega$ ($1\le j\le d-1$) has order""")
r(r"""transfers to $\Omega$, with a factor $R_{d-1}(\Omega)$, and""",
  r"""transfers to $\Omega$, with a factor $R_{d-1}(\Omega)$ defined in Section~\ref{sec:flats}, and""")
r(r"""Let $N=p_d(n)$, let $o$, $E$, $r_0$, $\Psi$, $\Omega'$ be as above ($j=d-1$), and let
$b_1,\dots,b_n\in\{0,\dots,N-1\}$ be distinct such that every residue mod $N$ is $\sum_{k\in F}b_k$ for some $d$-subset
$F$ (they exist by the definition of $p_d(n)$), and put $\theta_k=\pi(b_k+\frac12)/N$. These are distinct points of $(0,\pi)$, and the sums
$\sum_{k\in F}\theta_k=\pi(\sum_{k\in F}b_k+\frac d2)/N$ are, mod $\pi$, the $N$ equally spaced points
$\pi(r+\frac d2)/N$, so $G=\pi/N$. Let $P_s\subset\ball^d\subseteq\Omega'$ be the $n$-point sets of
Lemma~\ref{lem:B-moment} for these $\theta_k$. By Lemma~\ref{lem:B-moment}, any $d$ of these points are affinely
independent, so $\mathcal H_{P_s}$ consists of the hyperplanes $\mathcal M^F_s$ of the $d$-subsets $F$, which have the
form of Lemma~\ref{lem:B-lemma2-flats}(iii) with directions of the $w_F$ of largest gap $\pi/N$. As""",
  r"""Let $N=p_d(n)$, let $o$, $E$, $r_0$, $\Psi$, $\Omega'$ be as above ($j=d-1$), take the $\theta_k$ of the proof of the
Construction Theorem, whose $d$-sums have largest gap $G=\pi/N$ mod $\pi$, and let $P_s\subset\ball^d\subseteq\Omega'$
be the $n$-point sets of Lemma~\ref{lem:B-moment} for these $\theta_k$. By its proof, $\mathcal H_{P_s}$ consists of the
hyperplanes $\mathcal M^F_s$ of Lemma~\ref{lem:B-lemma2-flats}(iii), with directions of the $w_F$ of largest gap
$\pi/N$. As""")
r(r"""use $\sin x\le x$ and $p_d(n)/n^d\to\sigma_d>0$ (Proposition~\ref{prop:B-blowup}(a) and~(c)).""",
  r"""use $\sin x\le x$ and $p_d(n)/n^d\to\sigma_d\ge p_d(d+1)/(d+1)^d\ge(d+1)^{1-d}>0$ (Proposition~\ref{prop:B-blowup}(a)
and~(c)).""")

# ---- C6 App C
r(r"""$\sum\xi_lm_l=\ip y{\sum\xi_lu_l}\le|\sum\xi_lu_l|$, whereas the left side is larger than the right.""",
  r"""$\sum\xi_lm_l=\ip y{\sum\xi_lu_l}\le|\sum\xi_lu_l|$, whereas
    $\sum\xi_lm_l\ge\sum(\xi_lm_l^0-|\xi_l|h_{m_l})>|\sum\xi_lu_l^0|+\sum|\xi_l|r_l\ge|\sum\xi_lu_l|$.""")
r(r"""\item[WIT:] for some $x\in\ball^3\cap\Q^3$ ($|x|\le1$ checked exactly),""",
  r"""\item[WIT:] for some $x\in\ball^3$ with rational coordinates ($|x|\le1$ checked exactly),""")
r(r"""Then
    $\dist(x,H_i)\ge s$ for all $i$ at every point of $Q$, so""",
  r"""Then, as
    $|\ip x{u_i}-m_i|\ge|\ip x{u_i^0}-m_i^0|-|x|\,|u_i-u_i^0|-|m_i-m_i^0|$,
    $\dist(x,H_i)\ge s$ for all $i$ at every point of $Q$, so""")

# ---- C8 j-flat definition to Notation
r(r"""parallel slabs that attain Bang's bound. A \emph{$j$-flat} is a $j$-dimensional affine
subspace. The natural""", r"""parallel slabs that attain Bang's bound. The natural""")
r(r"""logarithms are natural. For finite""", r"""logarithms are natural. A \emph{$j$-flat} is a $j$-dimensional affine subspace. For finite""")

bad = [o[:70] for o, n in R if s.count(o) != 1]
if bad:
    print('anchor count != 1:'); [print('  ', b) for b in bad]; sys.exit(1)
for o, n in R:
    s = s.replace(o, n)

# ---- rem:boundary s -> r (radial parameter), within the remark only
a = s.index(r'\label{rem:boundary}'); b = s.index(r'\end{remark}', a)
blk = s[a:b]
for o, n in [(r'$x=b+s(-\cos\theta,\sin\theta)\in\ball^2$ with $s\ge0$', r'$x=b+r(-\cos\theta,\sin\theta)\in\ball^2$ with $r\ge0$'),
             (r'then $s\le2\cos\theta$', r'then $r\le2\cos\theta$'),
             (r'are $s\sin\theta\le\sin2\theta$ and $s|\sin(\theta-\frac\pi6)|', r'are $r\sin\theta\le\sin2\theta$ and $r|\sin(\theta-\frac\pi6)|')]:
    assert blk.count(o) == 1, o
    blk = blk.replace(o, n)
s = s[:a] + blk + s[b:]

# ---- C7 theta -> theta_{n,d} in Section 4 (sec:alld .. sec:barrier); varsigma_k -> T_k^- in lem:box-cosets
a = s.index(r'\label{sec:alld}'); b = s.index(r'\label{sec:barrier}')
blk, k1 = re.subn(r'\\theta(?![_a-zA-Z])', r'\\theta_{n,d}', s[a:b])
s = s[:a] + blk + s[b:]
a = s.index(r'\label{lem:box-cosets}'); b = s.index(r'\end{proof}', a)
blk, k2 = re.subn(r'\\varsigma_k', r'T^-_k', s[a:b])
blk = blk.replace(r'b=(\varsigma_1,\dots,\varsigma_d)', r'b=(T^-_1,\dots,T^-_d)')
assert r'\varsigma' not in blk
s = s[:a] + blk + s[b:]
print('replacements', len(R), 'theta', k1, 'varsigma_k', k2)
open(p, 'w').write(s)
