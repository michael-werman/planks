# R4 (4_three_window): no FATAL/FIXABLE
Verdicts: prop:three (revised end checked step by step: large arc, reversal, coverage, tau bounds, w_1>=1/2, pieces), rem:boundary, lem:W (a),(b), lem:opposite-caps, lem:caps, prop:window: correct.
1. COSMETIC prop:three statement "Hence rho(P)>=1/2 for every set" -> "Moreover, ..." (collinear case separate).
2. COSMETIC Sec 5.2 first sentence: "holds not only in the limit for hyperplanes tending to the centre (Barrier (a)) but exactly in an explicit neighbourhood".
3. COSMETIC after prop:window: "the normals are, up to sign, within alpha".
4. COSMETIC Sec 5.1 overview: "inequality for a product of two sines, valid on a hexagon in the plane with coordinates c (smaller argument) and s (sum of the two arguments)".
5. COSMETIC rem:boundary "(up to shifting and reversing the indices)".
6. COSMETIC optional rename cap levels t_k -> a_k in lem:caps/prop:window (clash with arc lengths t_k).
7. COSMETIC lem:W(b) "(used in Appendix app:tetra)".
Checks: check_pieces_exact.py, check_pieces_grid.py (exact, ~770k grid points), check_W_exact.py (exact + FLOATING POINT), check_three_float.py, check_equality_float.py, check_window_float.py (FLOATING POINT).
