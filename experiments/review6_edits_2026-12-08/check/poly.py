from fractions import Fraction as Fr
import itertools, math, random
# constraints a*c+b*w>=e  (exact)
C=[(12,0,1),(2,2,1),(6,1,1),(12,-3,-1),(-2,1,0),(0,-1,-1)]  # 12c>=1,2c+2w>=1,6c+w>=1,12c-3w>=-1, w-2c>=0 (c<=w/2), -w>=-1
V=set()
for (a1,b1,e1),(a2,b2,e2) in itertools.combinations(C,2):
    D=a1*b2-a2*b1
    if D==0: continue
    c=Fr(e1*b2-e2*b1,D); w=Fr(a1*e2-a2*e1,D)
    if all(a*c+b*w>=e for a,b,e in C): V.add((c,w))
print("exact vertices:",sorted(V))
# floating point: (G) at tau => F^j_k >= 1/4 for random t (floating point check)
s=lambda u: math.sin(math.pi*u)
def G(t,k):
    W=lambda i: t[i%6]+t[(i+1)%6]+t[(i+2)%6]; tau=t[k%6]
    return 6*tau>=1 and all(3*w<=6*tau+1 and tau+2*w>=1 and 3*tau+w>=1 for w in (W(k-2),W(k-1),W(k)))
random.seed(3); mn=9; cnt=0
for _ in range(400000):
    a=[random.random()**random.choice([1,3]) for _ in range(6)]; S=sum(a); t=[x/S for x in a]
    for k in range(6):
        if G(t,k):
            tk=t[k]
            F1=s(tk/2)*s(tk/2+t[(k+1)%6]+t[(k+2)%6]); F2=s(tk/2)*s(tk/2+t[(k-1)%6]+t[(k-2)%6]); F3=s(tk/2+t[(k-1)%6])*s(tk/2+t[(k+1)%6])
            mn=min(mn,F1,F2,F3); cnt+=1
print("floating point: min F over",cnt,"(t,k) with (G):",mn)
