# R6 (6_flats): no FATAL/FIXABLE
Verdicts: thm:flats (a)(b)(c), The ball, rem:flats-lower, rem:ellipsoid, lem:chart-sumset, prop:flats-constr, preliminaries: correct.
C1 COSMETIC "The ball": pi used for projection where pi is the constant -> varpi.
C2 COSMETIC thm:flats(c) upper bound relies on proofs (Construction Thm proof, "that lemma and its proof"); suggests restoring the self-contained choice theta_k=pi(b_k+1/2)/N [this reverses round-3 R8.10 shortening -> conflict].
C3 COSMETIC prop:flats-constr: i = block index / point index / imaginary unit -> block index r (optional).
Checks: 6_flats/exact_checks.py (exact), float_checks.py (FLOATING POINT).
