# Uniform improvement of Bang's bound for spanned hyperplanes (2026-12-01)

Status: argument refereed (Lemma: accept; Proposition: accept as a conditional statement; the all-n consequence needs the
parameter repair below). The sharp version (Lemma') was proposed by the referee and is not yet separately refereed.
Constants: floating point unless marked exact. Not yet in Paper I. Answers (if confirmed) Paper I, Open problem op:dim.

## Statement (target)
There is an absolute c > 0 with C(n,d) lambda_d(n) >= 1 + c for all d >= 2, n > d; and liminf_n n^d lambda_d(n) >= d!(1+c').
Candidates: d >= 16, all n > d: c = 0.025 (exact rational check by the referee at delta = 0.0929, s0 = 0.5402, d = 16);
liminf: c' ~ 0.030. For d <= 15 Theorem A gives c_d > 0.075/sqrt(d) >= 0.0193 (Paper I). So c ~ 0.019 overall.

## Ingredients
- Bang's direction v and tilt budget (Paper I, Section lower bound): sum_H (1 - cos psi_H) <= K - 1/eps.
- Ball's plank theorem (Invent. Math. 104 (1991), Theorem 1, p. 536, checked in the published scan by the literature agent):
  planks (arbitrary closed slabs) covering a centrally symmetric convex body C have total relative width >= 1, i.e.
  sum w_i / w_C(u_i) >= 1. Applied after translating the cylinder Z_+ to the origin.

## Argument
Z_+ = {t in [1-delta, 1-delta/2], |x_perp| <= r}, r = sqrt(delta - delta^2/4), h = delta/2; Z_+ subset of B;
w_{Z_+}(u) = h cos psi + 2 r sin psi. Ball: sum over slabs meeting Z_+ of 2 eps / w >= 1.
(B_+) sin psi > s0: contribution <= eps f_B (K - 1/eps) <= f_B gamma when K eps <= 1 + gamma, f_B = 1/(r s0 (1 - c0)).
(A_+) sin psi <= s0: Lemma' (sharp): if t(x) <= 0 and |x| <= 1 then <x,u> <= sin psi |x_perp| <= sin psi; the slab meets
  Z_+ so m_H >= c0 (1 - delta) - s0 r - eps; hence if eps < c0(1-delta) - s0(1 + r) then m_H > sin psi and H ∩ B lies in
  {t > 0}: H is spanned by d points of the upper half. |A_+| <= C(n_+, d), n_+ = #{p : t(p) > 0}.
  Contribution <= 2 eps C(n_+, d)/(h c0). So C(n_+, d) >= beta' K, beta' = h c0 (1 - gamma f_B)/(2(1+gamma)).
Same at the south pole with n_- = #{t < 0}; n_+ + n_- <= n; C(m,d)/C(n,d) <= (m/n)^d; contradiction if 2 beta'^{1/d} > 1.
Finite n: needs eps <= (1+gamma)/K < c0(1-delta) - s0(1+r), automatic for K >= d+1 with suitable parameters when d >= 16.

## Mechanism
Near-Bang coverings need nearly parallel hyperplanes; the poles must then be covered by nearly horizontal hyperplanes
(steep ones are cheap in Ball's relative widths only when few, and the tilt budget limits them), and nearly horizontal
hyperplanes near the north (south) pole are spanned by points of the upper (lower) half; C(n_+,d), C(n_-,d) >= beta K
cannot both hold when d is large. Theorem A's measure argument loses 1/sqrt(d) because its test measure puts mass near
the poles that steep slabs cover cheaply in that measure but not in Ball's relative-width sense.

## To do
Exact-arithmetic certificate of the final constants (certificates/), referee of the sharp version as it will appear in
the paper, decide statement (all n > d vs liminf).

## Update (2026-12-01, later)
- In Paper I (main_revised.tex) as Proposition prop:uniform: C(n,d) lambda_d(n) >= 1 + 1/50 for all d >= 2, n > d
  (Theorem A for d <= 12; the argument above, with a = 9/10, h = 1/100, r = 2/5, s0 = 1/2, for d >= 12). Certified in
  certificates/uniform_bang/ (exact rationals). Paper text refereed: accept with fixes, applied.
- Wider family (cylinder anywhere in the upper half): optimize_constants.py, log_optimize.txt (floating point). The
  paper-text referee's optimisation: sup of the method as d -> oo is about 0.0358 (s0 ~ 0.555, r ~ 0.385, h -> 0);
  about 0.026 at d = 12, 0.029 at d = 16, 0.032 at d = 30, 0.034 at d = 50.
- The limit comes from the steep hyperplanes: gamma < r s0 (1 - c0). A larger uniform constant needs a better treatment
  of steep hyperplanes near the poles.
