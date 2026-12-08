# R6 (6_flats): no FATAL
Verdicts: thm:flats (a) correct; (b) and Theta order correct with fixes; (c) correct with fixes; U_{d,d-1} comparison, "The ball", rem:flats-lower (algebra; BL/AKP/Moese not checked), rem:ellipsoid, lem:chart-sumset, prop:flats-constr: correct.
1. FIXABLE overclaim Sec 6 para 1: "lines in R^m have no additive structure like angles mod pi" too strong (RP^3 = SO(3) is a group) -> "for m>=3, we know no analogue of the additive structure of angles mod pi, so we use grids of directions".
2. COSMETIC proof of (b): state conclusion limsup n^{(j+1)/(d-j)} lambda <= U_{d,j} R_j(Omega).
3. COSMETIC lem:chart-sumset: define bold 1 = (1,...,1) in R^{m-1}.
4. COSMETIC rem:flats-lower: "which one line through the centre rules out" cryptic -> "so it cannot be a lower bound: one line through the centre, with rho=1, covers B^d".
5. COSMETIC proof of (c): restate theta_k locally (b_k, theta_k = pi(b_k+1/2)/N); cite prop:B-blowup(c) for p_d(n)/n^d -> sigma_d rather than "proof of Main Thm (b)".
6. COSMETIC prop:flats-constr "Transversals": name the index set I of Lemma B-lemma2-flats(iii).
7. COSMETIC Sec 6 para 1: "For spanned j-flats in a compact set" -> "For n points in a compact set Omega with nonempty interior and the j-flats they span, the least covering radius ...".
8. COSMETIC grid overview: "So n points give angles of order" -> "every line of R^m is within angle of order n^{-(j+1)/(m-1)} of some R w_T".
Checks: chart_sumset_exact.py (exact; asymptotics FLOATING POINT), grid_cover_sim.py (FLOATING POINT), consts_float.py (FLOATING POINT).
