# Sanity/mutation tests for cert_lambda2_three.py (not part of the proof).
# 1. Each certified R_lo(t) satisfies 0 <= R(t) - R_lo(t) <= 1.001e-9 (units of pi/6), R(t) in floating point.
# 2. At the production depth 60, switching off any one of the hand lemmas BC, CEN, EQ (rule D1/D2; the box then
#    falls through to the remaining rules) leaves undecided boxes, so each lemma is needed.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # works also under python3 -I
import cert_lambda2_three as C

counts, fails, deep, nb = C.run(60)
assert not fails
worst = 0.0
for t, r in C.R_CACHE.items():
    rf = math.acos(0.5 - math.sin(float(t) * math.pi / 6)) / (math.pi / 6)
    gap = rf - float(r)
    assert -1e-15 <= gap <= 1.001e-9, (t, gap)
    worst = max(worst, gap)
print('full certificate: %d boxes, no undecided box; R_lo values: %d, max R - R_lo = %.4e (units, floating point)'
      % (nb, len(C.R_CACHE), worst))
ok = True
for rule in ('BC', 'CEN', 'EQ'):
    C.DISABLED = {rule}
    counts, fails, deep, nb = C.run(60)
    print('without %-3s: %d boxes, %d undecided at depth 60 (expected > 0)' % (rule, nb, len(fails)))
    ok &= len(fails) > 0
C.DISABLED = set()
print('ALL MUTATION TESTS AS EXPECTED' if ok else 'SOME MUTATION TEST UNEXPECTED')
sys.exit(0 if ok else 1)
