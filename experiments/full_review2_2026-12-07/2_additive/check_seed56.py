# Exact check of Lemma lem:B-seed and its proof table (integers only).
from itertools import combinations
from fractions import Fraction
A=[0,1,12,15,22,29,32,43,44,48,50,52]; N=56
sums={}
for a,b in combinations(A,2): sums.setdefault((a+b)%N,[]).append((a,b))
print("covers Z_56:", set(sums)==set(range(N)), "num sets",len(A))
first={b for b in A if b!=0}|{(b+1)%N for b in A if b not in (0,1)}
print("first group size",len(first))
table={12:{15:27,22:34,29:41,43:55,44:0,48:4,50:6,52:8},
15:{22:37,32:47,43:2,44:3,48:7,50:9,52:11},
22:{32:54,44:10,48:14,52:18},29:{32:5,44:17,48:21,52:25},
32:{43:19,44:20,48:24,50:26,52:28},43:{44:31,48:35,52:39},
44:{48:36,50:38,52:40},48:{50:42},50:{52:46}}
ok=True; rs=[]
for a,row in table.items():
  for b,r in row.items():
    if not(a<b and a in A and b in A and (a+b)%N==r): ok=False; print("bad",a,b,r)
    rs.append(r)
print("table entries correct:",ok,"count",len(rs),"distinct",len(set(rs)))
print("table disjoint from first group:",not(set(rs)&first))
print("union = Z_56:", (set(rs)|first)==set(range(N)))
print("56/144 =",Fraction(56,144))
print("9pi/7 check: 1/(2*7/18)=",Fraction(18,14))
