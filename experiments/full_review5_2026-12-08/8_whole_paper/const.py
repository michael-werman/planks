from math import comb
def best(d,n):
    K=comb(n,d); th=(n-d)/(n*(d-1))
    lo,hi=1.0,2.0
    for _ in range(200):
        x=(lo+hi)/2; e=x/K
        if x-1/x > (1-e*e-2*e**3)/(6*(2+th)): hi=x
        else: lo=x
    return lo
for d,n in [(2,3),(2,4),(2,5),(3,4),(4,5),(5,6),(2,100),(3,100)]:
    print(d,n,round(best(d,n),4))
