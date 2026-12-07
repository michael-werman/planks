# floating point check of localisation and of Q geometry
import random, math
random.seed(2)
def unit(d):
  x=[random.gauss(0,1) for _ in range(d)]; s=math.sqrt(sum(a*a for a in x)); return [a/s for a in x]
def ip(a,b): return sum(x*y for x,y in zip(a,b))
def inball(d):
  while True:
    x=[random.uniform(-1,1) for _ in range(d)]
    if ip(x,x)<=1: return x
worst=-1
for _ in range(200000):
  d=random.randint(2,4); v=unit(d); u=unit(d); m=random.uniform(-1.2,1.2)
  if ip(u,v)<0: u=[-a for a in u]; m=-m
  a=ip(u,v); s=math.sqrt(max(0,1-a*a)); tau=m*a
  y=inball(d); e=abs(ip(y,u)-m)
  worst=max(worst, abs(ip(y,v)-tau)-(s+e))
print("loc max violation", worst)
worst=-9
for _ in range(100000):
  d=random.randint(2,4); v=unit(d); m0=random.uniform(0,1); e=random.uniform(0,1); w=random.uniform(0,1-e)
  r=(1+m0-w-e)/2; assert 0<r<=1
  z=unit(d); rad=r*random.random()**(1/d); x=[-(1-r)*vi+rad*zi for vi,zi in zip(v,z)]
  worst=max(worst, ip(x,x)-1, ip(x,v)-(m0-w-e))
print("Q max violation", worst)
