# Sanity/mutation tests for cert_lambda2_three.py (the certificate must FAIL when a needed ingredient is removed).
import cert_lambda2_three as C, math
from fractions import Fraction as Fr
# 1. certified R_lo values are below the floating-point R and close to it
worst=0
for t,r in C.R_CACHE.items() or []:
    pass
C.run(40)
for t,r in C.R_CACHE.items():
    rf=math.acos(0.5-math.sin(float(t)*math.pi/6))/(math.pi/6)
    assert float(r)<=rf+1e-15; worst=max(worst,rf-float(r))
print('R_lo values: %d, max gap to float R = %.2e (units)'%(len(C.R_CACHE),worst))
orig=C.box_status
def without(rule):
    def st(lo,hi):
        s=orig(lo,hi)
        if s==rule: # redo the remaining tests by hiding this rule: return None to force splitting
            return None
        return s
    return st
for rule in ('BC','CEN','EQ'):
    C.box_status=without(rule)
    counts,fails,deep,nb=C.run(26)
    print('without %-3s: undecided boxes at depth 26: %d (expected > 0)'%(rule,len(fails)))
C.box_status=orig
