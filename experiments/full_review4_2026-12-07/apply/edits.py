# Fourth review: scripted edits for A1-A11, B1, C1-C6 (each source string must occur exactly once).
import sys
p = sys.argv[1]
s = open(p).read()
R = []
def r(o, n): R.append((o, n))

# A1
r(r"""which are $H_0,\dots,H_{K-1}$, each once,""", r"""which are $H_1,\dots,H_K$, each once,""")
# A2
r(r"""By averaging over $v$, this is the most that lemma can give for any configuration (for $d=2$).""",
  r"""By averaging over $v$, applied to $k$ lines that lemma never gives more than $\rho(P)\ge\pi/(2k)$; for sets with
no three points collinear $k=K$, so for $d=2$ it cannot give more than $\liminf_nn^2\lambda_2(n)\ge\pi$.""")
# A3
r(r"""That the run terminated is not used in the proof (Section~\ref{sec:tetra} explains why the extremal pencil is
no obstruction).""",
  r"""The proof uses only that the run ended with every box certified, not any argument for why it does
(Section~\ref{sec:tetra} explains why the extremal pencil is no obstruction).""")
# A4 (Section 5.3; the App C outline is rewritten in C6)
r(r"""(the four offsets and stereographic coordinates of three facet normals; the
first normal is $e_3$)""",
  r"""(the four offsets, the first stereographic coordinate of the second facet normal, and both
stereographic coordinates of the third and fourth; the first normal is $e_3$)""")
# A5 + C1 English
r(r"""the first polynomial bound we know of, though only for some $n$ (with $N=p_d(n)$) and large $d$ (so it does not""",
  r"""the first bound polynomial in $d$ that we know of, though only for $N=p_d(n)$ (for all large $n$) and as $d\to\infty$ (so it does not""")
# A6
r(r"""and $v(a),v(b)$ are linearly independent, as $e_1,e_2$ are
orthonormal and $\sin(b-a)\ne0$.""",
  r"""and $(\cos a,\sin a)$, $(\cos b,\sin b)$ form a basis of $\R^2$, as
$\sin(b-a)\ne0$.""")
# A7
r(r"""on a hexagon in the plane of
their arguments,""", r"""on a hexagon in the plane of
(smaller argument, sum of the arguments),""")
# A8
r(r"""but simplices give the same limit value $s$;""", r"""but simplices give the same limit value $\sin(\pi/(2K))$;""")
# A9
r(r"""arithmetic only proposes which test to try and its data""", r"""arithmetic only chooses the coordinate to bisect, which test to try, and its data""")
r(r"""rational bounds ($10^{-30}$ apart for $s$)""", r"""rational bounds (less than $10^{-30}$ apart for $s$)""")
r(r"""also certifies all of $D$ ($13\,372\,144$ boxes).""", r"""also certifies all of $D$ ($13\,372\,144$ certified boxes).""")
r(r"""the logs record the SHA-256 of each script""", r"""the logs record the SHA-256 of the scripts they ran""")
# A10 + C1 eta -> eta_0
r(r"""at distance at least some $\eta>0$,""", r"""at distance at least some $\eta_0>0$,""")
r(r"""at distance at least some $\eta=\eta(d,\eps_0)>0$ from the centre.""", r"""at distance at least some $\eta_0=\eta_0(d,\eps_0)>0$ from the centre.""")
r(r"""and~(b) for large $n$, where there are even at least $cn^{d/2}$ such hyperplanes,""",
  r"""and~(b) for $n\ge n_0(d,\eps_0)$, where (after decreasing $\eta_0$ if necessary) there are even at least $cn^{d/2}$ such hyperplanes,""")
# A11
r(r"""For near-central $P_n$ the lower bound holds for every
sequence, the upper bound for suitable ones.}""",
  r"""For near-central $P_n$ the lower bound holds for every
sequence, the upper bound for suitable ones (the clusters of Lemma~\ref{lem:B-moment} with $s=s_n\to0$ fast enough).}""")
# B1 pin links
r(r"""https://github.com/michael-werman/planks/blob/main/certificates/lambda2_five/cert_lambda2_five.py""",
  r"""https://github.com/michael-werman/planks/blob/0fd60f34f2fa2299e2309327d2f7a46b480820a4/certificates/lambda2_five/cert_lambda2_five.py""")
r(r"""https://github.com/michael-werman/planks/tree/main/certificates/second_moment""",
  r"""https://github.com/michael-werman/planks/tree/d9f6e6a851f15e8d1b1f4f505f05de591cb8cbef/certificates/second_moment""")
