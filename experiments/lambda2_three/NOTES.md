# lambda_2(3) = 1/2 — exploration and a computer-assisted proof

Folder: `experiments/lambda2_three/` (explorations, floating point). The exact certificate is in
`certificates/lambda2_three/` (scripts, logs, README). Refereed: accept with fixes, fixes applied (`referee_report.md`).
Problem: Open problem (op:small) of `paper1/main.tex`: for three non-collinear points of the closed unit disc
$B$, with side lines $L_1,L_2,L_3$, is $\inf\rho = 1/2$? Here $\rho=\max_{x\in B}\min_i \operatorname{dist}(x,L_i)$.

**Result.** For every triangle with vertices in $B$ there is a point $X$ of the unit circle with
$\operatorname{dist}(X,L_i)\ge 1/2$ for $i=1,2,3$. So $\rho\ge 1/2$, and with Proposition (smalln)(i) of the paper,
$\lambda_2(3)=1/2$. The proof is a short reduction (Sections 2–3), three lemmas proved by hand (Section 5), and an
exact-arithmetic branch-and-bound certificate (Section 6). No literature is used.

Every number in Section 1 is **floating point** (exploration only); Section 6 is exact.

---------------------------------------------------------------------------------------------------------------------

## 1. Numerics (FLOATING POINT)

* `rho.py`: computes $\rho$ by enumerating all candidate maximisers. $f(x)=\min_i|u_i\cdot x-c_i|$ is concave and
  piecewise affine on each cell of the arrangement, so its maximum over $B$ is attained at (a) a point equidistant from three
  lines (incentre/excentres) lying in $B$, (b) a point of the circle on an angle bisector of two lines, or (c) a point
  $\pm u_i$ of the circle. It is cross-checked against grids (`log_rho_test.txt`: 200 random triangles; the grid value never
  exceeds the candidate value; the largest difference is $1.0\cdot10^{-4}$, the grid resolution).
* `optimize.py 3 300 0` (`log_opt_n3_seed0.txt`): 300 random starts (uniform in $B$, small clusters, on the circle),
  Nelder–Mead with restarts. The best value is $0.5000000000$, and **no run is below $1/2-10^{-9}$**. All of the best runs
  converge to an inscribed equilateral triangle, in any rotation.
* `circle_only.py` (`log_circle_only.txt`): the same search for $\rho_{\rm circ}=\max_{|x|=1}\min_i\operatorname{dist}$
  (circle points only) also gives minimum $0.5000000000$. This suggested the theorem in the form proved below.
* Equality and near-equality configurations (all floating point):
  1. the inscribed equilateral triangle ($\rho=1/2$, attained at $0$ and at the three arc midpoints);
  2. small near-equilateral clusters at the centre ($\rho\to1/2$; already in the paper);
  3. **a third limit, which is new:** tiny triangles at a boundary point $P$ whose side directions make angles
     $-30^\circ,0^\circ,30^\circ$ with the inward normal at $P$ (triangle angles $120^\circ,30^\circ,30^\circ$). For the
     limiting concurrent lines through $P$, $\rho=1/2$ exactly: $f=1/2$ at the four circle points seen from $P$ at
     $\pm15^\circ$ and $\pm60^\circ$ from the normal. `boundary_cluster.py` (`log_boundary_cluster.txt`): minimising
     $\rho$ over small triangles near this configuration drives the size to $0$, and $\rho\downarrow1/2$
     ($0.500000022$ at size $1.8\cdot10^{-8}$).
  4. `concurrent_lines.py` (`log_concurrent_lines.txt`): for three concurrent lines through a point at distance $q$ from the
     centre, the minimum of $\rho$ over the directions is $0.5$ at $q=0$, rises to $0.5818$ at $q=0.5$, and falls back to
     $0.5$ at $q=1$. So only the centre and the boundary give $1/2$.
  1–3 are exactly the points where the certificate of Section 6 needs the hand lemmas EQ, CEN and BC.
