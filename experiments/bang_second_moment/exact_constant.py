# EXACT arithmetic (Fractions): final numerical step of proof.md
from fractions import Fraction as F
r0 = F(42,125)
c = F(1,134)
print("3*r0 =", 3*r0, ">= 1+c:", 3*r0 >= 1+c)
g = 1 - r0**2 - 2*r0**3
print("1-r0^2-2r0^3 =", g, float(g), " 108c =", 108*c, float(108*c), " g>108c:", g > 108*c)
# sum lemma sanity: S(r) >= (1-r^2-2r^3)/(6r) exactly at sample rationals
def S(r):
    s=0; j=1
    while (2*j-1)*r < 1:
        s += (1-(2*j-1)*r)**2; j+=1
    return s
bad=[r for r in (F(k,1000) for k in range(1,1000)) if not S(r) > (1-r*r-2*r**3)/(6*r)]
print("sum-lemma violations on grid k/1000:", bad)
# how good is the exact minimum of r*S(r) on (0, 1/3+small]? (exact values on a grid)
vals = [(r*S(r), r) for r in (F(k,3000) for k in range(1,1011))]
m = min(vals); print("min r*S(r) on grid up to 0.337:", float(m[0]), "at r=", float(m[1]))