# C1 Section 1
r(r"""on the hyperplanes spanned by $d$-subsets of $n$
points""", r"""on the hyperplanes spanned by affinely independent $d$-subsets of $n$
points""")
r(r"""$\lambda_d(n)\le\sin(\pi/(2p_d(n)))$ for $n>d$.
\end{thmK}
""", r"""$\lambda_d(n)\le\sin(\pi/(2p_d(n)))$ for $n>d$.
\end{thmK}
It is proved in Section~\ref{sec:hyperplanes}.
""")
r(r"""(a \emph{plank} is the closed region between two
parallel hyperplanes)""", r"""(a \emph{plank}, or \emph{slab}, is the closed region between two
parallel hyperplanes; its \emph{half-width} is half their distance)""")
r(r"""so $\lambda_2(5)\le0.1705$.""", r"""so $\lambda_2(5)\le0.1705$. (As these points are not on a circle, this does not answer the question above.)""")
# C2 Section 2
r(r"""and the $sa_i\in\R^2$ their lifts in $E_0^\perp$.""", r"""and the $sa_i\in\R^2$, with lifts $a_i$, their components in $E_0^\perp$.""")
r(r"""lifts $a^F_i=a_{k_i}$ and weights $c^F_{k_i}$ ($0\le i\le d-1$).""",
  r"""lifts $a^F_i=a_{k_i}$ and weights $c^F_{k_i}$ in the role of the $c_i$ ($0\le i\le d-1$).""")
r(r"""whose spanned hyperplanes all pass within $o(1)$ of the centre""", r"""whose spanned hyperplanes all pass within a distance $\delta(s)\to0$ (as $s\to0$) of the centre""")
r(r"""and each spanned hyperplane passes within $o(1)$ of the centre,""", r"""and each spanned hyperplane passes within a distance $\delta(s)\to0$ of the centre,""")
r(r"""where $G$ is the
    largest gap of the set of distinct directions of the $w_F$ mod $\pi$ ($G=\pi$ if the $w_F$ are all parallel).""",
  r"""where $G$ is the
    largest gap (Section~\ref{sec:intro-upper}) of the directions of the $w_F$ mod $\pi$.""")
r(r"""$\pi$ (as a set of distinct values; $G=\pi$ if they all agree mod $\pi$), then""", r"""$\pi$ (Section~\ref{sec:intro-upper}), then""")
# C3 Section 3
r(r"""Let $\delta=1/\log d$ ($\le\frac14$ for $d\ge55$;""", r"""Let $\delta=1/\log d$ (so $\delta\le\frac14$ and $1+2\delta\le\frac32$ for $d\ge55$;""")
# C4 Section 5
r(r"""Neither the conditions nor the proofs use that the hyperplanes are spanned by points.""",
  r"""Neither the conditions nor the proofs use the fact that the hyperplanes are spanned by points.""")
# C5 Section 6
r(r"""with $\pi$ the orthogonal projection onto $E^\perp\ni x$, $\dist(x,o+E)=|\pi(x-o)|\ge\ip x{\pi(x-o)}=\ip x{x-o}""",
  r"""with $\Pi$ the orthogonal projection onto $E^\perp\ni x$, $\dist(x,o+E)=|\Pi(x-o)|\ge\ip x{\Pi(x-o)}=\ip x{x-o}""")
r(r"""This gives Proposition~\ref{prop:flats-constr},
$\lambda^{(j)}_\Omega(n_M)\le R_j(\Omega)\vartheta_M$ with $\vartheta_M=\sqrt{m-1}/(M^{j+1}-1)$, from which (b) follows by choosing $M$.""",
  r"""This is Proposition~\ref{prop:flats-constr} (Appendix~\ref{app:flats}), from which (b) follows by choosing $M$.""")
r(r"""$p_d(n)/n^d\to\sigma_d\ge p_d(d+1)/(d+1)^d\ge(d+1)^{1-d}>0$ (Proposition~\ref{prop:B-blowup}(a)
and~(c)).""", r"""$p_d(n)/n^d\to\sigma_d>0$ (proof of the Main Theorem~(b)).""")
# C6 App A, App C outline
r(r"""of row $k$ of $\Theta$ (rows, not columns), let""", r"""of row $k$ of $\Theta$, let""")
r(r"""\emph{Outline.} Degenerate sets are handled directly, and a tetrahedron is normalised to a point $p$ of a box
$D\subset\R^9$ (the four offsets and stereographic coordinates of three facet normals) that satisfies conditions (F),
(N) and (O1)--(O3) below. Boxes $Q\subset D$ are certified by one of five tests: DOM, ORD and INF show that no point of
$Q$ satisfies (N), all of (O1)--(O3), or (F), respectively, and WIT (a witness point) and WIN (Lemma~\ref{lem:caps}) show
$\rho\ge s$ at every point of $Q$. The program bisects $D$ until every box is certified; floating point only proposes the
data of each test, and every test is checked in exact rational arithmetic. The certified boxes cover $D$, which gives $\rho(P)\ge s$ for every tetrahedron.""",
  r"""\emph{Outline.} We follow the plan of Section~\ref{sec:tetra}: degenerate sets are handled directly, a tetrahedron
is normalised to a point $p$ of a box $D\subset\R^9$ satisfying (F), (N) and (O1)--(O3) below, and the boxes of a
bisection of $D$ are certified by the tests DOM, ORD, INF (no point of the box satisfies (N), all of (O1)--(O3), or
(F), respectively) and WIT, WIN ($\rho\ge s$ at every point of the box).""")

bad = [o[:70] for o, n in R if s.count(o) != 1]
if bad:
    print('anchor count != 1:'); [print('  ', b) for b in bad]; sys.exit(1)
for o, n in R:
    s = s.replace(o, n)
print('replacements', len(R))
open(p, 'w').write(s)
