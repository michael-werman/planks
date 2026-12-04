# EXACT (integer brute force), not a certificate: p_2(5)=9, p_2(6)=13, p_2(7)=17. Used in paper1 (sentence after the lambda_2(5) bound).
# Command: python3 -I p2_small.py > log_p2_small.txt
# exact brute force: p_2(n) = largest N such that some n-subset of Z_N has sums of 2 distinct elements covering Z_N
from itertools import combinations
def ok(N,n):
    for rest in combinations(range(1,N),n-1):
        S=(0,)+rest
        if len({(a+b)%N for a,b in combinations(S,2)})==N: return True
    return False
for n in (5,6,7):
    K=n*(n-1)//2
    best=max(N for N in range(n,K+1) if ok(N,n))
    print(n,best)
