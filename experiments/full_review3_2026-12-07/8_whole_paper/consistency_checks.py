# Floating-point consistency checks for the whole-paper review (exploration only).
import math, itertools
from fractions import Fraction as Fr
A=[0,1,12,15,22,29,32,43,44,48,50,52]
print('seed covers Z56:', {(a+b)%56 for a,b in itertools.combinations(A,2)}==set(range(56)))
# lambda_2(5) cluster: limit lines through the centre with directions of the 10 chords
P=[(0,0),(10**6,0),(686808,111689),(134167,-477248),(619207,-873598)]
dirs=sorted(math.atan2(q[1]-p[1],q[0]-p[0])%math.pi for p,q in itertools.combinations(P,2))
gaps=[dirs[i+1]-dirs[i] for i in range(len(dirs)-1)]+[dirs[0]+math.pi-dirs[-1]]
print('lambda2(5) cluster limit sin(G/2)=',math.sin(max(gaps)/2), 'sin(pi/18)=',math.sin(math.pi/18))
# concyclic test for the five points
def det3(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
def incircle(a,b,c,d):
    m=[[p[0]-d[0],p[1]-d[1],(p[0]-d[0])**2+(p[1]-d[1])**2] for p in (a,b,c)]
    return det3(m)
print('incircle dets (0 => concyclic):',[incircle(*P[:3],P[k]) for k in (3,4)])
# n^d sin(pi/(2K)) >= (pi/2) d! for all n>d ?
bad=[]
for d in range(2,9):
    for n in range(d+1,400):
        K=math.comb(n,d)
        if n**d*math.sin(math.pi/(2*K)) < math.pi/2*math.factorial(d): bad.append((d,n))
print('n^d sin(pi/2K) < (pi/2)d! cases:',bad[:10])
# table numbers
k2=(1+math.sqrt(1297))/36; kinf=(1+math.sqrt(577))/24
print('kappa2',k2,2*k2,'kappa_inf',kinf,'9pi/7',9*math.pi/7, '46/45',46/45)
h=1/math.sqrt(10+4*math.sqrt(2)); print('h',h,16*h,16*math.sin(math.pi/12),23/135)
print('window bounds', 1/6, (math.sqrt(2)-1)*math.sin(math.pi/8), (5-math.sqrt(5))/20)
print('fig sums', sorted({(a+b)%6 for a,b in itertools.combinations([0,1,2,4],2)}))
