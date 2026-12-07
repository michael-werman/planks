# R7 (7_intro_open): nothing fatal; one FIXABLE
Verdicts: abstract, Main Thm (a)-(d), Barrier Thm, Construction Thm, conjectures, contrapositive paragraph, table: correct. Open problems: fixable.
FIXABLE op:stability(ii) "this is the most that lemma can give for any configuration (for d=2)" false when applied to distinct lines (two-lines example gives 4 > pi). Replace: "By averaging over v, the lemma never gives more than rho(P) >= pi/(2|H_P|); applied to sets with no three points collinear it gives at most pi/(2K), so for d=2 it cannot give more than liminf n^2 lambda_2(n) >= pi."
COSMETIC op:stability(ii): u_{H(F)}, H(F) defined in Section 4 (fine) -- maybe add "(Section 4)".
COSMETIC table row 3 upper bound pi/(2 sigma_d d!) "for suitable ones": add to caption "(the clusters of Lemma B-moment with s=s_n->0 fast enough)".
COSMETIC contrapositive: "(b) for n >= n_0(d,eps_0), where (after decreasing eta if necessary) there are even at least c n^{d/2} such hyperplanes".
COSMETIC abstract "hyperplanes spanned by d-subsets" -> "affinely independent d-subsets".
COSMETIC intro-upper: after five-point example add "(These points are not on a circle, so this does not answer the question above.)"
Checks: 7_intro_open/check_lambda2_five.py, check_misc.py, check_seed.py (exact); float_rho_fig_d3.py (FLOATING POINT).
