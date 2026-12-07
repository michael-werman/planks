# floating-point sanity checks of numbers quoted in the paper (not certificates)
import math, itertools
P=[(0,0),(1e6,0),(686808,111689),(134167,-477248),(619207,-873598)]
P=[(x*1e-12,y*1e-12) for x,y in P]
lines=[]
for a,b in itertools.combinations(P,2):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); u=(-dy/L,dx/L); m=u[0]*a[0]+u[1]*a[1]; lines.append((u,m))
best=0
for k in range(200000):
    t=2*math.pi*k/200000; x=(math.cos(t),math.sin(t))
    best=max(best,min(abs(u[0]*x[0]+u[1]*x[1]-m) for u,m in lines))
print("lambda2(5) set, max over circle ~",best)
h=1/math.sqrt(10+4*math.sqrt(2)); print("h",h,"sin(pi/12)",math.sin(math.pi/12),"16h",16*h,"16sin",16*math.sin(math.pi/12))
print("23/135",23/135,"sin(pi/18)",math.sin(math.pi/18))
k2=(1+math.sqrt(1297))/36; print("kappa2",k2,2*k2,"kinf",(1+math.sqrt(577))/24,"9pi/7",9*math.pi/7)
s=math.sin(math.pi/8);print("W(3/5) lower",-math.pi/2+3*math.sqrt(1-(s+.6)**2)+5*(.6-s))
print("window bounds", [math.sin(math.pi/(2*K))*math.cos(math.pi/K)/(1+math.cos(math.pi/K)) for K in (3,4,5)])
print("tau", (math.sqrt(64+225*s*s)-17*s)/8)
r=46/135; print(91/2070,(1-r*r-2*r**3)/18, 1980043/2460375, 1-r*r-2*r**3)