* Families: none was found apart from these three, so $1/2$ is not attained by a family. For example, the equilateral
  triangles centred at $0$ with circumradius $R\in(0,1)$ have $\rho>1/2$; at the centre and the arc-midpoint directions one
  gets $\min(1-R/2,(1+R)/2)>1/2$. Whether the inscribed equilateral triangle is the only triangle with $\rho=1/2$ is **not
  proved** (only supported numerically).
* `check_param.py` (`log_check_param.txt`): 200 000 random triangles (uniform, inscribed, and tiny clusters down to size
  $10^{-4}$). For each one: the parametrisation of Section 2 satisfies the constraints (V); whenever a triple passes the cap
  test of Lemma 3, the explicit point it gives has $f\ge1/2$ directly; and some triple always passes. 0 inconsistencies.

Explorations that did *not* lead to a proof (kept for the record; all floating point): the six-point/arc formulation
(`six_points.py`, `mid_rules.py`, `gap_conditions.py`, `gap_rules*.py`, `caseB_*.py`, `explore_fail.py`, `implied.py`):
the best of the six arc midpoints always works numerically, but no simple rule picks the right arc. Other things that
fail: "largest arc", "largest angle", the maximiser of $\prod|X-X_j|$ (`maxprod.py`, down to $0.386$), the six points
$\pm u_i$ (`normals_test.py`, down to $0.002$), and pushing the vertices radially to the circle (not monotone,
`monotone_test.py`). Bang's sign argument gives $\rho\ge1/2$ for every triangle whose side directions are those of an
equilateral triangle, in any position and of any size (Remark 7.2). It gives nothing for other shapes.

---------------------------------------------------------------------------------------------------------------------

## 2. Set-up and the vertex constraints

Let $T$ be a triangle with vertices in $B$ and side lines $L_1,L_2,L_3$ (pairwise non-parallel). Write
$e(\theta)=(\cos\theta,\sin\theta)$. Label the lines and choose unit normals $u_j=e(\psi_j)$ so that
$\psi_1<\psi_2<\psi_3<\psi_1+\pi$ (the lines are labelled in increasing order of $\psi$; the orientation of each normal is
fixed by asking $\psi_j\in[\psi_1,\psi_1+\pi)$). Put
$$\alpha_1=\psi_2-\psi_1,\quad \alpha_2=\psi_3-\psi_2,\quad \alpha_3=\psi_1+\pi-\psi_3 ,$$
so $\alpha_i>0$ and $\alpha_1+\alpha_2+\alpha_3=\pi$. (These are the angles of $T$; this is not used.) Write $L_j=\{x:\langle x,u_j\rangle=p_j\}$.
Each $L_j$ contains two distinct points of $B$, so $|p_j|<1$. Let $\tau_j\in(-\pi/2,\pi/2)$ be defined by
$p_j=-\sin\tau_j$.

Extend the indices to $1,\dots,6$: $\psi_{j+3}=\psi_j+\pi$, $u_{j+3}=-u_j$, $p_{j+3}=-p_j$, $\tau_{j+3}=-\tau_j$, and
$\alpha_{j+3}=\alpha_j$. Then $L_{j+3}=L_j$ as a set (with the opposite normal), $\psi_{j+1}-\psi_j=\alpha_j$ for all $j$
(indices mod 6), and $\alpha_j+\alpha_{j+1}+\alpha_{j+2}=\pi$ for every $j$.

**Lemma 1 (vertex constraints).** $|\tau_{j+1}-\tau_j|\le\alpha_j$ for all $j$. Equivalently:
$$(V)\qquad |\tau_2-\tau_1|\le\alpha_1,\qquad |\tau_3-\tau_2|\le\alpha_2,\qquad |\tau_1+\tau_3|\le\alpha_3 .$$

*Proof.* Lines $j$ and $j+1$ are two different side lines (since $j\not\equiv j+1 \bmod 3$), so they meet at a vertex $V$, and
$|V|\le1$. Let $h(\theta)=\arccos\langle V,e(\theta)\rangle\in[0,\pi]$. Since $\langle V,u_j\rangle=p_j=\cos(\pi/2+\tau_j)$
and $\pi/2+\tau_j\in[0,\pi]$, we have $h(\psi_j)=\pi/2+\tau_j$. Likewise $h(\psi_{j+1})=\pi/2+\tau_{j+1}$; this also holds
for $j+1>3$, because $u_{j+1}=-u_{j-2}$ and $p_{j+1}=-p_{j-2}$. So it is enough to show that $h$ is 1-Lipschitz; then
$|\tau_{j+1}-\tau_j|\le\psi_{j+1}-\psi_j=\alpha_j$.

