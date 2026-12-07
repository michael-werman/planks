# R4 (4_three_window): all correct; no FATAL or FIXABLE
Verdicts: prop:three, rem:boundary, lem:W (a)(b), lem:opposite-caps, lem:caps, prop:window (+constants): correct.
1. COSMETIC notation clashes: s (block sum / radial parameter in rem:boundary / sin(pi/2K)); tau (t_k in prop:three vs root in lem:W(b)); t_k (arc fractions vs cap thresholds); M vs M_k. Fix: rem:boundary x=b+r(...); lem:W(b) root t^*.
2. COSMETIC lem:caps proof "the K distinct hyperplanes" -> "H_iota(k),...,H_iota(k+K-1), which are H_1..H_K, each once".
3. COSMETIC sec:window "K=d+1" -> "K=d+1 (=binom(d+1,d))".
4. optional prop:window: M>=0.
Checks: 4_three_window/check_pieces_exact.py, check_constants_exact.py (exact; g_i at 30 digits), float_tests.py, float_sixarc_min.py (FLOATING POINT).
