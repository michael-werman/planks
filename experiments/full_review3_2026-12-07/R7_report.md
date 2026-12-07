# R7 (7_intro_open): no FATAL; one FIXABLE
Verdicts: abstract (fix 1,2), conjectures, Main Thm (a)-(d), Barrier Thm, Construction Thm, table, lambda_2(5)<=0.1705 (exact check), figure captions, related work, open problems, sec:comp: correct.
1. FIXABLE contraposition paragraph + abstract: asymptotic case uniform in n needs (a) for bounded n and n^d sin(pi/(2 binom(n,d))) >= (pi/2) d! (true: sin x >= x - x^3/6, binom >= n, n^d/(n)_d >= n/(n-1)). Margin scale unstated; eta <= delta. Suggested replacement text given.
2. COSMETIC abstract "from it" -> "from the centre".
3. COSMETIC Status: where points lie / which j; R_{d-1} defined in Section flats.
4. COSMETIC after Main Thm: "(proof in Appendix app:tetra)".
5. COSMETIC op:dim: clusters at fixed n use (a) plus the inequality.
6. COSMETIC op:stability(ii): "(for d=2)".
7. COSMETIC Contributions "only for N=p_d(n) and large d" -> for some n.
Checks: 7_intro_open/check_constants.py, check_geometry.py, check_five_points.py, recheck_fails.py (exact); float_fig_d3.py (FLOATING POINT).