Write $V=r\,e(\varphi)$ with $r\le1$, so $h(\theta)=\arccos(r\cos(\theta-\varphi))$.
* If $r<1$, then $h$ is differentiable and
  $|h'|=r|\sin(\theta-\varphi)|/\sqrt{1-r^2\cos^2(\theta-\varphi)}\le1$, because $r^2\sin^2\le1-r^2\cos^2\iff r^2\le1$.
* If $r=1$, then $h(\theta)$ is the angular distance from $\theta$ to $\varphi$, which is 1-Lipschitz.

The three inequalities in (V) are the cases $j=1,2,3$; the cases $j=4,5,6$ are the same inequalities. $\square$

---------------------------------------------------------------------------------------------------------------------

## 3. Caps and triples

For $X=e(\theta)$, the signed distance from $X$ to $L_j$ in the direction of $u_j$ is
$\langle X,u_j\rangle-p_j=\cos(\theta-\psi_j)+\sin\tau_j$. Define, for $\tau\in[-\pi/2,\pi/2]$,
$$R(\tau)=\arccos\Bigl(\tfrac12-\sin\tau\Bigr)\quad(\tau\ge-\pi/6),\qquad \text{cap empty}\quad(\tau<-\pi/6).$$

**Lemma 2 (caps).** $\cos(\theta-\psi_j)+\sin\tau_j\ge\frac12$ if and only if $\tau_j\ge-\pi/6$ and the angular distance
from $\theta$ to $\psi_j$ is at most $R(\tau_j)$. Call this closed arc $\mathrm{Cap}_j$. Every $X\in\mathrm{Cap}_j$ has
$\operatorname{dist}(X,L_j)\ge1/2$ (for $j\le3$; for $j\ge4$ the line is $L_{j-3}$).

*Proof.* The inequality says $\cos(\theta-\psi_j)\ge\frac12-\sin\tau_j$. If $\tau_j<-\pi/6$, the right-hand side exceeds 1,
so there is no solution. Otherwise the right-hand side lies in $[-\frac12,1]$, and the inequality holds exactly when
$|\theta-\psi_j|\le\arccos(\frac12-\sin\tau_j)$ (taken mod $2\pi$). $\square$

**Facts about $R$.**
* (R1) $R$ is continuous and increasing on $[-\pi/6,\pi/2]$, because $\sin$ is increasing there and $\arccos$ is decreasing.
  Its values: $R(-\pi/6)=0$, $R(0)=\pi/3$, $R(\pi/6)=\pi/2$, $R(\pi/2)=2\pi/3$.
* (R2) $R(t)\ge\pi/3+t$ for $t\in[0,\pi/6]$.
  *Proof.* Since $\pi/3+t\in[0,\pi]$, the claim is equivalent to $\frac12-\sin t\le\cos(\pi/3+t)=\frac12\cos t-\frac{\sqrt3}2\sin t$.
  That is $\frac{1-\cos t}2\le(1-\frac{\sqrt3}2)\sin t$, i.e. $\sin^2\frac t2\le(2-\sqrt3)\sin\frac t2\cos\frac t2$, i.e.
  $\tan\frac t2\le2-\sqrt3=\tan\frac\pi{12}$, which holds for $0\le t\le\pi/6$. $\square$
* (R3) $R$ is $C^2$ near $0$, with $R'(0)=2/\sqrt3$ and
  $R''(t)=\dfrac{-\sin t\,(1-g^2)-g\cos^2t}{(1-g^2)^{3/2}}$ where $g=\frac12-\sin t$ (checked with sympy).

