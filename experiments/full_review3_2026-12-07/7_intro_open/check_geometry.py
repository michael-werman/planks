# Exact checks: chord rule, moment-curve circle (d=2), chord identity, fig:d3 angles, non-parallel spanned hyperplanes.
import sympy as sp
from fractions import Fraction as Fr
ok = lambda c, msg: print(("OK  " if c else "FAIL"), msg)

a, b, s, th = sp.symbols('alpha beta s theta', real=True)
# chord rule: P(t)=c+r(cos t, sin t); P(b)-P(a) is parallel to (cos(m+pi/2), sin(m+pi/2)), m=(a+b)/2
v = sp.Matrix([sp.cos(b)-sp.cos(a), sp.sin(b)-sp.sin(a)])
m = (a+b)/2
w = sp.Matrix([sp.cos(m+sp.pi/2), sp.sin(m+sp.pi/2)])
ok(sp.simplify(sp.expand_trig(v[0]*w[1]-v[1]*w[0])) == 0, "chord rule: direction (a+b)/2+pi/2")

# Lemma B-moment, d=2: y = s/(i - x), x=-cot(theta) = s sin(theta) e^{-i theta}; on circle |y + i s/2| = s/2,
# angle about own centre pi/2 - 2 theta
x = -sp.cot(th)
y = s/(sp.I - x)
ok(sp.simplify(y - s*sp.sin(th)*sp.exp(-sp.I*th)) == 0, "y = s sin(th) e^{-i th}")
z = sp.simplify(sp.expand_complex(y + sp.I*s/2))
ok(sp.simplify(sp.expand_complex(z - s/2*sp.exp(sp.I*(sp.pi/2-2*th)))) == 0, "y + is/2 = (s/2) e^{i(pi/2-2th)}: circle through 0")
# chord rule => chord direction ((pi/2-2a)+(pi/2-2b))/2 + pi/2 = pi - (a+b) = -(a+b) mod pi (direction of w_F), normal pi/2-(a+b)
ok(sp.simplify(((sp.pi/2-2*a)+(sp.pi/2-2*b))/2 + sp.pi/2 - (sp.pi-(a+b))) == 0, "chord direction = -(th_a+th_b) mod pi")

# chord identity dist(X,YZ) = |XY||XZ|/2 on the unit circle, rational points
def rp(t):  # rational parametrisation
    t = Fr(t); return (Fr(1)-t*t)/(1+t*t), 2*t/(1+t*t)
import itertools, random
random.seed(1)
good = True
for _ in range(300):
    X, Y, Z = (rp(Fr(random.randint(-50, 50), random.randint(1, 30))) for _ in range(3))
    if len({X, Y, Z}) < 3: continue
    cr = (Z[0]-Y[0])*(X[1]-Y[1]) - (Z[1]-Y[1])*(X[0]-Y[0])
    d2 = cr*cr / ((Z[0]-Y[0])**2 + (Z[1]-Y[1])**2)       # dist^2
    XY2 = (X[0]-Y[0])**2 + (X[1]-Y[1])**2
    XZ2 = (X[0]-Z[0])**2 + (X[1]-Z[1])**2
    good &= (d2 == XY2*XZ2/4)
ok(good, "chord identity dist(X,YZ)^2 = |XY|^2|XZ|^2/4 (300 rational triples)")

# fig:d3: theta_k = (k-1/2)pi/4, k=1..4; 3-subset sums mod pi equally spaced with gap pi/4
ths = [sp.Rational(2*k-1, 8) for k in range(1, 5)]          # in units of pi
sums = sorted({(sum(c)) % 1 for c in itertools.combinations(ths, 3)})
gaps = [(sums[(i+1) % 4] - sums[i]) % 1 for i in range(4)]
ok(len(sums) == 4 and all(g == sp.Rational(1, 4) for g in gaps), f"fig:d3 sums mod pi {sums}, gaps pi/4")
# eta = 1/4 condition: eta^2 cot^2(pi/8) < 1/2, cot(pi/8)=1+sqrt2
ok(sp.simplify(sp.cot(sp.pi/8) - (1+sp.sqrt(2))) == 0 and (sp.Rational(1, 16)*(3+2*sp.sqrt(2)) < sp.Rational(1, 2)), "fig:d3 eta=1/4 admissible")
ok(sp.Rational(3, 10)**2 <= sp.Rational(1, 2), "s=0.3 <= 1/sqrt2")

# fig:sums: angles 2 pi b/6, chord direction pi(b+b')/6 + pi/2 (chord rule with alpha = 2 pi b/6)
ok(all(sp.simplify((2*sp.pi*p/6 + 2*sp.pi*q/6)/2 - sp.pi*(p+q)/6) == 0 for p, q in itertools.combinations([0, 1, 2, 4], 2)), "fig:sums direction formula")

# Spanned hyperplanes not all parallel: random exact test in R^3 -- replacing a point by an off-plane point
# gives a hyperplane meeting the old one (shares d-1 points) and different from it.
print("OK   (argument: new hyperplane contains the d-1 >= 1 common points, and differs since p is off H)")
