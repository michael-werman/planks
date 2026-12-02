# A uniform gain for ALL d >= 2 without test measures (2026-12-02; idea + floating-point scans; NOT refereed)

Motivation: without Theorem A, the two-cylinder argument of Proposition prop:uniform gives nothing for d = 2, 3
(it needs both halves of P to span a fraction beta_0 > 2^{-d} of the hyperplanes; impossible for small d).
`scan_d0.py` (floating point): best eta0 of that argument for all d >= d0: none for d0 = 2, 3; 1/361 (d0 = 4);
1/49 (d0 = 9); 1/37 (d0 = 13).

## The argument (sketch; to be written out and refereed)
Let n > d >= 2, K = C(n,d), eps = rho(P), and suppose K eps <= 1 + eta. Take v, psi_H, kappa_H and the tilt budget
(eq:tilt) from Bang's sign argument; replacing v by -v we may assume m0 := mean height <= 0.
1. Concentration of heights. For an independent d-subset F, V_F (population variance of the heights) <= b^2 <= 2 kappa_H,
   b = sin psi_H (heights are t_H + b zeta_p, |zeta_p| <= 1); for dependent F, V_F <= 1. Hence
   sum_F V_F <= 2 (sum_indep kappa + A_dep) <= 2 (K - 1/eps) <= 2 eta K/(1+eta). The variance identity gives
   sum_F V_F = K S (d-1)/((n-1) d), S = sum_p (t_p - m0)^2. So S <= 2 eta d (n-1)/((1+eta)(d-1)).
2. One cylinder Z = {t0 <= t <= t0 + w0, |x_perp| <= r1} near the pole v (far side from m0). Ball's theorem:
   sum over slabs meeting Z of 2 eps/(w0 cos psi + 2 r1 sin psi) >= 1. Steep (sin psi > s0): total <= f_B eta,
   f_B = 1/(r1 s0 (1 - c0)), exactly as in prop:uniform. Shallow: each term <= 2 eps/(w0 c0), and every spanning point p
   has cos psi t_p = m_H - sin psi <p,e> >= c0 t0 - s0 r1 - eps - s0 =: tau > 0, so t_p - m0 >= tau.
3. Chebyshev: n_+ := #{p : t_p - m0 >= tau} <= S/tau^2, so n_+/n <= x := 2 eta d/((1+eta)(d-1) tau^2).
   Shallow hyperplanes meeting Z are spanned by d-subsets of these points: at most C(n_+, d) <= x^d K.
4. So 1 <= f_B eta + 2 (1+eta) x^d/(w0 c0); a contradiction if x^d < beta := w0 c0 (1 - f_B eta)/(2(1+eta)).
   With eps <= (1+eta)/(d+1), all conditions are worst at the smallest d, so one parameter set works for all d >= d0.

## Floating-point optimum of the constant (`scan_chebyshev.py`, grid over t0, w0, r1, s0)
eta ~ 1/763 for all d >= 2 (t0 ~ 0.89, w0 = 0.08, r1 ~ 0.24, s0 ~ 0.25, tau ~ 0.22); 1/325 (d >= 3); 1/213 (d >= 4);
1/96 (d >= 10); 1/84 (d >= 13); 1/57 (d >= 100). For d >= 13 the two-cylinder argument (1/50, refereed) is better.
So a short paper could state: C(n,d) lambda_d(n) >= 1 + 1/800 for all d >= 2, and >= 1 + 1/50 for d >= 13, using only
Bang's sign argument, the tilt budget, the variance identity and Ball's theorem.
Next: rational parameters, exact check, written proof, referee.
