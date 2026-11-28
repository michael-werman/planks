# FLOATING POINT exploration (not a proof): values of chi_{i,d} for Paper I, Section 3.
# FLOATING POINT: chi_i(d) = sup_{0<=a<1} E[(1/r-1)(a/r)^i]/(1-a), via y-substitution integrals (mpmath quad).
from mpmath import mp, mpf, quad, sqrt, gamma, pi, findroot
mp.dps=25
def phi(i,a,k):
    a=mpf(a); D=(1-a)*(1-a*a)**k
    f=lambda y:(1-y)**k*(1+y)**(k-1)*(a/y)**i
    return 2*k*quad(f,[a,(1+a)/2,1])/D
for d in (4,5,6,7,8,10):
    k=mpf(d-3)/2; Ab=mpf(2)/(d-1); C=sqrt(pi)*gamma(mpf(d-1)/2)/gamma(mpf(d-2)/2)
    res=[]
    for i in (1,2):
        best=(0,0)
        for j in range(1,200):
            a=mpf(j)/200; v=phi(i,a,k)
            if v>best[0]: best=(v,a)
        res.append(best)
    print(d, 'C-1=%.5f'%(C-1), '1-Ab=%.5f'%(1-Ab), 'chi1=%.5f at %.3f'%(res[0][0],res[0][1]), 'chi2=%.5f at %.3f'%(res[1][0],res[1][1]))