**Lemma 3 (a triple gives the point).** Fix $c\in\{1,\dots,6\}$, write $R_j=R(\tau_j)$, and suppose that
$\tau_{c-1},\tau_c,\tau_{c+1}\ge-\pi/6$ and
$$(A)\ R_{c-1}+R_c\ge\alpha_{c-1},\qquad(B)\ R_c+R_{c+1}\ge\alpha_c,\qquad(C)\ R_{c-1}+R_{c+1}\ge\alpha_{c-1}+\alpha_c .$$
Then some $X$ on the unit circle has $\operatorname{dist}(X,L_i)\ge1/2$ for $i=1,2,3$.

*Proof.* Lift to the line, putting the centres at $0$, $\alpha_{c-1}$ and $\alpha_{c-1}+\alpha_c$. The caps become the
intervals $[-R_{c-1},R_{c-1}]$, $[\alpha_{c-1}-R_c,\alpha_{c-1}+R_c]$ and $[\alpha_{c-1}+\alpha_c-R_{c+1},\dots]$. Since the
centres are increasing, (A), (B), (C) say that these intervals intersect pairwise. By Helly in dimension 1 they have a common
point, and its image $X$ on the circle lies in the three caps. The indices $c-1,c,c+1$ are distinct mod 3, so the three caps
belong to the three different lines, and Lemma 2 gives the distance bounds. $\square$

(Heuristic remark, not proved and not used: a passing triple means that one of the six unbounded cells of the arrangement, shrunk by $1/2$, meets the
circle. Three of these cells are the vertical angles at the vertices; the other three are the regions beyond the sides.)

---------------------------------------------------------------------------------------------------------------------

## 4. The statement to prove

**Proposition P.** Let $\alpha_1,\alpha_2,\alpha_3\ge0$ with $\sum\alpha_i=\pi$, and let $\tau_1,\tau_2,\tau_3\in[-\pi/2,\pi/2]$
satisfy (V). Then some $c\in\{1,\dots,6\}$ satisfies the hypothesis of Lemma 3.

**Theorem.** For every triangle with vertices in the closed unit disc there is a point $X$ of the unit circle at distance at
least $1/2$ from all three side lines. Hence $\rho\ge1/2$ for every three non-collinear points of $B$, and
$\lambda_2(3)=1/2$, using Proposition (smalln)(i) of the paper for $\le$.

*Proof.* By Lemma 1, the data $(\alpha,\tau)$ of the triangle satisfy the hypotheses of Proposition P. Then apply Lemma 3. $\square$

The **symmetry** used below: shifting all indices by one (cap $j\mapsto j+1$) preserves (V) and the triple conditions. So
does reversing the cyclic order. Hence a lemma proved for one labelling holds for all its shifts.

---------------------------------------------------------------------------------------------------------------------

## 5. The three lemmas proved by hand

Throughout, $(\alpha,\tau)$ satisfies the hypotheses of Proposition P. Indices are taken mod 6 for $\tau$ and caps, and
mod 3 for $\alpha$.

**Lemma BC (boundary cluster).** If two adjacent caps have $\tau_j\ge\pi/6$ and $\tau_{j+1}\ge\pi/6$, then a triple passes.

*Proof.* By (R1), $R_j,R_{j+1}\ge\pi/2$, so $R_j+R_{j+1}\ge\pi\ge$ any $\alpha$. Also
$R_j\ge\pi/2\ge2\pi/3-\tau_j$ and $R_{j+1}\ge2\pi/3-\tau_{j+1}$.

*Case $\tau_{j+2}\ge0$.* Take the triple $(j,j+1,j+2)$. Then $R_{j+2}\ge\pi/3\ge\pi/3-\tau_{j+2}$, so all caps are
non-empty. The constraint between caps $j+2$ and $j+3$ gives
$\alpha_{j+2}\ge|\tau_{j+3}-\tau_{j+2}|=\tau_j+\tau_{j+2}\ge\pi/6$.
* (A): $R_j+R_{j+1}\ge\pi\ge\alpha_j$.
* (B): $R_{j+1}+R_{j+2}\ge\pi/2+\pi/3=5\pi/6\ge\pi-\alpha_{j+2}\ge\alpha_{j+1}$.
* (C): $R_j+R_{j+2}\ge\pi-\tau_j-\tau_{j+2}\ge\pi-\alpha_{j+2}=\alpha_j+\alpha_{j+1}$.

