from fractions import Fraction as Fr
from math import comb, factorial, sin, pi, sqrt, cos, floor
from itertools import combinations
# Claim1 (exact, in units of pi): sums over d-subsets of theta_k=(k-1/2)/(d+1), mod 1, gaps
for d in range(2,8):
    th=[Fr(2*k-1,2*(d+1)) for k in range(1,d+2)]
    S=sorted(set(sum(c)%1 for c in combinations(th,d)))
    gaps=[S[i+1]-S[i] for i in range(len(S)-1)]+[1-S[-1]+S[0]]
    assert len(S)==d+1 and all(g==Fr(1,d+1) for g in gaps), d
    assert all(0<t<1 for t in th)
print("claim1 gaps exact ok d=2..7")
# Claim2 (float): n^d sin(pi/(2K)) >= pi/2 d!, and exact pieces
for d in range(2,9):
    for n in range(d+1,d+60):
        K=comb(n,d)
        assert n**d*sin(pi/(2*K))>=pi/2*factorial(d)*(1-1e-12),(d,n)
        assert n**d*(n-1)>=n*factorial(d)*K   # exact ints
        assert K>=n
print("claim2 ineq ok (float for sin, exact for products)")
mins=min((n**d*sin(pi/(2*comb(n,d)))/(pi/2*factorial(d)),d,n) for d in range(2,9) for n in range(d+1,d+60)); print("min ratio",mins)
# Claim4 (float): q_{k+1}=sqrt2 q_k+q_{k+3}, q_{k+2}=q_k+sqrt2 q_{k+3}, slack
q=lambda k:(cos(k*pi/4),sin(k*pi/4)); s=sin(pi/8)
for k in range(8):
    for j,(g,gp) in [(k+1,(sqrt(2),1)),(k+2,(1,sqrt(2)))]:
        r=[q(j)[i]-g*q(k)[i]-gp*q(k+3)[i] for i in range(2)]
        print(k,j,round(g*s+gp*s-sqrt(r[0]**2+r[1]**2)-s-sqrt(2)*s,12),end='; ')
print()
# Claim5 (float): n^{(j+1)/(d-j)} theta_M -> U
for d in range(2,6):
  for j in range(0,d):
    m=d-j+1; U=sqrt(d-j)*((d-j+1)*(j+1))**((j+1)/(d-j))
    for n in [10**6,10**9,10**12]:
        M=floor((n/(m*(j+1)))**(1/(m-1)))
        if M<2: continue
        assert m*(j+1)*M**(m-1)<=n
        th=sqrt(m-1)/(M**(j+1)-1)
        print(d,j,n,round(n**((j+1)/(d-j))*th/U,4),end=' | ')
    print()
