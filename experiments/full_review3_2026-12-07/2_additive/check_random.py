# Exact checks for Lemma B-random / Prop B-random inequalities (Fractions); last block is floating point.
from fractions import Fraction as F
from math import comb, factorial
K=15
e_up=sum(F(1,factorial(k)) for k in range(K+1))+F(2,factorial(K+1))
e_lo=sum(F(1,factorial(k)) for k in range(K+1))
print("e < 1.65^2 = 2.7225:", e_up < F(165,100)**2)
print("e^4 < 55:", e_up**4 < 55, "  e^4 > 54 :", e_lo**4>54)
# (1+2δ)(1-0.825δ) >= 1 on (0,1/4]: equals 1+δ(1.175-1.65δ), and 1.175-1.65/4>0
print("1.175-1.65*(1/4) =", F(1175,1000)-F(165,100)/4)
# product / Bernoulli bounds at sample (n0,d)
for n0,d in [(12,3),(40,3),(200,7),(1000,10),(6,3)]:
    lhs=F(comb(n0,d)-comb(n0-d,d)-1); rhs=F(comb(n0,d)*d*d,n0-d+1)
    pr=F(comb(n0,d)*factorial(d),n0**d)
    print((n0,d),"deg bound",lhs<=rhs," prod>=1-d^2/2n0",pr>=1-F(d*d,2*n0), " C(n0,d)>=(n0/d)^d", comb(n0,d)>=F(n0,d)**d)
# n0>=2d derivation: 4 log2 d^2 >= d+1 for d>=1 using log2 > 0.69
print("4*0.69*d^2>=d+1 for d=1..5:", all(4*F(69,100)*d*d>=d+1 for d in range(1,6)))
