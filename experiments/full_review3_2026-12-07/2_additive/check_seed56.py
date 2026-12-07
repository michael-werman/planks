# Exact check of Lemma lem:B-seed (integers only).
A=[0,1,12,15,22,29,32,43,44,48,50,52]; N=56
assert len(set(A))==12
sums={(a+b)%N for i,a in enumerate(A) for b in A[i+1:]}
print("all residues covered:", sums==set(range(N)))
first={b%N for b in A if b!=0}|{(1+b)%N for b in A if b not in (0,1)}
print("|0+b u 1+b| =", len(first), "overlap:", sorted({b for b in A if b!=0}&{(1+b)%N for b in A if b not in (0,1)}))
table={12:{15:27,22:34,29:41,43:55,44:0,48:4,50:6,52:8},15:{22:37,32:47,43:2,44:3,48:7,50:9,52:11},
22:{32:54,44:10,48:14,52:18},29:{32:5,44:17,48:21,52:25},32:{43:19,44:20,48:24,50:26,52:28},
43:{44:31,48:35,52:39},44:{48:36,50:38,52:40},48:{50:42},50:{52:46}}
ok=True; tv=[]
for a,row in table.items():
    for b,r in row.items():
        if not(a in A and b in A and a<b and (a+b)%N==r): ok=False; print("bad",a,b,r)
        tv.append(r)
print("table entries correct:",ok," count:",len(tv)," distinct:",len(set(tv)))
print("table disjoint from first 20:", not(set(tv)&first), " union = Z_56:", (set(tv)|first)==set(range(N)))
from fractions import Fraction as F
print("56/144 =",F(56,144))
