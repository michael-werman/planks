# EXACT checks (Fractions / ints) of Lemma chart-sumset, divided differences, transversal sums, counts, U_{d,j} limit.
from fractions import Fraction as Fr
from itertools import product
from math import prod, isqrt
def shift(v,i):  # cyclic shift S^i
    m=len(v); i%=m; return tuple(v[(h-i)%m] for h in range(m))
ok=True
for j in range(1,4):
  for m in range(2,5):
    for M in range(2,5):
      if M**((j+1)*(m-1))>6000: continue
      nu=Fr(M**(j+1)-1,2)
      G=list(product(range(M),repeat=m-1))
      B=[[tuple(Fr(g[h])-nu for h in range(m-1))+(nu,) for g in G]]
      B+=[[tuple(Fr(M**l*g[h]) for h in range(m-1))+(Fr(0),) for g in G] for l in range(1,j+1)]
      sums=set()
      cnt=0
      for combo in product(*B):
        cnt+=1; sums.add(tuple(sum(c[h] for c in combo) for h in range(m)))
      X=[Fr(k)-nu for k in range(M**(j+1))]
      target=set(tuple(x)+(nu,) for x in product(X,repeat=m-1))
      if sums!=target or cnt!=len(target): ok=False; print("FAIL sumset",j,m,M)
      # grid: X/nu from -1 to 1 step 1/nu
      Xs=sorted(x/nu for x in X)
      if Xs[0]!=-1 or Xs[-1]!=1 or any(Xs[k+1]-Xs[k]!=1/nu for k in range(len(Xs)-1)): ok=False; print("FAIL grid")
      # divided-difference coefficients and t_l, exact
      c=[Fr(1,prod(l-lp for lp in range(j+1) if lp!=l)) for l in range(j+1)]
      eta=Fr(1,10**(j+1))
      t=[tuple(eta*l**r for r in range(1,j)) for l in range(j+1)]
      if sum(c)!=0 or any(sum(c[l]*t[l][r] for l in range(j+1))!=0 for r in range(j-1)): ok=False; print("FAIL dd")
      if j>=2 and c[j]*prod(range(1,j+1))!=1: pass
      # w_T = sum c_l a_l with a_l = S^i b_l / c_l
      for i in range(m):
        for combo in list(product(*B))[:50]:
          a=[tuple(x/c[l] for x in shift(combo[l],i)) for l in range(j+1)]
          w=tuple(sum(c[l]*a[l][h] for l in range(j+1)) for h in range(m))
          if w!=shift(tuple(sum(cc[h] for cc in combo) for h in range(m)),i): ok=False; print("FAIL wT")
      # count: points per block = (j+1)*M^(m-1), n_M = m(j+1)M^(m-1)
      # distinct points: (t_l, S^i b / c_l)  (s factor irrelevant for coincidences)
      pts=set()
      for i in range(m):
        for l in range(j+1):
          for b in B[l]:
            pts.add((t[l],tuple(x/c[l] for x in shift(b,i))))
      nM=m*(j+1)*M**(m-1)
      print(f"j={j} m={m} M={M}: sums ok={sums==target}, |sums|={len(sums)}=M^((j+1)(m-1))={M**((j+1)*(m-1))}, n_M={nM}, distinct pts={len(pts)}")
print("ALL OK" if ok else "SOME FAIL")
# U_{d,j}: n^{(j+1)/(d-j)} * theta_M with M=floor((n/(m(j+1)))^{1/(m-1)}), float evaluation at large n
import math
for d,j in [(3,1),(4,1),(4,2),(5,2),(3,2),(2,1)]:
    m=d-j+1; U=math.sqrt(d-j)*((d-j+1)*(j+1))**((j+1)/(d-j))
    for n in [10**6,10**9,10**12]:
        M=int(round((n/(m*(j+1)))**(1/(m-1))))
        while (M+1)**(m-1)*m*(j+1)<=n: M+=1
        while M**(m-1)*m*(j+1)>n: M-=1
        th=math.sqrt(m-1)/(M**(j+1)-1)
        print(f"d={d} j={j} n={n:.0e}: n^e*theta={n**((j+1)/(d-j))*th:.4f}  U={U:.4f}  (float)")
