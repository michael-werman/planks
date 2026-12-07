R7 (7_intro_open): accept with fixes; all numbers/constants/short arguments correct (antipode, chord rule, Bang counting, table, lambda_2(5) independent exact check, kappa_d, 23/135, fig d3, dimension counts); no FATAL.
I1 FIXABLE: abstract "a configuration beating either bound must use hyperplanes far from it" and intro "So a configuration below either conjectured bound needs spanned hyperplanes far from the centre": Barrier is a liminf statement; only "beating by a fixed margin needs hyperplanes bounded away from the centre".
I2 FIXABLE: "We know that it is attained only for (d,n)=(2,3)" ambiguous; also lambda_d(d)=1 attained -> "For n>d, the only case in which we know that lambda_d(n) is attained is (2,3)".
I3: abstract "never sharp" -> "for n>d ... never sharp" (n=d: sharp).
I4: table caption: row 3 lower bound is Barrier (b), not cor:bang-large-n.
I5: KSV "which are not known to be linear" odd: random codes aren't linear; open question is whether linear codes achieve the bound. TODO verify ref Green Problem 40.
I6: op 3(ii) "the equality case of [JP, Thm 1]": confirm JP states an equality case.
I7 (missed last round, C3): chord identity dist(X,PQ)=1/2|XP||XQ| needs "on the unit circle"; P clashes with point set -> X,Y,Z.
I8: op 3(i) "for some c>0" -> "c in (0,1)".
I9: TODO comments in source (author's).
Checks: 7_intro_open/exact_checks.py, lambda2_five_check.py (exact), float_experiments.py (float).
