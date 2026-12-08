# EXACT: Lemma B-seed table and coverage
A=[0,1,12,15,22,29,32,43,44,48,50,52]; N=56
sums={(a+b)%N for i,a in enumerate(A) for b in A[i+1:]}
print("covers Z56:",len(sums)==N)
first={b for b in A if b!=0}|{(b+1)%N for b in A if b not in (0,1)}
print("first group size",len(first))
table={12:{15:27,22:34,29:41,43:55,44:0,48:4,50:6,52:8},15:{22:37,32:47,43:2,44:3,48:7,50:9,52:11},
22:{32:54,44:10,48:14,52:18},29:{32:5,44:17,48:21,52:25},32:{43:19,44:20,48:24,50:26,52:28},
43:{44:31,48:35,52:39},44:{48:36,50:38,52:40},48:{50:42},50:{52:46}}
ok=all((a+b)%N==r and a<b and a in A and b in A for a in table for b,r in table[a].items())
rs=[r for a in table for r in table[a].values()]
print("table sums correct",ok,"count",len(rs),"distinct",len(set(rs)),"disjoint from first",not(set(rs)&first))
print("union",len(set(rs)|first))
from fractions import Fraction as F
print(F(56,144), 1/(2*F(7,18)))
