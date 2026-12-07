# Exact checks for Lemma lem:bang (Fractions). Unit vectors via rational points on the circle/sphere.
from fractions import Fraction as F
import itertools, random
random.seed(1)
def ratunit(d):
    # rational point on S^{d-1} by inverse stereographic projection
    t=[F(random.randint(-9,9),random.randint(1,9)) for _ in range(d-1)]
    s=F(0)+sum(a*a for a in t); return [2*a/(1+s) for a in t]+[(s-1)/(1+s)]
ip=lambda a,b: sum(x*y for x,y in zip(a,b))
bad=0; trials=0
for d in (1,2,3):
  for k in range(1,7):
    for _ in range(40):
      U=[ratunit(d) for _ in range(k)]; M=[F(random.randint(-20,20),10) for _ in range(k)]
      ep=F(random.randint(1,30),20)
      def x(xi): return [ep*sum(xi[i]*U[i][j] for i in range(k)) for j in range(d)]
      def f(xi): X=x(xi); return ip(X,X)-2*ep*sum(xi[i]*M[i] for i in range(k))
      for xi in itertools.product((1,-1),repeat=k):  # flip identity
        X=x(xi)
        for l in range(k):
          xj=list(xi); xj[l]=-xj[l]
          assert f(xj)-f(xi)==4*ep*xi[l]*(M[l]-ip(X,U[l]))+4*ep*ep
      best=max(itertools.product((1,-1),repeat=k),key=f); X=x(best); trials+=1
      for l in range(k):
        if best[l]*(ip(X,U[l])-M[l])<ep: bad+=1
print("trials",trials,"violations",bad)
# sharpness of eps>=1/k: d=1, k equal slabs of half-width 1/k tile [-1,1]
for k in range(1,6):
  e=F(1,k); cs=[-1+(2*i-1)*e for i in range(1,k+1)]
  assert cs[0]-e==-1 and cs[-1]+e==1 and all(cs[i+1]-cs[i]==2*e for i in range(k-1))
print("d=1 tiling: eps*sum|u_i v| =",[F(1,k)*k for k in range(1,6)])
