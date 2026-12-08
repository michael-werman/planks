# EXACT (Fractions) where stated, FLOATING POINT otherwise: Lemma W(b) numeric claims; Prop window constants.
from fractions import Fraction as Fr
import math
sU=Fr(382684,10**6)
# s=sin(pi/8): s^2=(2-sqrt2)/4. s<sU  <=>  2-4sU^2 < sqrt2  <=> (2-4sU^2)^2 < 2 (both sides positive)
a=2-4*sU**2; print("s<0.382684 exact:", a>0 and a*a<2)
# W(3/5) lower bound: -pi/2+3 sqrt(1-(s+3/5)^2)+5(3/5-s) with s<sU, pi<3.1416 ; show >0.07 exactly
y=sU+Fr(3,5); rad=1-y*y   # sqrt(1-(s+.6)^2) > sqrt(rad) since s<sU
need=(Fr(7,100)+Fr(31416,20000)-5*(Fr(3,5)-sU))/3   # need sqrt(rad)>need
print("need>0:",need>0," W(3/5) bound >0.07 exact:", rad>need*need, float(-Fr(31416,20000)+5*(Fr(3,5)-sU))+3*math.sqrt(rad))
s=math.sin(math.pi/8)
W=lambda t: math.pi-3*math.asin(s+t)-5*math.asin(s-t)
tstar=(math.sqrt(64+225*s*s)-17*s)/8
print("float: s",s,"1-s",1-s,"t*",tstar,"W(t*)",W(tstar),"W(3/5)",W(0.6),"min W on grid [0,.6]",min(W(0.6*i/10**5) for i in range(10**5+1)))
print("quadratic root check",16*tstar**2+68*s*tstar-16*(1-s*s))
# Lemma W(a) sampling (float)
worst=9
for K in range(3,60):
    s=math.sin(math.pi/(2*K)); mu=2*math.sqrt(K)/(K+1)-s
    for i in range(2001):
        t=mu*i/2000
        WK=math.pi-(K-1)*math.asin(min(1,s+t))-(K+1)*math.asin(s-t)
        worst=min(worst,WK)
print("Lemma W(a) min W_K on [0,mu_max], K=3..59 (float):",worst)
# Prop window: constants and admissibility chain (float) + 3pi(K+1)<=8K^1.5
for K in range(3,8):
    s=math.sin(math.pi/(2*K)); c=math.cos(math.pi/K); B=s*c/(1+c)
    g=math.sin(3*math.pi/(2*K))/s
    gi=[math.sin((2*i+1)*math.pi/(2*K))/s for i in range(1,K-1)]
    print(K,"bound",B,"g",g,3-4*s*s,1+2*c,"min g_i",min(gi),"s+B",s+B,"<=",2*math.sqrt(K)/(K+1), 3*math.pi*(K+1)<=8*K**1.5)
print("12pi<41:",12*math.pi, "d=3:",(math.sqrt(2)-1)*math.sin(math.pi/8),"d=4:",(5-math.sqrt(5))/20, math.sin(math.pi/10)/math.sqrt(5))
