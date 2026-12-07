import re, sys
p='/home/user/planks/paper1/main_short.tex'; s=open(p).read()
def R(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt: sys.exit(f'COUNT {c} != {cnt}: {o[:100]!r}')
    s=s.replace(o,n)
def span_sub(start,end,pat,rep,expect):
    global s
    a=s.index(start); b=s.index(end,a)
    seg,n=re.subn(pat,rep,s[a:b])
    if n!=expect: sys.exit(f'span_sub {pat}: {n} != {expect}')
    s=s[:a]+seg+s[b:]
# ---------- B ----------
R(r"""$2\le j\le d-2$, equal-weight tubes in~\cite[Theorem~8.2]{AKP}""",
  r"""$2\le j\le d-2$, \cite[Theorem~8.2]{AKP} with all weights $1$""")
R(r"""% TODO verify ref: AKP Thm 8.2 vs Cor 8.3 for j=2
""", r"""% Checked 2026-12-07 in the same versions: BL Thm 3.1 allows cylinders l + B with B any measurable set (so tubes
% around arbitrary lines), and AKP Thm 8.2 (m >= 2) allows cylinders congruent to X x R^m; with X a (d-j)-ball of
% radius rho and unit weights both give exactly k rho^(d-j) >= beta_{d,j}; Cor 8.3 is the case m = 2.
""")
R(r"""shown~\cite[Table~1]{Haanpaa}.""", r"""shown~\cite[Table~1]{Haanpaa}.
% Checked 2026-12-07: Haanpaa's n'_ss(k) is the largest n such that Z_n has a k-element strict sum cover (sums of two
% distinct elements); Table 1 gives n'_ss(12) = 56 (non-strict: 63), Table 4 lists A_56.""")
R(r"""Res. Not. IMRN 2023, no.~13, 11684--11700, \url{https://doi.org/10.1093/imrn/rnac259};
arXiv:2112.05382.""", r"""Res. Not. IMRN 2023, no.~13, 11684--11700, \url{https://doi.org/10.1093/imrn/rnac259};
arXiv:2112.05382v5 (the numbering cited).""")
# ---------- C1: history/source comments ----------
for c in [
r"""% Source: certificates/lambda2_five/NOTES.md (exact quadtree certificate, refereed 2026-12-04, with an independent exact
% checker). Floating point: rho(P) = 0.1704421; the cluster limit has largest direction gap about 1.0904*pi/10.
% n=6,7: experiments/stability/NOTES.md Section 2.8 (B4, floating point); p_2(6), p_2(7): experiments/stability/p2_small.py (exact).
""",
r"""% 2026-12-07: (i) and (ii) rewritten with the parametrisation B_s; the earlier proof chose a basis y_i - y_{i0},
% (0,w) of the direction space (see the git history and experiments/lemma21_simplify/).
""",
r"""% Referees (2026-12-01, accept with fixes): first version (theta = 1/4) and sharpened version (theta = 1/log d).
% Referee numerics (exact/interval arithmetic, not in the repository's certificates): with theta = 1/log d and
% m = ceil(d^3 (log d)^3), the hypotheses hold for d = 98, 99, 100, 150, 200, 500, 1000, 2000 and fail for 55 <= d <= 97;
% N d!/m^d * 2 d log d = 0.44 (d = 100), 0.54 (d = 2000). Random sets with mu = 2 log N covered Z_N in all exact tests
% (e.g. d = 3, m = 1147, N = 7893667). Details: experiments/random_seeds/NOTES.md.
""",
r"""% Second-moment proof (2026-12-07): experiments/bang_second_moment/ (first version 1/134, refereed) and
% experiments/bang_second_moment/improved/ (two caps, refereed). It replaces the earlier pole-ball criteria
% (Lemmas pole and criteria, Table of parameter rows, Figure fig7_pole; constants 1/600, 1/300, 1/50, 1/180, 1/90, 1/40).
% Lemma second-moment was then split into Lemmas two-caps and incidences, with a shorter proof of the latter
% (experiments/bang_second_moment/simplified/, refereed).
% Proposition prop:alld was first stated with seven rational cases (1/36 for d>=2, 1/30 for d>=3, 1/26 for d>=8,
% 1/25 for d>=11; certificates/second_moment/check_second_moment.py) and then simplified to one case (1/45).
""",
r"""% 2026-12-07: six-arc proof. It replaces the earlier proof by caps and the one-dimensional Helly theorem (see the git
% history). The vertex-enumeration version of the last step (certificates/lambda2_three_sixarc/) was replaced the
% same day by the hand argument "Sine products" / "A linear condition" / "The four pieces".
% Later the same day "Sine products" was shortened: convex hexagon in the (c,s)-plane plus log-concavity of sigma
% (experiments/three_points_simplify/).
""",
r"""% Sources: experiments/simplex_d3/local_lemma.md (d = 3; proof refereed 2026-12-03; floating-point check
% window_check.py; Step 1 for M <= 3/5: addendum there, interval check step1_interval.py) and
% experiments/simplex_d4/proof.md, Proposition 3 (all d; refereed 2026-12-07; exact constants: exact_checks.py).
""",
r"""% Source: experiments/simplex_d3/NOTES.md (search.py, log_d3_seeds0-63.txt, log_d4_seeds0-39.txt; floating point;
% not in certificates/); earlier local search: experiments/generalise/NOTES.md, Section 7.
""",
r"""% Source: certificates/lambda3_four/NOTES.md (proof refereed in four parts 2026-12-05/06, fixes applied).
"""]:
    R(c,'')
# ---------- C2 renames ----------
R(r"""to three lines through $b=(1,0)$""", r"""to three lines through $b=(1,0)$""")  # already done in A8 (sanity)
R(r"""$\phi_*=\max_{y\in\Sph^{m-1}}\min_F\angle(y,\R w_F)\in[0,\pi/2]$.""",
  r"""$\phi_*=\max_{v\in\Sph^{m-1}}\min_F\angle(v,\R w_F)\in[0,\pi/2]$, a maximum of a continuous function on $\Sph^{m-1}$.""")
R(r"""(take $y=z_2/|z_2|\in\Sph^{m-1}$)""", r"""(take $v=z_2/|z_2|\in\Sph^{m-1}$)""")
R(r"""attained at $x=(0,y)$ for a unit vector $y$ attaining $\phi_*$; this maximum exists, as
$y\mapsto\min_F\angle(y,\R w_F)$ is continuous on $\Sph^{m-1}$. For $j=d-1$, the angle from $y\in\Sph^1$""",
  r"""attained at $x=(0,v)$ for a unit vector $v$ attaining $\phi_*$; this maximum exists, as
$v\mapsto\min_F\angle(v,\R w_F)$ is continuous on $\Sph^{m-1}$. For $j=d-1$, the angle from $v\in\Sph^1$""")
# lambda in Lambda -> beta in Lemma 2.1 proof (i)
a=s.index(r"""(i) Let $\Lambda=\{\lambda\in\R^{j+1}"""); b=s.index(r"""(ii) By (i), $\mathcal M_s""",a)
seg=s[a:b]; assert r'\beta' not in seg
seg,n=re.subn(r'\\lambda(?![a-zA-Z])',r'\\beta',seg); print('lambda->beta',n)
s=s[:a]+seg+s[b:]
# App D: y -> v for unit vectors in the sin phi_* paragraph
a=s.index(r"""\emph{$\sin\phi_*\le\vartheta_M$.}"""); b=s.index(r"""\sin\phi_*\le\vartheta_M$.""",a+40)+30
seg=s[a:b]; print('AppD seg has v?', bool(re.search(r'(?<![a-zA-Z\\])v(?![a-zA-Z])',seg)))
s_appD=seg
# App A: Delta -> Upsilon
span_sub(r"""\emph{A sublattice of the kernel.}""", r"""\bar\Delta""", r'\\Delta(?![a-zA-Z])', r'\\Upsilon', 4)
# ---------- C3 ----------
R(r"""Fix a $d$-subset $F$, listed in any order;""", r"""Fix a $d$-subset $F$ and index its elements $0,\dots,d-1$ in any order;""")
R(r"""By Lemma~\ref{lem:B-lemma2-flats}(ii), as $s\to0$ the hyperplane through the $y_k(s)$, $k\in F$, tends to""",
  r"""By Lemma~\ref{lem:B-lemma2-flats}(ii), as $s\to0$ the hyperplane through the $y_k(s)$, $k\in F$ (affinely independent
by the proof below), tends, uniformly on bounded sets in the sense of distance functions, to""")
R(r"""Let $d\ge3$ and $0<\delta\le\frac14$, and let $n_0,N$""", r"""Let $d\ge2$ and $0<\delta\le\frac14$, and let $n_0,N$""")
R(r"""($\le\frac14$ for $d\ge55$)""", r"""($\le\frac14$ for $d\ge55$; the other hypotheses hold only for larger $d$, which suffices)""")
R(r"""$i=1,\dots,k$ (not necessarily distinct)""", r"""$i=1,\dots,k$ with $k\ge1$ (not necessarily distinct)""")
R(r"""so that $\cos\psi_H:=\ip{u_H}v\ge0$ with""", r"""so that $\cos\psi_H:=\ip{u_H}v\ge0$ (either orientation if $\ip{u_H}v=0$) with""")
R(r"""In the same range, $v$ is as in Lemma~\ref{lem:tilt}, the \emph{height} of $x$""",
  r"""In the same range, fix $v$ as in Lemma~\ref{lem:tilt} (Lemma~\ref{lem:two-caps} below holds for every unit vector $v$);
the \emph{height} of $x$""")
R(r"""as $\Delta$ is odd and increasing on $[s-1,1-s]$ (its derivative is
$f(s+t)+f(s-t)>0$).""", r"""as $\Delta$ is odd and increasing on $[s-1,1-s]$ (its derivative
$f(s+t)+f(s-t)$ is positive on the open interval).""")
R(r"""(with $K=4$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b))""",
  r"""(with $K=4$ and $s=\sin(\pi/8)$; $\mu=\frac35$ is admissible by Lemma~\ref{lem:W}(b); the labelling is fixed for the whole box)""")
R(r"""So we may first fix the sign of $(u_1,m_1)$ and rotate $u_1$ to $e_3$, then fix the signs of
$u_2,u_3,u_4$, then rotate about $e_3$, and finally apply $(x,y,z)\mapsto(x,-y,z)$, which fixes $e_3$, $u_2$ and the
offsets. Afterwards $m_1\ge0$, $u_1=e_3$, $u_2=(x_2,0,z_2)$ with $x_2,z_2\ge0$, $u_3$ and $u_4$ have nonnegative third
coordinate, and $u_3$ has nonnegative second coordinate.""",
  r"""So we may first fix the sign of $(u_1,m_1)$ so that $m_1\ge0$, and rotate $u_1$ to $e_3$; then fix the signs of
$u_2,u_3,u_4$ so that their third coordinates are nonnegative; then rotate about $e_3$ so that $u_2=(x_2,0,z_2)$ with
$x_2\ge0$ (and $z_2\ge0$); and finally, if needed, apply $(x,y,z)\mapsto(x,-y,z)$, which fixes $e_3$, $u_2$, the offsets
and third coordinates, so that $u_3$ has nonnegative second coordinate.""")
R(r"""and hence $n^d\lambda^{(d-1)}_\Omega(n)\ge d!\,W/2$ for all $n>d$.""",
  r"""and hence $n^d\lambda^{(d-1)}_\Omega(n)\ge d!\,W/2$; these lower bounds hold for all $n\ge d$.""")
R(r"""Since $\dist(tx,H)=t\dist(x,H)$ for central""", r"""Since $\dist(tx,H)=t\dist(x,H)$ for $t\ge0$ and central""")
R(r"""attained by the regular pencil: a factor $\pi/2$ worse""", r"""attained by the regular pencil: asymptotically a factor $\pi/2$ worse""")
# ---------- C4 ----------
R(r"""Proposition~\ref{prop:B-random} is the additive analogue of the random covering codes""",
  r"""Lemma~\ref{lem:B-random} is the additive analogue of the random covering codes""")
R(r"""(Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give $(2+o(1))\,d\log d$""",
  r"""(Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give $(2+o(1))\,d\log d$""")
R(r"""and Proposition~\ref{prop:B-random}
is a variant of S\'andor's""", r"""and Lemma~\ref{lem:B-random}
is a variant of S\'andor's""")
R(r"""Row~1 is the case $d=2$ of row~2, times $2!$;""", r"""Row~1 is the case $d=2$ of row~2, times $2!$, with $\sigma_2\ge7/18$ (Lemma~\ref{lem:B-seed});""")
R(r"""This factor gives $\pi$ in place of""", r"""The factor $2$ in Proposition~\ref{prop:B-random} gives $\pi$ in place of""")
R(r"""\begin{equation}\label{eq:window-W}""", r"""\begin{equation*}""")
# close that equation
a=s.index(r"""\begin{equation*}"""); b=s.index(r"""\end{equation}""",a)
s=s[:b]+r"""\end{equation*}"""+s[b+len(r"""\end{equation}"""):]
R(r"""explicit constants for the ball in~\eqref{eq:flats-bounds}, Section~\ref{sec:flats}).""",
  r"""explicit constants for the ball in~\eqref{eq:flats-bounds}, Section~\ref{sec:flats}; ellipsoids in
Remark~\ref{rem:ellipsoid}).""")
R(r"""\href{https://github.com/michael-werman/planks/blob/main/paper1/COMPUTATIONS.md}{\nolinkurl{https://github.com/michael-werman/planks/blob/main/paper1/COMPUTATIONS.md}}""",
  r"""\href{https://github.com/michael-werman/planks/blob/main/paper1/COMPUTATIONS.md}{\nolinkurl{paper1/COMPUTATIONS.md}}""")
R(r"""Lemma~\ref{lem:caps}. The latter makes the search finite.""",
  r"""Lemma~\ref{lem:caps}. The latter is what lets the search terminate near the pencil (this is not used in the proof).""")
R(r"""For spanned $j$-flats in a compact body $\Omega$ the covering radius has a universal order of magnitude,
$\lambda^{(j)}_\Omega(n)=\Theta(n^{-(j+1)/(d-j)})$ for fixed $d$, $j$ and $\Omega$ (Theorem~\ref{thm:flats}).""",
  r"""For spanned $j$-flats in a compact body $\Omega$, the least covering radius over $n$-point sets has a universal order
of magnitude, $n^{-(j+1)/(d-j)}$ for fixed $d$, $j$ and $\Omega$ (Theorem~\ref{thm:flats}).""")
# ---------- C5 ----------
R(r"""By Lemma~\ref{lem:B-lemma2-flats}(iii), only the directions of the $w_F$ enter the bound. For lines in $\R^m$ we use
grids of directions in place of the additive bases of $\Z_N$ used for the circle $\R/\pi\Z$ (Section~\ref{sec:pd}). A
direction""", r"""We use grids of directions (Section~\ref{sec:flats}). A
direction""")
R(r"""The
constant $s$ cannot be increased: for the pencil itself ($M=\alpha=0$),
$\max_{x\in\ball^d}\min_k\dist(x,H_k)=s$. Indeed, if $y$ is the orthogonal projection of $x\in\ball^d$ to the plane of
$e_1,e_2$, then $\dist(x,H_k)=|\ip y{q_k}|$; the $K$ lines in this plane orthogonal to the $q_k$ cut it into $2K$
sectors of angle $\pi/K$, so $\min_k|\ip y{q_k}|\le|y|\sin(\pi/(2K))\le s$, with equality for unit vectors $x=y$
bisecting a sector.""",
  r"""The
constant $s$ cannot be increased: for the pencil itself ($M=\alpha=0$), $\dist(x,H_k)=|\ip y{q_k}|$ with $y$ the
projection of $x$ to the plane of $e_1,e_2$, and the lines orthogonal to the $q_k$ cut this plane into sectors of angle
$\pi/K$; so $\max_{x\in\ball^d}\min_k\dist(x,H_k)=s$, attained at unit vectors bisecting a sector.""")
R(r"""every test is checked in exact rational arithmetic. Why the bisection terminates is not part of
the proof (Section~\ref{sec:tetra}). The certified""", r"""every test is checked in exact rational arithmetic. The certified""")
R(r"""We bound $\sum_H(s_H^2+\delta_H^2)$ from below by covering two caps
(Lemma~\ref{lem:two-caps}), and the larger sum $\sum_F(s_F^2+\delta_F^2)$ from above through the points on the
hyperplanes (Lemma~\ref{lem:incidences}); the tilt budget then gives Lemma~\ref{lem:second-moment}.""",
  r"""Lemmas~\ref{lem:two-caps} and~\ref{lem:incidences} bound $\sum_H(s_H^2+\delta_H^2)$ below and the larger
$\sum_F(s_F^2+\delta_F^2)$ above.""")
R(r"""Main Theorem~(b). The three levels are as follows. $p_d(n)$ is the order of the largest cyclic group all of whose
residues are sums of $d$ distinct elements of an $n$-subset; $\sigma_d$ measures how efficient such restricted bases
can be as $n\to\infty$; and the Construction Theorem turns this efficiency into geometry, giving
$\lambda_d(n)\le\sin(\pi/(2p_d(n)))$ for $n>d$ and hence $\limsup_nn^d\lambda_d(n)\le\pi/(2\sigma_d)$.""",
  r"""Main Theorem~(b). There are three levels: $p_d(n)$ is the order of the largest cyclic group all of whose
residues are sums of $d$ distinct elements of an $n$-subset; $\sigma_d$ measures how efficient such restricted bases
can be as $n\to\infty$; and the Construction Theorem turns this efficiency into geometry.""")
# ---------- C6 ----------
R(r"""with $\lambda_d(n)$ the infimum of their half-width.""", r"""with $\lambda_d(n)$ the infimum of the half-width needed.""")
R(r"""a point off their hyperplane gives a spanned hyperplane meeting theirs.""",
  r"""a point off their hyperplane gives a spanned hyperplane meeting theirs. So spanned hyperplanes cannot imitate the
parallel slabs that attain Bang's bound.""")
R(r"""checked in exact rational arithmetic with an independent second check, which nothing else uses,""",
  r"""which nothing else uses, checked in exact rational arithmetic with an independent second check,""")
R(r"""not known to be linear~\cite[Problem~40]{Green}""", r"""which are not known to be linear~\cite[Problem~40]{Green}""")
R(r"""(values for $n\le11$; it cites~\cite{FM}).""", r"""(values for $n\le11$; the OEIS entry cites~\cite{FM}).""")
R(r"""(extremal for $d=2,3$, and""", r"""(extremal, as a limit of simplices, for $d=2,3$, and""")
open(p,'w').write(s); print('BC done')
