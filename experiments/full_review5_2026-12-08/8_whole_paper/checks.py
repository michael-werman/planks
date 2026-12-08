from fractions import Fraction as Fr
from math import *
import itertools, random
# Prop alld
r=Fr(46,135); lhs=Fr(46,45)-Fr(45,46); rhs=(1-r*r-2*r**3)/18
print("alld",lhs,1-r*r-2*r**3,rhs,lhs<rhs, rhs==Fr(1980043,44286750))
r=Fr(45,132); print("1/44 fails:", (Fr(45,44)-Fr(44,45)) >= (1-r*r-2*r**3)/18)
# kappa
for d in [2,3,10,1000]:
    g=(d-1)/(6*(2*d-1)); print("kappa",d,(g+sqrt(g*g+4))/2)
print((1+sqrt(1297))/36,(1+sqrt(577))/24, 9*pi/7)
# seed
A=[0,1,12,15,22,29,32,43,44,48,50,52]
print("seed covers", len({(a+b)%56 for a,b in itertools.combinations(A,2)})==56)
print("Z9", len({(a+b)%9 for a,b in itertools.combinations([0,1,2,4,7],2)}))
print("Z6", sorted({(a+b)%6 for a,b in itertools.combinations([0,1,2,4],2)}))
# square
h=1/sqrt(10+4*sqrt(2)); print("square h",h,16*h,16*sin(pi/12),23/135)
# W(3/5)
s=sin(pi/8); W=lambda t: pi-3*asin(s+t)-5*asin(s-t)
print("W(.6)",W(0.6), (sqrt(64+225*s*s)-17*s)/8, min(W(i/1000*0.6) for i in range(1001)))
print("lowerW", -pi/2+3*sqrt(1-(s+.6)**2)+5*(.6-s))
# window constants
for K in [3,4,5]:
    s=sin(pi/(2*K)); print("window",K,s*cos(pi/K)/(1+cos(pi/K)))
# lambda2(5) cluster directions
P=[(0,0),(10**6,0),(686808,111689),(134167,-477248),(619207,-873598)]
angs=sorted((atan2(q[1]-p[1],q[0]-p[0]))%pi for p,q in itertools.combinations(P,2))
gaps=[angs[i+1]-angs[i] for i in range(len(angs)-1)]+[angs[0]+pi-angs[-1]]
print("five G/2 sin",sin(max(gaps)/2), sin(pi/18))
# intro inequality n^d sin(pi/(2K)) >= pi/2 d!
bad=[(d,n) for d in range(2,9) for n in range(d+1,60) if n**d*sin(pi/(2*comb(n,d)))<pi/2*factorial(d)]
print("intro ineq bad",bad)
# regular simplex in d: rho>=2/d > sin
print([ (2/d, sin(pi/(2*(d+1)))) for d in [3,4,5]])
