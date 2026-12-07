# EXACT check of sum_S x_S^2 = theta * sum_S Var_S, theta=(n-d)/(n(d-1)), and C-S step.
from fractions import Fraction as Q
import itertools, random
random.seed(3)
for n,d in [(3,2),(4,2),(5,3),(7,3),(6,5),(8,4),(9,2)]:
    t=[Q(random.randint(-100,100),100) for _ in range(n)]
    tb=sum(t)/n
    sx=Q(0); sv=Q(0)
    for S in itertools.combinations(range(n),d):
        ts=sum(t[g] for g in S)/d
        sx+=(ts-tb)**2; sv+=sum((t[g]-ts)**2 for g in S)/d
    th=Q(n-d,n*(d-1))
    print(n,d, sx==th*sv, sx, th*sv)
# C-S: (x+e)^2 <= (1+th)(x^2/th+e^2): equality iff e = x/th; check min over grid
th=Q(1,3)
print(min((1+th)*(x*x/th+e*e)-(x+e)**2 for x in [Q(i,7) for i in range(-10,11)] for e in [Q(j,5) for j in range(0,11)]))
