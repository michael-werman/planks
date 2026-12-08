# R5 (5_tetra): no FATAL/FIXABLE
Verdicts: thm:tetra correct; App C matches code (box D, r_i, DOM/ORD/INF/WIT/WIN, safe rounding, labelling, 2^-5 floor, counts 27 066 615 = 13 533 307 + 13 533 308, SHA-256 at f9e4144 = logs = current files).
1. COSMETIC Sec 5.3 "three exclude points of D violating (F), (N) or (O1)-(O3)": order mismatch -> "three (DOM, ORD, INF) show that every point of the box violates (N), one of (O1)-(O3), or (F), respectively,".
2. COSMETIC Sec 5.3 "a normalised tetrahedron is a point of a box" -> "corresponds to a point of".
3. COSMETIC Sec 5.3 q_k undefined there -> define q_k:=cos(k pi/4)e_1+sin(k pi/4)e_2, k in Z_8, as in prop:window.
4. COSMETIC Sec 5.3 "Lemma caps applies on every small enough box near the pencil" -> "the test WIN of App C succeeds on every small enough box near the pencil".
5. COSMETIC App C INF "some reals xi_l" -> "some rationals xi_l".
6. COSMETIC App C "The run (not needed to follow the proof)" -> "(these statistics are not needed for the proof)".
7. COSMETIC App C: independent log records only the hash of verify_independent.py, not proposals.py which it imports -> "(the independent log, of its own script only)".
Checks: c1_pencil_win.py (exact, Q(sqrt2)), c2_radius.py (exact + FLOATING POINT), c3_normalise.py (FLOATING POINT), c4_leaf_soundness.py (exact; proposals floating point), c5_constants_counts.py (exact + FLOATING POINT), hash comparison.
