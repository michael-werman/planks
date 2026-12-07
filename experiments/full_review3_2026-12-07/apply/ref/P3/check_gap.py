# EXACT check: for seeds b in Z_N (every residue a d-sum of distinct b_k), the d-sums of
# theta_k = pi*b_k/N + theta0 mod pi (and their negatives) have exactly N equally spaced values, gap pi/N.
# Angles are represented exactly in units of pi as Fractions.
from fractions import Fraction as Fr
from itertools import combinations
def check(d,b,N):
    assert len(set(x%N for x in b))==len(b)
    assert {sum(F)%N for F in combinations(b,d)}==set(range(N)), "not a seed"
    th0=Fr(1,2*N)  # 0<theta0<pi/N
    th=[Fr(x,N)+th0 for x in b]
    assert all(0<t<1 for t in th)
    for sign in (1,-1):
        S=sorted({(sign*sum(F))%1 for F in combinations(th,d)})
        gaps=[S[i+1]-S[i] for i in range(len(S)-1)]+[S[0]+1-S[-1]]
        assert len(S)==N and max(gaps)==Fr(1,N)==min(gaps)
    return True
print(check(2,[0,1,2],3), check(3,[0,1,2,3],4), check(2,[0,1,2,4],6))
# sigma_d lower bound arithmetic: p_d(d+1)>=d+1 => p/(d+1)^d >= (d+1)^(1-d)
for d in range(2,8): assert Fr(d+1,(d+1)**d)==Fr(1,(d+1)**(d-1))
print("ok")
