# Exact checks: Lemma B-seed table, Prop B-blowup(a) interval claim, small constants.
from fractions import Fraction as F
from itertools import combinations
A=[0,1,12,15,22,29,32,43,44,48,50,52]; N=56
sums={ (a+b)%N for a,b in combinations(A,2)}
print("A56 covers Z56:", sums==set(range(N)), len(A))
first={b for b in A if b!=0} | {(b+1)%N for b in A if b not in (0,1)}
print("first-group size:", len(first))
table={12:{15:27,22:34,29:41,43:55,44:0,48:4,50:6,52:8},15:{22:37,32:47,43:2,44:3,48:7,50:9,52:11},
22:{32:54,44:10,48:14,52:18},29:{32:5,44:17,48:21,52:25},32:{43:19,44:20,48:24,50:26,52:28},
43:{44:31,48:35,52:39},44:{48:36,50:38,52:40},48:{50:42},50:{52:46}}
ok=all((a+b)%N==r for a in table for b,r in table[a].items())
rs=[r for a in table for r in table[a].values()]
print("table sums correct:",ok,"entries:",len(rs),"distinct:",len(set(rs)),
      "disjoint from first:",not (set(rs)&first),"union=Z56:",set(rs)|first==set(range(N)))
print("7/18:",F(56,144)==F(7,18), " pi/(2*7/18) coefficient:",F(1,2)/F(7,18))
# (a): sums of d distinct elements of {0..n-1} are exactly the interval
bad=[]
for d in range(1,6):
  for n in range(d+1,13):
    s={sum(c) for c in combinations(range(n),d)}
    lo=d*(d-1)//2; I=set(range(lo,lo+d*(n-d)+1))
    if s!=I or d*(n-d)+1<n or {x%n for x in s}!=set(range(n)): bad.append((d,n))
print("(a) interval claim failures:",bad)
# e^{1/2}<1.65 <=> e<2.7225 ; e<sum_{k<=12}1/k! + tail
e_up=sum(F(1,__import__('math').factorial(k)) for k in range(13))+F(2,__import__('math').factorial(13))
print("e upper bound < 2.7225:", e_up<F(27225,10000))
# e^4 between 54 and 55: e^4 > sum_{k<=20} 4^k/k!, e^4 < that + 2*4^21/21!
import math
lo=sum(F(4**k,math.factorial(k)) for k in range(21)); hi=lo+F(2*4**21,math.factorial(21))
print("54<e^4<55:", lo>54 and hi<55)
# (1+2x)(1-0.825x)>=1 on (0,1/4]: 1.175x-1.65x^2>=0 iff x<=1.175/1.65
print("root:",F(1175,1650), F(1175,1650)>F(1,4))
# 4 log2 * d^2 >= d+1 for d>=1: log2 > 1/2
print("log2>1/2 exact via series lower bound:", sum(F(1,k*2**k) for k in range(1,10))>F(1,2))
# 3/2 log 2 < 2 <= n0
