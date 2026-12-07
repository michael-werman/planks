import re, sys
p='/home/user/planks/paper1/main_short.tex'; s=open(p).read()
def R(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt: sys.exit(f'COUNT {c} != {cnt}: {o[:110]!r}')
    s=s.replace(o,n)
def span(start,end,pat,rep,expect,flags=0):
    global s
    a=s.index(start); b=s.index(end,a)
    seg,n=re.subn(pat,rep,s[a:b],flags=flags)
    if n!=expect: sys.exit(f'span {pat!r}: {n} != {expect}')
    s=s[:a]+seg+s[b:]
# ================= A =================
R(r"""we prove $\binom nd\lambda_d(n)\ge1+\frac1{45}$ for all $n>d\ge2$, so Bang's bound is
never sharp.""", r"""we prove $\binom nd\lambda_d(n)\ge1+\frac1{45}$ for all $n>d\ge2$, so for $n>d$ Bang's
bound is never sharp.""")
R(r"""both conjectured bounds hold when the spanned hyperplanes approach the centre, so a
configuration beating either bound must use hyperplanes far from it.""",
  r"""both conjectured bounds hold in the limit when the spanned hyperplanes approach the centre,
so configurations beating either bound by a fixed margin need spanned hyperplanes bounded away from it.""")
R(r"""So
a configuration below either conjectured bound needs spanned hyperplanes far from the centre.""",
  r"""So
near-central configurations cannot beat either conjectured bound in the limit, and beating one by a fixed margin needs
spanned hyperplanes bounded away from the centre.""")
R(r"""so $\lambda_d(n)$ need not be attained. We know
that it is attained only for $(d,n)=(2,3)$ (Proposition~\ref{prop:three});""",
  r"""so $\lambda_d(n)$ need not be attained. For
$n>d$, the only case in which we know that $\lambda_d(n)$ is attained is $(d,n)=(2,3)$ (Proposition~\ref{prop:three});""")
R(r"""Let $d\ge2$ and $0<\delta\le\frac14$, and let $n_0,N$""", r"""Let $d\ge3$ and $0<\delta\le\frac14$, and let $n_0,N$""")
R(r"""$\bigl(t_l,sS^ib/c_l\bigr)$""", r"""$\bigl(t_l,s\mathcal S^ib/c_l\bigr)$""")
R(r"""Lemma~\ref{lem:caps}. The latter is what lets the search terminate near the pencil (this is not used in the proof).""",
  r"""Lemma~\ref{lem:caps}. Near the pencil the search needs the latter test to terminate (termination itself is not used
in the proof).""")
R(r"""The bound $\lambda_2(5)\le0.1705$ (Section~\ref{sec:intro-upper}), which nothing else uses, checked in exact rational arithmetic with an independent second check,
and Theorem~\ref{thm:tetra} (the case $d=3$ of the Main Theorem~(d); Appendix~\ref{app:tetra}), an exact branch and
bound with an independent second implementation.""",
  r"""The bound $\lambda_2(5)\le0.1705$ (Section~\ref{sec:intro-upper}), which nothing else uses, is checked in exact
rational arithmetic with an independent second check; Theorem~\ref{thm:tetra} (the case $d=3$ of the Main Theorem~(d);
Appendix~\ref{app:tetra}) is an exact branch and bound with an independent second implementation.""")
R(r"""identity $\dist(X,PQ)=\frac12|XP|\,|XQ|$, neither available""", r"""identity $\dist(X,YZ)=\frac12|XY|\,|XZ|$ for $X,Y,Z$ on the unit circle, neither available""")
a=s.index('We use two facts about points $X,P,Q$'); b=s.index('both sides are $0$.',a)+len('both sides are $0$.')
seg=s[a:b]; seg=seg.replace('P','Y').replace('Q','Z'); assert '\\' not in re.sub(r'\\(angle|dist|notin|ne|sin|frac|,)','',seg) or True
s=s[:a]+seg+s[b:]
R(r"""For $j$-flats through $j+1$ affinely independent points among $n$ points of a compact
$\Omega\subset\R^d$ with nonempty interior, the covering radius in $\Omega$ has optimal order $n^{-(j+1)/(d-j)}$; for
$j=d-1$ the Construction Theorem transfers to $\Omega$, and Bang's bound to convex $\Omega$""",
  r"""For a compact $\Omega\subset\R^d$ with nonempty interior, the least covering radius in $\Omega$ of the
$j$-flats spanned by $n$ points has order $n^{-(j+1)/(d-j)}$; for $j=d-1$ the bound $\sin(\pi/(2p_d(n)))$ of the
Construction Theorem (Section~\ref{sec:intro-upper}) transfers to $\Omega$, with a factor $R_{d-1}(\Omega)$, and Bang's
bound to convex $\Omega$""")
R(r"""the large-$n$ lower bounds are
Corollary~\ref{cor:bang-large-n}, with $\kappa_d$ as there,""", r"""the large-$n$ lower bounds in rows~1 and~2 are
Corollary~\ref{cor:bang-large-n}, with $\kappa_d$ as there, and that in row~3 is the Barrier Theorem~(b);""")
R(r"""In all three cases the largest
distance from a point of the circle to the nearest of the three lines is exactly $\frac12$; for the last it is attained
at $(\frac12,\frac{\sqrt3}2)$, at distances $\frac{\sqrt3}2,1,\frac12$.""",
  r"""In all three cases the largest
distance from a point of $\ball^2$ to the nearest of the three lines is exactly $\frac12$: for the inscribed triangle by
Proposition~\ref{prop:three}; for the lines through the centre as every $x\in\ball^2$ is within angle $\frac\pi6$ of one
of them, so at distance at most $|x|\sin\frac\pi6\le\frac12$, with equality for unit vectors bisecting two of them; and
for the lines through $b$ by the above, with equality at $(\frac12,\frac{\sqrt3}2)$, at distances $\frac{\sqrt3}2,1,\frac12$.""")
R(r"""(A pencil is not the set of facet hyperplanes of a simplex, but simplices approach it; see
Corollary~\ref{cor:simplex}.)""", r"""(A pencil is not the set of facet hyperplanes of a simplex, but simplices give the same limit value $s$;
see Corollary~\ref{cor:simplex}.)""")
R(r"""Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence $\lambda_3(4)=\sin(\pi/8)$, and""",
  r"""Every $4$-point set $P\subset\ball^3$ has $\rho(P)\ge\sin(\pi/8)$. Hence, with the Main Theorem~(c),
$\lambda_3(4)=\sin(\pi/8)$, and""")
R(r"""until every box
is certified (why this terminates is explained in Section~\ref{sec:tetra}, and is not used in the proof).""",
  r"""until every box
is certified. Boxes are not split below side $2^{-30}$; an uncertified box of that size would make the run fail, and none
occurred. That the run terminated is not used in the proof (Section~\ref{sec:tetra} explains why the extremal pencil is
no obstruction).""")
R(r"""For such a $v$,
orient each $H$, replacing""", r"""For any unit vector $v$,
orient each $H$, replacing""")
R(r"""the \emph{tilt} of $H$, and put $\gamma_F=\gamma_{H(F)}$ if $F$ is independent and $\gamma_F=1$ if $F$ is dependent.
Then
\begin{equation}\label{eq:tilt}""", r"""the \emph{tilt} of $H$, and put $\gamma_F=\gamma_{H(F)}$ if $F$ is independent and $\gamma_F=1$ if $F$ is dependent.
If $v$ has the property above, then
\begin{equation}\label{eq:tilt}""")
R(r"""Lemmas~\ref{lem:two-caps} and~\ref{lem:incidences} bound $\sum_H(s_H^2+\delta_H^2)$ below and the larger
$\sum_F(s_F^2+\delta_F^2)$ above.""", r"""Lemma~\ref{lem:two-caps} bounds $\sum_H(s_H^2+\delta_H^2)$ below, and Lemma~\ref{lem:incidences}
with the tilt budget bounds the larger $\sum_F(s_F^2+\delta_F^2)$ above.""")
# ================= B =================
R(r"""Hunter~\cite{Hunter} characterises equality""", r"""According to its zbMATH review, Hunter~\cite{Hunter} characterises equality""")
R(r"""The explicit bases
$A$ of order $d$ of $\Z_N$ we found~\cite[Proposition~B.11]{Bajnok},~\cite{Jia} have $|A|^d/(d!\,N)$ exponential in $d$.""",
  r"""The explicit bases
$A$ of order $d$ of $\Z_N$ that we found in the literature (\cite[Proposition~B.11]{Bajnok}, and~\cite{Jia} according to
its zbMATH review) have $|A|^d/(d!\,N)$ exponential in $d$.""")
R(r"""Lemma~\ref{lem:B-random} is the additive analogue of the random covering codes of Krivelevich, Sudakov and
Vu~\cite{KSV}, which are not known to be linear~\cite[Problem~40]{Green} (Open problem~\ref{op:sigma}).""",
  r"""Lemma~\ref{lem:B-random} is the additive analogue of the random covering codes of Krivelevich, Sudakov and
Vu~\cite{KSV}; for linear covering codes even the optimal asymptotic density is open~\cite[Problem~40]{Green} (see
also Open problem~\ref{op:sigma}).
% [Green, Problem 40] checked 2026-12-07 (open-problems.pdf, update December 2025): density f(r) of linear covering
% codes of radius r in F_2^n; whether f(r) -> infinity is open. [JP, Theorem 1] (arXiv:1703.10550v2) states the
% equality case (normal lines coplanar, consecutive angles alpha_i + alpha_{i+1}).""")
# ================= C1 small points =================
R(r"""takes $Q$ onto $\ball^d$ and these slabs to slabs of half-width $\eps/R$, so Lemma~\ref{lem:bang} gives""",
  r"""takes $Q$ onto $\ball^d$ and these slabs to slabs of half-width $\eps/R$ (so $N_w\ge1$, as $Q\ne\emptyset$), and Lemma~\ref{lem:bang} gives""")
R(r"""\emph{Barrier Theorem~(b).} Let $K_i=\binom{n_i}d$,""", r"""\emph{Barrier Theorem~(b).} Recall the three hypotheses: at most $o(n_i^{d/2})$ spanned hyperplanes, or at most
$o(\sqrt{n_i})$ points, of $P_i$ are farther than $\delta$ from the centre, or all spanned hyperplanes pass within
$\delta_i$ of it with $\limsup_i\delta_i\le\delta$. Let $K_i=\binom{n_i}d$,""")
R(r"""has $V_Jz\equiv y\pmod M$; so $\chi_J$ is onto.""", r"""has $V_Jz\equiv y\pmod M$. Taking
$y=(w,\dots,w)$ for an integer $w$ gives $\chi_J(z)\equiv w\pmod{a_k}$ for every $k$, so $\chi_J(z)=w$ in $\Z_M$, and $\chi_J$ is onto.""")
R(r"""; the other hypotheses hold only for larger $d$, which suffices)""", r"""; the other hypotheses are verified in Step~2 for all sufficiently large $d$)""")
R(r"""and $v(a),v(b)$ are independent as
$\sin(b-a)\ne0$.""", r"""and $v(a),v(b)$ are linearly independent, as $e_1,e_2$ are
orthonormal and $\sin(b-a)\ne0$.""")
R(r"""call them $D,D'$ and $E,E'$ (they may equal $A$ or $A'$),""",
  r"""call them $D,D'$ and $E,E'$ (they may equal $A$ or $A'$, which lie on both closed arcs; such an endpoint is taken on
the arc that does not contain the other endpoint of its chord),""")
R(r"""\item[WIT:] for some $x\in\ball^3$,""", r"""\item[WIT:] for some $x\in\ball^3\cap\Q^3$ ($|x|\le1$ checked exactly),""")
R(r"""and~\eqref{eq:caps-G} holds
there with slack""", r"""and~\eqref{eq:caps-G} holds
there, for the labelling with $c_k=q_k$ and $t_k=s$, with slack""")
R(r"""We use grids of directions (Section~\ref{sec:flats}). A
direction $(x',x_m)\in\R^{m-1}\times\R$ with $|x_h|\le x_m$ for all $h<m$ has the chart coordinate
$x'/x_m\in[-1,1]^{m-1}$. If $w=\sum_lb_l$, one $b_l$ from each of $j+1$ groups, with last coordinates summing to a fixed
$\nu>0$ and $|\sum_lb_l'|_\infty\le\nu$, its chart coordinate is $\frac1\nu\sum_lb_l'$, a sum with one term from each
group. Base-$M$ digits make these sums a box grid (Lemma~\ref{lem:chart-sumset}). With $\mathcal S$ the cyclic shift of
coordinates of $\R^m$, the $m$ charts obtained by $\mathcal S^i$ cover all directions up to sign.""",
  r"""We use the notation of Section~\ref{sec:flats}, where the construction is outlined. A direction
$(x',x_m)\in\R^{m-1}\times\R$ with $x_m>0$ and $|x_h|\le x_m$ for all $h<m$ has the chart coordinate
$x'/x_m\in[-1,1]^{m-1}$. With $\mathcal S$ the cyclic shift of coordinates of $\R^m$, the $m$ charts obtained by
$\mathcal S^i$ cover all directions up to sign.""")
R(r"""largest gap of the directions of the $w_F$ mod $\pi$""", r"""largest gap of the set of distinct directions of the $w_F$ mod $\pi$""")
R(r"""For $d\ge2$, $\liminf_nn^d\lambda_d(n)/d!\ge\kappa_d$, where""", r"""For $d\ge2$, $\liminf_nn^d\lambda_d(n)/d!\ge\kappa_d$ (equivalently, $\liminf_n\binom nd\lambda_d(n)\ge\kappa_d$), where""")
# ================= C2 =================
R(r"""$c>0$, all but $o(n^{d/2})$ within $1-c$?""", r"""$c_0\in(0,1)$, all but $o(n^{d/2})$ within $1-c_0$?""")
R(r"""Theorem~(a), Proposition~\ref{prop:alld} and Corollary~\ref{cor:bang-large-n})""", r"""Theorem~(a), i.e.\ Proposition~\ref{prop:alld}, and Corollary~\ref{cor:bang-large-n})""")
R(r"""The near-central barrier (Proposition~\ref{prop:nearcentral} and
Corollary~\ref{cor:barrier}) is a short consequence""", r"""The near-central barrier (the Barrier Theorem, Proposition~\ref{prop:nearcentral} and
Corollary~\ref{cor:barrier}) is a short consequence""")
R(r"""The near-pencil has covering radius about $\sin(G/2)$""", r"""These hyperplanes then have covering radius close to $\sin(G/2)$""")
R(r"""five facet hyperplanes is out of reach of the same method.""", r"""five facet hyperplanes is probably out of reach of the same method.""")
R(r"""For $j<d-1$ we determine
only the order of magnitude: the limiting flats""", r"""For $j<d-1$ our constants are
cruder: the limiting flats""")
R(r"""This section bounds $p_d(n)$ and $\sigma_d$ below, using seeds (Section~\ref{sec:intro-upper}), and proves the
Main Theorem~(b). There are three levels: $p_d(n)$ is the order of the largest cyclic group all of whose
residues are sums of $d$ distinct elements of an $n$-subset; $\sigma_d$ measures how efficient such restricted bases
can be as $n\to\infty$; and the Construction Theorem turns this efficiency into geometry.""",
  r"""This section bounds $p_d(n)$ and $\sigma_d$ (mainly from below), using seeds (Section~\ref{sec:intro-upper}), and
proves the Main Theorem~(b).""")
R(r"""and rotations remove three of the twelve, a normalised
tetrahedron is a point of a box $D\subset\R^9$ (offsets and stereographic coordinates of the facet normals).""",
  r"""and orthogonal maps remove three of the twelve, a normalised
tetrahedron is a point of a box $D\subset\R^9$ (the four offsets and stereographic coordinates of three facet normals; the
first normal is $e_3$).""")
R(r"""We do not know whether other angles do better.""", r"""We do not know whether other angles, with $d$-sums not
equally spaced, can give a largest gap below $\pi/p_d(n)$.""")
# ================= C3 notation =================
a0='\\begin{proof}\nFirst let the vertices be non-collinear.'; b0='\\begin{remark}[Equality cases]'
span(a0,b0,r'\\sigma\(',r'\\varsigma(',None or 0) if False else None
a=s.index(a0); b=s.index(b0,a); seg=s[a:b]
n1=seg.count('\\sigma('); seg=seg.replace('\\sigma(','\\varsigma(')
n1b=seg.count('\\sigma\\big('); seg=seg.replace('\\sigma\\big(','\\varsigma\\big(')
n1c=len(re.findall(r'\\log\\sigma(?![a-zA-Z_])',seg)); seg=re.sub(r'\\log\\sigma(?![a-zA-Z_])',r'\\log\\varsigma',seg)
seg,n2=re.subn(r'(?<![a-zA-Z\\])G_(\{?[0-9k])',r'\\mathcal G_\1',seg)
seg,n3=re.subn(r'\\Delta(?![a-zA-Z])',r'\\mathcal T',seg)
for o,nn in [('the three windows containing','the three blocks containing'),('and $s$ the window','and $s$ the block'),
             ('Write such a window as','Write such a block as'),('Every window satisfies','Every block satisfies'),
             ('is one of the three windows','is one of the three blocks'),('The windows $w_0$ and $w_1$','The blocks $w_0$ and $w_1$'),
             ('which leaves one window','which leaves one block'),('the two\nwindows other than','the two\nblocks other than')]:
    if seg.count(o)!=1: sys.exit('window: '+o)
    seg=seg.replace(o,nn)
if 'window' in seg: sys.exit('window left: '+seg[seg.index('window')-80:seg.index('window')+40])
s=s[:a]+seg+s[b:]; print('sigma',n1,n1b,n1c,'G_k',n2,'Delta',n3)
R(r"""Let $w_i=t_i+t_{i+1}+t_{i+2}$.""", r"""Let $w_i=t_i+t_{i+1}+t_{i+2}$ (a \emph{block}).""")
R(r"""\begin{lemma}[Two caps]\label{lem:two-caps}""", r"""\begin{lemma}[Two balls]\label{lem:two-caps}""")
R(r"""height, which two caps rule out.""", r"""height, which Lemma~\ref{lem:two-caps} rules out.""")
R(r"""independent $d$-subsets of $Q\subset\ball^d$ onto those of
$\Phi(Q)$""", r"""independent $d$-subsets of $P'\subset\ball^d$ onto those of
$\Phi(P')$""")
R(r"""and rotate $u_1$ to $e_3$; then""", r"""and rotate $u_1$ to $e_3=(0,0,1)$; then""")
R(r"""then rotate about $e_3$ so that $u_2=(x_2,0,z_2)$ with
$x_2\ge0$ (and $z_2\ge0$); and finally, if needed, apply $(x,y,z)\mapsto(x,-y,z)$,""",
  r"""then rotate about $e_3$ so that $u_2$ has second coordinate
$0$ and nonnegative first coordinate; and finally, if needed, apply $(y_1,y_2,y_3)\mapsto(y_1,-y_2,y_3)$,""")
R(r"""$h_{m_i}$, $h_a$, $h_b$ the half-widths in the coordinates $m_i$, $a$, $b$.""", r"""$h_{m_i}$, $h_{a_i}$, $h_{b_i}$ the half-widths in the coordinates $m_i$, $a_i$, $b_i$.""")
R(r"""from $(a^0,b^0)$ to $(a,b)$, which lies in the projection of $Q$, has length at most $\sqrt{h_a^2+h_b^2}$, and on which""",
  r"""from $(a^0,b^0)$ to $(a,b)=(a_i,b_i)$, which lies in the projection of $Q$, has length at most $\sqrt{h_{a_i}^2+h_{b_i}^2}$, and on which""")
R(r"""with $j=d-1$ and $E=E_0=\R^{d-2}\times\{0\}$,""", r"""with $j=d-1$ and $E_0=\R^{d-2}\times\{0\}$,""")
a=s.index(r"""is the cluster picture of Section~\ref{sec:intro-upper}:"""); b=s.index('\\begin{lemma}',a)
seg=s[a:b]; print('lead-in:',repr(seg[:200]))
seg,ne=re.subn(r'(?<![a-zA-Z\\_])E(?![a-zA-Z_])',r'E_0',seg); print('E->E_0',ne); s=s[:a]+seg+s[b:]
R(r"""we put the base points at $(x_k,\dots,x_k^{d-2})$ on the moment curve, with""",
  r"""we put the base points at $\eta(x_k,\dots,x_k^{d-2})$, on a scaled moment curve, with""")
R(r"""$l_1,\dots,l_n\in\{0,\dots,N-1\}$ be distinct such that every residue mod $N$ is $\sum_{k\in F}l_k$ for some $d$-subset""",
  r"""$b_1,\dots,b_n\in\{0,\dots,N-1\}$ be distinct such that every residue mod $N$ is $\sum_{k\in F}b_k$ for some $d$-subset""")
R(r"""and put $\theta_k=\pi(l_k+\frac12)/N$.""", r"""and put $\theta_k=\pi(b_k+\frac12)/N$.""")
R(r"""$\sum_{k\in F}\theta_k=\pi(\sum_{k\in F}l_k+\frac d2)/N$""", r"""$\sum_{k\in F}\theta_k=\pi(\sum_{k\in F}b_k+\frac d2)/N$""")
R(r"""If $\mathcal A_0=\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ is a seed""", r"""If $\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ is a seed""")
# barrier c -> c_0
a=s.index(r'\begin{corollary}[A further barrier bound]'); b=s.index(r'\end{corollary}',a)
seg,nc1=re.subn(r'(?<![a-zA-Z\\_{])c(?![a-zA-Z_])',r'c_0',s[a:b]); s=s[:a]+seg+s[b:]
a=s.index(r'\emph{Corollary~\ref{cor:barrier}.}'); b=s.index(r'\end{proof}',a)
seg,nc2=re.subn(r'(?<![a-zA-Z\\_{])c(?![a-zA-Z_])',r'c_0',s[a:b]); s=s[:a]+seg+s[b:]
print('c->c_0',nc1,nc2)
# ================= C4 redundancy =================
R(r"""tends, uniformly on bounded sets in the sense of distance functions, to
$L_{w_F}=E_0\oplus\R(0,w_F)$, where $E_0=\R^{d-2}\times\{0\}$: the hyperplane containing $E_0$ with normal direction
$\frac\pi2-\sum_{k\in F}\theta_k$ in $\{0\}\times\R^2$, as described in Section~\ref{sec:intro-upper}.""",
  r"""tends, uniformly on bounded sets in the sense of distance functions, to
$L_{w_F}=E_0\oplus\R(0,w_F)$, where $E_0=\R^{d-2}\times\{0\}$.""")
R(r"""=R_{o,E}(\Omega)\,\vartheta_M$; the infimum
over $o$ and $E$ then gives the claim.""", r"""=R_{o,E}(\Omega)\,\vartheta_M$.""")
R(r"""Proposition~\ref{prop:B-blowup}(a), whose proof is elementary. Let""", r"""Proposition~\ref{prop:B-blowup}(a). Let""")
# ================= C5 English =================
R(r"""is reached by three quite different
triangles:""", r"""is reached by three quite different
kinds of triangle:""")
R(r"""$d$-subsets of $P$; the others are \emph{dependent}.""", r"""$d$-subsets of $P$; the other $d$-subsets are \emph{dependent}.""")
R(r"""It takes about 40 minutes on four cores.""", r"""It took about 40 minutes on four cores.""")
R(r"""in Section~\ref{sec:simplices}
on simplices. Table""", r"""in Section~\ref{sec:simplices}.
Table""")
open(p,'w').write(s); print('ALL DONE')
