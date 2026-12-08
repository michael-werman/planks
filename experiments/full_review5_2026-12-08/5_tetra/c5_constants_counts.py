"""EXACT: S_LO < s < S_HI (via s^2 = (2-sqrt2)/4, integer tests), S_HI-S_LO < 1e-30; leaf counts in both logs;
nodes = splits + leaves; 2373.6 s in minutes. FLOATING POINT: W_4(3/5) and the paper's lower bound expression."""
import sys, math; sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
from fractions import Fraction as F
import exact as E
def below_s(y):  # y < s  iff 2-4y^2 > sqrt2 (y>=0)
    w = 2 - 4 * y * y; return w > 0 and w * w > 2
def above_s(y):
    w = 2 - 4 * y * y; return w <= 0 or w * w < 2
print('S_LO < s:', below_s(E.S_LO), ' S_HI > s:', above_s(E.S_HI), ' gap < 1e-30:', E.S_HI - E.S_LO < F(1, 10**30))
main = dict(DOM=137686, ORD=2272016, INF=2923504, WIN=68782, WIT=8131320)
ind = dict(DOM=123577, ORD=2176946, INF=2917475, WIN=65625, WIT=8088521)
print('main leaves', sum(main.values()), '(paper 13533308); nodes', sum(main.values()) + 13533307, '(paper 27066615)')
print('independent leaves', sum(ind.values()), '(paper 13372144)')
print('wall time 2373.6 s =', 2373.6 / 60, 'min')
s = math.sin(math.pi / 8)
print('W(3/5) =', math.pi - 3 * math.asin(s + .6) - 5 * math.asin(s - .6), ' paper lower bound expr =',
      -math.pi / 2 + 3 * math.sqrt(1 - (s + .6)**2) + 5 * (.6 - s), '(floating point)')
