# FLOATING POINT exploration of the six-point reformulation.
# Three pairwise crossing chords X_k X_{k+3} (k=1,2,3) of the unit circle, X_1..X_6 in cyclic order, arcs a_1..a_6 >= 0
# (a_k = arc from X_k to X_{k+1}), sum 2pi.  For X on the circle, dist(X, line X_kX_{k+3}) = |XX_k||XX_{k+3}|/2.
# Test candidate rules for X: midpoint of the largest arc; best of the six arc midpoints.
import numpy as np
from scipy.optimize import minimize
def pts(a):
    th=np.r_[0,np.cumsum(a)[:-1]]; return th
def fval(a,x):
    th=pts(a); v=[]
    for k in range(3):
        p,q=th[k],th[k+3]
        v.append(2*abs(np.sin((x-p)/2)*np.sin((x-q)/2)))  # = dist(X, chord line)
    return min(v)
def mids(a):
    th=pts(a); return th+np.asarray(a)/2
def rule_largest(a): k=np.argmax(a); return fval(a,mids(a)[k])
def rule_best_mid(a): return max(fval(a,m) for m in mids(a))
def norm(z):
    a=np.abs(z); return 2*np.pi*a/a.sum()
if __name__=='__main__':
  rng=np.random.default_rng(3)
  for name,rule in (('largest-arc midpoint',rule_largest),('best of 6 arc midpoints',rule_best_mid)):
      best=(9,None)
      for s in range(3000):
          a=norm(rng.random(6)**rng.choice([1,3,8]))
          v=rule(a)
          if v<best[0]: best=(v,a)
      z=best[1]
      for _ in range(5):
          o=minimize(lambda z:rule(norm(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=5000)); z=o.x
      print('FLOATING POINT rule=%s: random min %.6f, after NM %.9f at arcs(deg) %s'%(name,best[0],o.fun,np.round(np.degrees(norm(z)),3)))
