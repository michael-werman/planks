# EXACT check (Fractions; pi enclosure and sin enclosure from cert_lambda2_three.py) of the numerical constants used in
# the proof of Lemma CEN (experiments/lambda2_three/NOTES.md, Section 5).  delta = pi/24.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # works also under python3 -I
from fractions import Fraction as F
import cert_lambda2_three as C
pl,ph=C.PI_LO,C.PI_HI
(sl,sh),_=C.sin_cos_enclosure(pl/24,ph/24)
checks=[]
checks.append(('sin(pi/24) <= 0.1306', sh<=F(1306,10000)))
gmax=F(1,2)+F(1306,10000); gmin=F(1,2)-F(1306,10000)
checks.append(('1-g^2 >= 0.6023 for g<=0.6306', 1-gmax**2>=F(6023,10000)))
checks.append(('0.6023^3 >= 0.4674^2  (so (1-g^2)^(3/2) >= 0.4674)', F(6023,10000)**3>=F(4674,10000)**2))
checks.append(('0.1306*(1-gmin^2)+gmax <= 0.7435', F(1306,10000)*(1-gmin**2)+gmax<=F(7435,10000)))
checks.append(('0.7435 <= 1.6*0.4674  (so |R\'\'|<=1.6)', F(7435,10000)<=F(16,10)*F(4674,10000)))
checks.append(('1.732^2 <= 3', F(1732,1000)**2<=3))
checks.append(('27 pi^2 <= 400  (pi/4 <= 5/(3 sqrt 3) = 2k/(3K))', 27*ph**2<=400))
d=ph/24
checks.append(('2(pi/3 - (2/1.732) d - 0.8 d^2) >= 3pi/8  (A,B slack)', 2*(pl/3-2*d/F(1732,1000)-F(8,10)*d*d)>=3*ph/8))
for name,ok in checks: print('%-60s %s'%(name,ok))
print('ALL CHECKS PASSED' if all(ok for _,ok in checks) else 'SOME CHECK FAILED')
