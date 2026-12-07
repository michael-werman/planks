from fractions import Fraction as F
import math
# Exact helpers: compare a+b*sqrt(2) >< c via squaring, using ints/Fractions only.
def sqrt2_gt(a, b, c):  # is a + b*sqrt2 > c ? (b>0)
    # b*sqrt2 > c-a
    r = c - a
    if r < 0: return True
    return 2*b*b > r*r
H2inv = (F(10), F(4))  # 1/h^2 = 10 + 4 sqrt2
# (4+(2+sqrt2)^2) = 4 + 6 + 4sqrt2 = 10+4sqrt2 exactly
print("identity (2+s2)^2+4 = 10+4s2: by expansion 4+4s2+2+4 -> (10,4) OK")
# h < 0.2528  <=> 10+4sqrt2 > 1/0.2528^2
c = 1/F(2528,10000)**2
print("h<0.2528:", sqrt2_gt(F(10),F(4),c))
# h > 0.2527 (for 16h approx)
for lo,hi in [(F(40435,160000),F(40445,160000))]:
    print("16h in (4.0435,4.0445):", sqrt2_gt(10,4,1/hi**2) and not sqrt2_gt(10,4,1/lo**2))
# sin(pi/12) = (sqrt6-sqrt2)/4 > 0.2588 ; (sqrt6-sqrt2)^2 = 8-4sqrt3 ; need 8-4sqrt3 > (1.0352)^2, sqrt3 < (8-t)/4
t = (4*F(2588,10000))**2
r = (8-t)/4
print("sin(pi/12)>0.2588:", r>0 and 3 < r*r)
# 0.2528<0.2588 trivially. h < sin(pi/12) follows.
# sin(pi/12) identity check (float): 
print("float sin(pi/12), (s6-s2)/4:", math.sin(math.pi/12), (math.sqrt(6)-math.sqrt(2))/4)
# 37/216 > 0.171 and = (1+1/36)/6
print("37/216 == (1+1/36)/6:", F(37,216)==(1+F(1,36))/6, " >0.171:", F(37,216)>F(171,1000), float(F(37,216)))
# 16 sin(pi/12) ~ 4.14:  4.135< x <4.145 <=> sin in (0.2584375,0.2590625)
def sin12_gt(v):
    t=(4*v)**2; r=(8-t)/4
    return r>0 and 3<r*r
print("16 sin(pi/12) in (4.135,4.145):", sin12_gt(F(4135,16000)) and not sin12_gt(F(4145,16000)))
print("16h > pi (float):", 16/math.sqrt(10+4*math.sqrt(2)) , math.pi)
# |vertex| <1 : 2h^2 <1 <=> 10+4s2 > 2
print("vertices inside ball: True since 1/h^2 > 2")
# Distances at (0,1) and at the other maximiser ((2+s2)h, 2h), float
h = 1/math.sqrt(10+4*math.sqrt(2))
lines=[(1,0,-h),(1,0,h),(0,1,-h),(0,1,h),(1,-1,0),(1,1,0)]  # a x1 + b x2 + c = 0
def dists(x):
    return [abs(a*x[0]+b*x[1]+c)/math.hypot(a,b) for a,b,c in lines]
print("dists (0,1):", dists((0,1)), "expected", h,h,1-h,1+h,1/math.sqrt(2))
p=((2+math.sqrt(2))*h, 2*h); print("|p|=",math.hypot(*p)," min dist",min(dists(p)))
# float brute force rho over disc
best=0;N=1500
for i in range(N+1):
    th=2*math.pi*i/N
    for j in range(301):
        r=j/300; x=(r*math.cos(th), r*math.sin(th))
        m=min(dists(x)); best=max(best,m)
print("float grid rho ~", best, " h=", h)
# exploration: centred axis-aligned squares of half-side s, float
def rho_s(s):
    L=[(1,0,-s),(1,0,s),(0,1,-s),(0,1,s),(1,-1,0),(1,1,0)]
    b=0
    for i in range(721):
        th=(math.pi/4)*i/720
        for j in range(201):
            r=j/200; x=(r*math.cos(th),r*math.sin(th))
            b=max(b,min(abs(a*x[0]+bb*x[1]+c)/math.hypot(a,bb) for a,bb,c in L))
    return b
for s in [0.22,0.24,h,0.26,0.28]:
    print("s=%.4f rho~%.5f"%(s,rho_s(s)))
