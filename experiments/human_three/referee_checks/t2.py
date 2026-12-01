import math,random,sys
sys.path.insert(0,'.')
exec(open('t.py').read().split('random.seed(1)')[0])
pi=math.pi
# grid over normalized (a,b,c) and alpha polytope vertices + interior samples
N=60; bad=0; cnt=0
for i in range(N+1):
  a=pi/2*i/N
  for j in range(-N,N+1):
    b=a*j/N
    for k in range(-N,N+1,3):
      c=a*k/N
      m1,m2,m3=a-b,abs(c-b),a+c
      sl=pi-(m1+m2+m3)
      if sl< -1e-12: continue
      sl=max(sl,0)
      for w in [(1,0,0),(0,1,0),(0,0,1),(.5,.5,0),(0,.5,.5),(.5,0,.5),(1/3,1/3,1/3),(.9,.1,0),(.1,0,.9),(0,.9,.1)]:
        al=[m1+w[0]*sl,m2+w[1]*sl,m3+w[2]*sl]
        tn=[a,b,c,-a,-b,-c]; an=al+al; cnt+=1
        kk=rule(a,b,c,al)
        if not passes(tn,an,kk):
            bad+=1
            if bad<5: print("FAIL",a,b,c,al,kk)
print(cnt,bad)
# check facts
xs=[i/10000 for i in range(10001)]
f=lambda lo,hi:[lo+(hi-lo)*x for x in xs]
print("R6a",min(R(-x)-(pi/3-4/3*x) for x in f(0,pi/10)))
print("R6b",min(g(x)-(3*pi/5-1.5*(x-pi/10)) for x in f(pi/10,pi/6)))
print("R6c",min(g(x)+2*x-(2*pi/3+4/3*x) for x in f(0,pi/10)))
print("R6d",min(g(x)+4*x-pi for x in f(pi/10,pi/6)))
print("K",min(2*R(s)+R(-s)-pi for s in f(0,pi/6)))
print("g range",min(g(x) for x in f(0,pi/6)),max(g(x) for x in f(0,pi/6)),pi/2,2*pi/3)
print("R1",R(-pi/10)-pi/5,R(pi/10)-2*pi/5)
# R'' formula
h=1e-4
for t in [-0.4,0,0.3,1.2,1.5]:
    num=(R(t+h)-2*R(t)+R(t-h))/h**2; w=0.5-math.sin(t)
    print("R''",t,num,-(1-w*math.sin(t))/(2*(1-w*w)**1.5))
# Lemma B random
bad=0
for _ in range(10**6):
    be=random.uniform(1e-9,pi/6); ga=random.uniform(0,pi/6); a=max(be,ga)
    if not (2*R(-be)+g(ga)>=pi-1e-12 or g(be)+2*a+2*be>=pi-1e-12): bad+=1
print("LemmaB fails",bad)