*Case $\tau_{j+2}<0$.* Take the triple $(j-1,j,j+1)$. Here $\tau_{j-1}=-\tau_{j+2}>0$, so $R_{j-1}\ge\pi/3\ge\pi/3-\tau_{j-1}$.
The constraint between caps $j+1$ and $j+2$ gives $\alpha_{j+1}\ge\tau_{j+1}-\tau_{j+2}=\tau_{j+1}+\tau_{j-1}\ge\pi/6$.
* (A): $R_{j-1}+R_j\ge5\pi/6\ge\pi-\alpha_{j+1}\ge\alpha_{j-1}$.
* (B): $R_j+R_{j+1}\ge\pi\ge\alpha_j$.
* (C): $R_{j-1}+R_{j+1}\ge\pi-\tau_{j-1}-\tau_{j+1}\ge\pi-\alpha_{j+1}=\alpha_{j-1}+\alpha_j$. $\square$

**Lemma EQ (inscribed equilateral).** Let
$N_{eq}^{+}=\{|\alpha_i-\pi/3|\le\pi/12\ (i=1,2,3),\ |\tau_1-\pi/6|,|\tau_2+\pi/6|,|\tau_3-\pi/6|\le\pi/12\}$, and let
$N_{eq}^-$ be its image under $\tau\mapsto-\tau$. On $N_{eq}^\pm$ a triple passes.

*Proof.* Take $N_{eq}^+$; the case $N_{eq}^-$ follows by the shift $j\mapsto j+3$.

First, one of $\tau_2,\ \tau_4=-\tau_1,\ \tau_6=-\tau_3$ is $\ge-\pi/6$. Otherwise $\tau_2<-\pi/6$, $\tau_1>\pi/6$ and
$\tau_3>\pi/6$, and (V) gives $\alpha_1\ge\tau_1-\tau_2>\pi/3$, $\alpha_2\ge\tau_3-\tau_2>\pi/3$ and
$\alpha_3\ge\tau_1+\tau_3>\pi/3$. This contradicts $\sum\alpha_i=\pi$. (This step does not use the neighbourhood.)

On $N_{eq}^+$, the caps $1,3,5$ have $\tau_1,\tau_3,-\tau_2\in[\pi/12,\pi/4]$. By (R1) and (R2) their radii are at least
$R(\pi/12)\ge5\pi/12\ge\max_i\alpha_i$. Every sum of two angles is $\pi-\alpha_k\le3\pi/4\le5\pi/6$.

Take the triple whose middle cap is the non-empty even cap: $(1,2,3)$, $(3,4,5)$ or $(5,6,1)$. Its outer caps are odd. In
(A) and (B), the outer radius alone is at least the angle (the middle radius is $\ge0$). In (C), the two outer radii sum to at
least $5\pi/6\ge$ the sum of the two angles. $\square$

**Lemma CEN (centre cluster).** Let $\delta=\pi/24$ and $N_{cen}=\{|\alpha_i-\pi/3|\le\delta,\ |\tau_i|\le\delta\}$. On
$N_{cen}$ a triple passes.

*Proof.* (A)/(B) and non-emptiness hold for every triple: all $|\tau_j|\le\delta<\pi/6$, and every radius is at least
$R(-\delta)$. Taylor's theorem with (R3) and the bound $|R''|\le1.6$ on $[-\delta,\delta]$ (below) give
$$R(t)\ge\frac\pi3+kt-Kt^2\qquad(|t|\le\delta,\ k=2/\sqrt3,\ K=0.8).\qquad(*)$$
So $2R(-\delta)\ge3\pi/8\ge\max\alpha_i$, an exact check.

For (C), there are six triples, two per vertex:
* triples $(1,2,3)$ and $(4,5,6)$ need $R(\sigma x)+R(\sigma z)\ge\pi-\alpha_3$;
* triples $(2,3,4)$ and $(5,6,1)$ need $R(\sigma y)+R(-\sigma x)\ge\pi-\alpha_1$;
* triples $(3,4,5)$ and $(6,1,2)$ need $R(\sigma z)+R(-\sigma y)\ge\pi-\alpha_2$.

