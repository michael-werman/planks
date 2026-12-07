import math,random
# Claim 3 identity (floating point)
mx=0
for _ in range(10000):
    a,b,c=[random.uniform(-10,10) for _ in range(3)]
    L=[math.sin(b-a)*math.cos(c), math.sin(b-a)*math.sin(c)]
    R=[math.sin(b-c)*math.cos(a)+math.sin(c-a)*math.cos(b), math.sin(b-c)*math.sin(a)+math.sin(c-a)*math.sin(b)]
    mx=max(mx,abs(L[0]-R[0]),abs(L[1]-R[1]))
print("identity max err",mx)
for K in [1,2,3,10]:
    print(K, math.sin((K-1)*math.pi/K), math.sin(math.pi/K))
# Claim 1: equidistributed K directions -> max_v sum |<u,v>| / K
for K in [10,100,1000]:
    th=[ (j+0.5)*math.pi/K for j in range(K)]
    m=max(sum(abs(math.cos(t-p)) for t in th)/K for p in [i*math.pi/2000 for i in range(2000)])
    print(K,m,2/math.pi)
for n in [10,100,1000]:
    K=n*(n-1)//2; print(n, n*n*math.pi/(2*K))
# Claim 2: trivial ratio bound (d+1)^(d-1)/d! vs 2 d log d
for d in [2,5,10,20]:
    print(d,(d+1)**(d-1)/math.factorial(d), 2*d*math.log(d))
