# R7 (7_intro_open): ACCEPT WITH FIXES, no FATAL
1. FIXABLE Related work: FM credited with planar bound lambda_2(n) <= sin(pi/(2 p_2(n))) beyond the zbMATH-review evidence -> "and possibly the planar bound ... (the OEIS entry for p_2 cites [FM]); the first two appear to be in it." Obtain [FM] (author TODO).
2. FIXABLE-verify: zone theorem [JP, Thm 1] used for every d>=2; check it covers S^{d-1} for all d (checked in earlier round).
3. COSMETIC Main Thm (b): explain pi/(2 sigma_d) <= (pi/2)(d+1)^{d-1} "(as p_d(d+1)=d+1)".
4. COSMETIC "so lambda_d(n) need not be attained" -> "is not known to be attained".
5. COSMETIC contraposition quantifier order: "for every eps_0>0 there is eta_0=eta_0(d,eps_0)>0 such that ...".
6. COSMETIC op:simplex: "14-dimensional space of five facet hyperplanes up to rotation".
7. COSMETIC op (flats): "the grid construction (Appendix app:flats)".
8. COSMETIC op:stability(ii) English: "Averaging over v shows that, applied to k lines, that lemma never gives more than rho(P) >= pi/(2k)".
9. COSMETIC Computations: "t_i<1/3" undefined there -> "the condition t_i<1/3 of that proof"; certificates/ and COMPUTATIONS.md links point to main (pin, or Zenodo DOI; author TODO).
10. Flags for outside literature (not checked): long list incl. open author TODOs HHO, Kohonen, GS85, CHLL.
Checks: check_exact.py (exact), check_float.py, check_fig_d3.py (FLOATING POINT).
