# FLOATING POINT (mpmath, 60 digits) exploration of Prop B-random's parameters; not a certificate.
import mpmath as mp
mp.mp.dps=60
for d in [55,100,1000,10**4]:
    L=mp.log(d); delta=1/L; n0=int(mp.ceil(d**3*L**3))
    C=mp.binomial(n0,d)
    # largest N with C/N >= (1+2delta) log(2N): solve f(N)=C/N-(1+2delta)log(2N)=0 (decreasing)
    f=lambda N: C/N-(1+2*delta)*mp.log(2*N)
    N=C
    for _ in range(200): N=C/((1+2*delta)*mp.log(2*N))
    N=mp.floor(N)
    mu=C/N
    print(d, "mu/(d log d)=",mp.nstr(mu/(d*L),8), " n0^2<=N:", n0**2<=N,
          " mu d^2<=delta(n0-d+1):", mu*d*d<=delta*(n0-d+1),
          " sigma d! lower*(2 d log d)=", mp.nstr(C*mp.factorial(d)/n0**d/mu*2*d*L,8))
