# R1 (1_construction): no FATAL/FIXABLE
Verdicts: lem:B-lemma2-flats (i)-(iii), lem:B-moment, Construction Thm proof, cor:simplex: correct.
1. COSMETIC cor:simplex statement: "hyperplanes ... satisfy rho(P_s)->" -> "of the centre, and with $\rho(P_s)\to\sin(\pi/(2(d+1)))$ as $s\to0$."
2. COSMETIC cor:simplex proof: "spaced pi/(d+1) apart modulo pi" omits the wrap-around gap -> "consecutive at spacing pi/(d+1) ... mod pi all d+1 gaps are pi/(d+1)".
3. COSMETIC cor:simplex proof: define delta(s) = max_F dist(0, M^F_s).
4. COSMETIC Sec 2.1 opening: "sa_i in R^2, with lifts a_i, their components" -> "the sa_i are their components in E_0^perp; we call the a_i the lifts".
5. COSMETIC Sec 2.2 before eq:pf: "their affine dependencies" unclear antecedent; "d-set" -> "d-subset".
6. COSMETIC proof (ii): norm undefined -> "(operator norm)".
7. COSMETIC lem:B-moment statement: name the weights c^F_k.
Checks: exact_pf.py, exact_gaps.py (exact); float_rho.py (FLOATING POINT). Also: Z_9 basis {0,1,2,4,7} and Z_6 basis {0,1,2,4} confirmed; fig:d3 caption value 0.493 confirmed.
