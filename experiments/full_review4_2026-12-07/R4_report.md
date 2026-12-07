# R4 (4_three_window): no mathematical errors
Verdicts: prop:three, rem:boundary, lem:W(a)(b), lem:opposite-caps, lem:caps, prop:window + constants: correct.
C1 lem:caps proof "which are H_0,...,H_{K-1}" -> "H_1,...,H_K" (iota maps to {1..K}) [typo introduced in round 3].
C2 prop:window "v(a),v(b) linearly independent, as e_1,e_2 orthonormal and sin(b-a)!=0" -> "(cos a,sin a),(cos b,sin b) form a basis of R^2, as sin(b-a)!=0".
C3 sec:three opening "hexagon in the plane of their arguments" -> "(smaller argument, sum of the arguments)".
optional: t / c reuse.
Checks: 4_three_window/check_three_exact.py, check_window.py (exact part) ; check_three_float.py, check_window.py (float part), check_window_construct.py (FLOATING POINT).
