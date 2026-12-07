# FLOATING POINT exploration: ratio n^d sin(pi/(2K)) / ((pi/2) d!)
from math import comb,factorial,sin,pi
for d in (2,3,4,6,10):
    print(d,[round(n**d*sin(pi/(2*comb(n,d)))/(pi/2*factorial(d)),6) for n in (d+1,d+2,d+5,50,1000)])
