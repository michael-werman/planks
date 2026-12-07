# FLOATING POINT: sample polygon, check sin(pi c) sin(pi(s-c)) >= 1/4
import math,random
random.seed(1)
mn=9
for _ in range(2_000_000):
    c=random.uniform(1/12,1/2); s=random.uniform(1/3,1)
    if c<=s/2 and 12*c>=1 and 2*c+2*s>=1 and 6*c+s>=1 and 3*s<=12*c+1:
        mn=min(mn,math.sin(math.pi*c)*math.sin(math.pi*(s-c)))
print("min",mn, "min-1/4",mn-0.25)