Here $(x,y,z)=(\tau_1,\tau_2,\tau_3)$, $\sigma=+1$ for the first triple of each pair and $-1$ for the second. Put
$s_3=x+z$, $s_1=y-x$, $s_2=z-y$, and $(p_3,q_3)=(x,z)$, $(p_1,q_1)=(y,-x)$, $(p_2,q_2)=(z,-y)$, so $s_i=p_i+q_i$. Let
$a_i=\alpha_i-\pi/3$; then $\sum a_i=0$.

By $(*)$, for the vertex $i$ with $\sigma=\operatorname{sign}s_i$, the slack of (C) is at least $k|s_i|+a_i-K(p_i^2+q_i^2)$.
Let $S=|s_1|+|s_2|+|s_3|$. Inverting, $x=(s_3-s_1-s_2)/2$, $y=(s_3+s_1-s_2)/2$ and $z=(s_3+s_1+s_2)/2$, so $|x|,|y|,|z|\le S/2$
and $p_i^2+q_i^2\le S^2/2$.

Choose $i$ maximising $k|s_i|+a_i$. Its value is at least the average, $\frac13\sum(k|s_i|+a_i)=kS/3$. So the slack is at least
$kS/3-KS^2/2\ge0$ whenever $S\le2k/(3K)=5/(3\sqrt3)$. On $N_{cen}$, $S\le6\delta=\pi/4\le5/(3\sqrt3)$, i.e.
$27\pi^2\le400$, an exact check.

The bound $|R''|\le1.6$ on $[-\delta,\delta]$, each step checked exactly in `certificates/lambda2_three/cen_constants.py` (log `cen_constants.log.txt`):
* $|\sin t|\le\sin(\pi/24)\le0.1306$, so $g\in[0.3694,0.6306]$;
* $1-g^2\ge0.6023$, so $(1-g^2)^{3/2}\ge0.4674$;
* $|\text{numerator}|\le0.1306\,(1-0.3694^2)+0.6306\le0.7435$;
* $0.7435/0.4674\le1.6$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 6. The computer part (EXACT arithmetic certificate)

`certificates/lambda2_three/cert_lambda2_three.py`, log `cert_lambda2_three.log.txt` there (see its README).

* Command: `cd certificates/lambda2_three && python3 cert_lambda2_three.py 60`.
* Run: Python 3.13.18; the script is identified by the SHA-256 in the log. Runtime 1.7 s; exit status 0.
* Units: $\pi/6$. Coordinates $(\alpha_1,\alpha_2,\tau_1,\tau_2,\tau_3)$ in the box $[0,8]^2\times[-4,4]^3$, with
  $\alpha_3=6-\alpha_1-\alpha_2$. Boxes are dyadic, so the thresholds $\tau=\pm1,0$ and $\alpha=2$ are grid values.

A box is discarded if:
* **(D0)** interval tests show that it contains no point satisfying $\alpha_3\ge0$, $|\tau_i|\le3$ and (V);
* **(D1)** two adjacent caps have $\tau\ge1$ (that is, $\pi/6$) on the whole box (Lemma BC);
* **(D2)** it is contained in $N_{cen}$ or $N_{eq}^\pm$ (Lemmas CEN and EQ);
* **(D3)** some triple passes at the worst corner. Each cap's $\tau$ is taken at the lower end of its interval (the cap $j+3$
  uses $-\tau_j^{\max}$). Each radius is then bounded below by a certified rational $R_{lo}(t)\le R(t)$, which is valid by
  monotonicity (R1). The angles $\alpha_{c-1}$, $\alpha_c$ and $\alpha_{c-1}+\alpha_c=6-\alpha_{c+1}$ are replaced by their
  box maxima.

$R_{lo}(t)$ is certified by checking $\cos(R_{lo}\pi/6)\ge\frac12-\sin(t\pi/6)$ with rigorous rational enclosures:
* $\pi$ from Machin's formula, which is alternating, so the partial sums bracket it (width $<10^{-70}$);
* $\sin$ and $\cos$ from Taylor polynomials at a dyadic centre, with the Lagrange remainder plus the radius of the interval.

