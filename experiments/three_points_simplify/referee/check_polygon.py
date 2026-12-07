# Exact vertex enumeration of the (c,s) polygon in 'Sine products'.
from fractions import Fraction as F
from itertools import combinations
# constraints a*c + b*s >= d
cons = {
 'c>=0':(1,0,0), 'c<=s/2':(-2,1,0), 's<=1':(0,-1,-1),
 '12c>=1':(12,0,1), '2c+2s>=1':(2,2,1), '6c+s>=1':(6,1,1), '3s<=12c+1':(12,-3,-1)}
verts=set()
for (n1,(a1,b1,d1)),(n2,(a2,b2,d2)) in combinations(cons.items(),2):
    det=a1*b2-a2*b1
    if det==0: continue
    c=F(d1*b2-d2*b1,det); s=F(a1*d2-a2*d1,det)
    if all(a*c+b*s>=d for a,b,d in cons.values()):
        verts.add((c,s))
print(sorted(verts))
claimed={(F(1,6),F(1,3)),(F(1,10),F(2,5)),(F(1,12),F(1,2)),(F(1,12),F(2,3)),(F(1,6),1),(F(1,2),1)}
print('match', verts==claimed)
import math
for c,s in sorted(verts):
    print(c,s, math.sin(math.pi*c)*math.sin(math.pi*(s-c)), '(float)')
