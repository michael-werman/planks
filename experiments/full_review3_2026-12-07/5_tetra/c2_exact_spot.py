# EXACT (Fractions/ints). Spot checks against the certificate's exact.py (imported read-only, run with -B).
import sys, random
sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
import exact as E
from fractions import Fraction as Fr
random.seed(1)
DEN = E.DEN
# (1) s bracket: y >= s iff 2-4y^2 <= sqrt2 ; check S_LO < s < S_HI exactly, and gap < 1e-30
def le_s(y):   # y <= s  (y>0)  iff 2-4y^2 >= sqrt2 iff 2-4y^2>=0 and (2-4y^2)^2 >= 2
    w = 2 - 4*y*y; return w >= 0 and w*w >= 2
def ge_s(y):
    w = 2 - 4*y*y; return w <= 0 or w*w <= 2
print('S_LO<=s:', le_s(E.S_LO), ' S_HI>=s:', ge_s(E.S_HI), ' gap<1e-30:', E.S_HI - E.S_LO < Fr(1, 10**30))
# (2) radius bound r_i (Cell.r) vs exact |St(p)-St(p0)|^2 at random rational points of random boxes
viol = 0; worst = Fr(0)
for trial in range(3000):
    lo = [0, -DEN, -DEN, -DEN, 0, -DEN, 0, -DEN, -DEN]; hi = [DEN]*9
    for _ in range(random.randint(3, 40)):
        k = random.randrange(9); mid = (lo[k]+hi[k])//2
        if random.random() < .5: hi[k] = mid
        else: lo[k] = mid
    C = E.Cell(lo, hi)
    for _ in range(3):
        p = [Fr(random.randint(lo[k], hi[k]), DEN) for k in range(9)]
        U = [(0, 0, 1), E.st(p[4], Fr(0)), E.st(p[5], p[6]), E.st(p[7], p[8])]
        for i in range(1, 4):
            d = [U[i][t]-C.U0[i][t] for t in range(3)]
            dd = E.dot(d, d)
            if dd > C.r[i]**2: viol += 1
            if C.r[i] > 0: worst = max(worst, dd / C.r[i]**2)
        # ORD inequality | |<u,v>| - |<u0,v0>| | <= r_i + r_j for all pairs
        for i in range(4):
            for j in range(i+1, 4):
                lhs = abs(abs(E.dot(U[i], U[j])) - abs(E.dot(C.U0[i], C.U0[j])))
                if lhs > C.r[i] + C.r[j]: viol += 1
print('radius/ORD bound violations:', viol, ' max |du|^2/r^2 =', float(worst), '(float display only)')
# (3) extremal pencil in normalised coordinates: m=0, a2=1, a3=sqrt2-1, b3=0, a4=-(sqrt2-1), b4=0.
# box of side 2^-12 (dyadic), containing the pencil point; labelling c_k=q_k: perm [0,2,1,3], signs [1,1,1,-1]
h = DEN >> 12
a3 = E.R2L - 1  # rational approx; the box must contain sqrt2-1
def box(cen):   # integer box of width 2h around dyadic cen (cen in Fr), clipped to D
    c = int(cen * DEN) // h * h
    return c - h, c + h
lo = [0]*9; hi = [0]*9
for k, (l, u) in enumerate([( -h, h), (-h, h), (-h, h), (-h, h)]):
    lo[k], hi[k] = l, u
lo[0] = 0                                   # m1 in [0, h]
lo[4], hi[4] = DEN - 2*h, DEN               # a2 in [1-2h, 1]
lo[5], hi[5] = box(a3); lo[6], hi[6] = 0, 2*h
lo[7], hi[7] = box(-a3); lo[8], hi[8] = -h, h
C = E.Cell(lo, hi)
inside = (Fr(lo[5], DEN)**2 < 3 - 2*E.R2H) and (Fr(hi[5], DEN)**2 > 3 - 2*E.R2L) and lo[5] > 0
print('pencil point a3=sqrt2-1 inside box (exact):', inside)
R = Fr(int(E.R2L * (1 << 30)), 1 << 30)
ab = []
for k in range(8):
    ab += [(R, Fr(1)), (Fr(1), R)]
print('exact check_win on pencil box (side 2^-12, labelling c_k=q_k, (a,b)=(~sqrt2,1),(1,~sqrt2)):',
      E.check_win(C, [0, 2, 1, 3], [1, 1, 1, -1], ab))
# also the opposite orientation a3 = -(sqrt2-1), a4 = sqrt2-1 should work with perm [0,3,1,2]
lo2 = lo[:]; hi2 = hi[:]
lo2[5], hi2[5] = box(-a3); lo2[7], hi2[7] = box(a3)
print('mirror pencil box:', E.check_win(E.Cell(lo2, hi2), [0, 3, 1, 2], [1, 1, 1, -1], ab))
print('pencil box with side 2^-4 (should fail by margin or pass):',
      E.check_win(E.Cell([0,-DEN//16,-DEN//16,-DEN//16,DEN-DEN//8,box(a3)[0]-DEN//16,0,box(-a3)[0]-DEN//16,-DEN//16],
                         [DEN//16,DEN//16,DEN//16,DEN//16,DEN,box(a3)[1]+DEN//16,DEN//8,box(-a3)[1]+DEN//16,DEN//16]),
                  [0, 2, 1, 3], [1, 1, 1, -1], ab))
# (4) run counts
L = [137686, 2272016, 2923504, 68782, 8131320]
print('leaf sum', sum(L), ' total = 2*leaves-1:', 2*sum(L)-1 == 27066615)
L2 = [123577, 2176946, 2917475, 65625, 8088521]; print('independent leaf sum', sum(L2))