The four exact values $R(-1)=0$, $R(0)=2$, $R(1)=3$, $R(3)=4$ (in units) are used directly.

Output: 20 301 boxes, deepest level 34, 27 certified values of $R_{lo}$. Discards: 6 552 by a triple, 3 177 infeasible, 366
by BC, 46 by CEN and 10 by EQ. **Every box is discarded.**

Sanity checks (`certificates/lambda2_three/cert_mutation_tests.py`): at the production depth 60, switching off BC / CEN /
EQ leaves 132 / 168 / 18 undecided boxes, so each lemma is needed. Each $R_{lo}$ satisfies $0\le R-R_{lo}\le1.0009\cdot10^{-9}$
(floating-point comparison).

Floating-point dry runs of the same design: `bnb_design_float.py`; an earlier prototype that revealed the boundary
cluster: `bnb_proto.py`.

---------------------------------------------------------------------------------------------------------------------

## 7. What exactly is proved, and remarks

**7.1 Proved** (refereed: accept with fixes, fixes applied): for every three non-collinear points of
the closed unit disc, some point of the unit circle is at distance $\ge1/2$ from all three lines they span. Hence
$\lambda_2(3)=1/2$, answering the first half of Open problem (op:small).

**Not proved:**
* uniqueness of the extremal configuration. Numerically it is the inscribed equilateral triangle; $\rho\to1/2$ also along
  centre clusters and along the boundary clusters of Section 1;
* anything about $\lambda_2(4)$.

**7.2 Remark (Bang's sign argument, by hand).** If the side directions of a triangle are those of an equilateral triangle,
then $\rho\ge1/2$ wherever the triangle is and whatever its size.

*Proof.* Choose signs maximising $|\sum\varepsilon_iu_i/2|^2-\sum\varepsilon_ip_i$. This is the flip argument of
Lemma (bang) of the paper. The point $x=\frac12\sum\varepsilon_iu_i$ then has $|\langle x,u_j\rangle-p_j|\ge1/2$ for all $j$,
and $|\sum\varepsilon_iu_i|\le2$ for equiangular normals. This is not used above.

**7.3 Points for the referee to check.**
* The orientation convention in Section 2: normals in a half-open half-circle, and the extension $\tau_{j+3}=-\tau_j$.
* Lemma 1 for the pair $(3,4)$.
* That Lemma 3 needs only the sufficiency direction.
* That the worst-corner rule (D3) is conservative: it needs $R$ increasing on $[-\pi/6,\pi/2]$ (in units $[-1,3]$); caps with
  $\tau<-1$ (empty) are skipped; the maximum of $\alpha_{c-1}+\alpha_c$ is $6-\alpha_{c+1}^{\min}$.
* That (D2) only discards boxes inside the neighbourhoods where the lemmas are proved.

---------------------------------------------------------------------------------------------------------------------

## 8. lambda_2(4): numerics only (FLOATING POINT)

`optimize4.py 400 1` (stopped by its 1500 s time limit after 132 starts; log `log_opt_n4.txt`). Random starts of 4 types,
then Nelder–Mead on the 8 coordinates; $\rho$ computed by `rho.py` for the 6 spanned lines. The square value is
$h=1/\sqrt{10+4\sqrt2}=0.2527247326$; `rho.py` reproduces $\rho(\text{square})=h$.

Best value by type of start:
* perturbed square $(\pm h,\pm h)$: $0.252729055$ ($=h+4.3\cdot10^{-6}$; converging back to the square, radii $0.3574=\sqrt2\,h$);
* small clusters: $0.26070$, consistent with the paper's cluster bound $\sin(\pi/12)=0.25882$;
* uniform starts: $0.28013$;
* all four points on the circle: $0.292893$, about $1-1/\sqrt2$ (inscribed square).

No configuration below $h$ was found. This is weak evidence only: the problem is 8-dimensional and non-smooth, uniform
starts never got near the square basin, and 132 starts is few. A proof of $\lambda_2(4)=h$ was not attempted.
