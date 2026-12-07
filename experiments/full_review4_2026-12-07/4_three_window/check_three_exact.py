"""Exact checks for Proposition prop:three (three points) and Remark rem:boundary.
Run: python3 -I -B check_three_exact.py
All arithmetic in this file is exact (Fractions) unless labelled FLOAT."""
from fractions import Fraction as Fr
from itertools import combinations
import random

# ---- (1) polygon of (eq:sixarc-star) together with c <= s/2, s <= 1 ----
# constraints as a*c + b*s <= r
cons = [
    (Fr(1), Fr(-1, 2), Fr(0)),    # c <= s/2
    (Fr(0), Fr(1), Fr(1)),        # s <= 1
    (Fr(-12), Fr(0), Fr(-1)),     # 12c >= 1
    (Fr(-2), Fr(-2), Fr(-1)),     # 2c+2s >= 1
    (Fr(-6), Fr(-1), Fr(-1)),     # 6c+s >= 1
    (Fr(-12), Fr(3), Fr(1)),      # 3s <= 12c+1
]
verts = set()
for (a1, b1, r1), (a2, b2, r2) in combinations(cons, 2):
    det = a1 * b2 - a2 * b1
    if det == 0:
        continue
    c = (r1 * b2 - r2 * b1) / det
    s = (a1 * r2 - a2 * r1) / det
    if all(a * c + b * s <= r for a, b, r in cons):
        verts.add((c, s))
claimed = {(Fr(1, 6), Fr(1, 3)), (Fr(1, 10), Fr(2, 5)), (Fr(1, 12), Fr(1, 2)),
           (Fr(1, 12), Fr(2, 3)), (Fr(1, 6), Fr(1)), (Fr(1, 2), Fr(1))}
print("polygon vertices:", sorted(verts))
print("equal to claimed:", verts == claimed)
print("0<c<=s-c<1 at all vertices:", all(0 < c <= s - c < 1 for c, s in verts))

# ---- (2) linear condition (eq:sixarc-G) on random exact normalised t ----
def blocks(t):
    return [t[i] + t[(i + 1) % 6] + t[(i + 2) % 6] for i in range(6)]

def G_lin(t, k):
    tau = t[k % 6]
    if 6 * tau < 1:
        return False
    w = blocks(t)
    for b in (w[(k - 2) % 6], w[(k - 1) % 6], w[k % 6]):
        if not (3 * b <= 6 * tau + 1 and tau + 2 * b >= 1 and 3 * tau + b >= 1):
            return False
    return True

def normalise(t):
    w = blocks(t)
    i = max(range(6), key=lambda j: w[j])
    t = t[i:] + t[:i]
    if t[0] < t[2]:
        t = [t[(2 - j) % 6] for j in range(6)]
    return t

def piece_k(t):
    p, q, r, x, y, z = t
    h = 3 * p + 2 * (y + z) - 1
    ks = []
    if q >= p: ks.append(('I', 1))
    if p >= q and h >= 0: ks.append(('II', 0))
    if p >= q >= r and h <= 0: ks.append(('III', 1))
    if p >= r >= q and h <= 0: ks.append(('IV', 2))
    return ks

random.seed(1)
bad = 0; nbad_any = 0; N = 200000
for it in range(N):
    mode = it % 3
    if mode == 0:
        raw = [random.randint(0, 60) for _ in range(6)]
    elif mode == 1:
        raw = [random.choice([0, 0, random.randint(0, 12)]) for _ in range(6)]
    else:
        raw = [random.randint(0, 6) for _ in range(6)]
    S = sum(raw)
    if S == 0:
        continue
    t = normalise([Fr(a, S) for a in raw])
    w = blocks(t)
    assert w[0] == max(w) and t[0] >= t[2]
    pk = piece_k(t)
    if not pk:
        bad += 1
    for name, k in pk:
        if not G_lin(t, k):
            nbad_any += 1
            print("FAIL", name, t)
            break
print(f"random exact t: {N} samples, uncovered by pieces: {bad}, piece->G_k failures: {nbad_any}")

# ---- (3) the three equality points of rem:boundary ----
for t in ([Fr(1,3),0,Fr(1,3),0,Fr(1,3),0], [Fr(1,6)]*6,
          [Fr(1,3),Fr(1,6),Fr(1,6),Fr(1,3),0,0]):
    t = [Fr(a) for a in t]
    w = blocks(t)
    print("t=", [str(a) for a in t], "w0 max:", w[0] == max(w), "p>=r:", t[0] >= t[2],
          "pieces:", [n for n, _ in piece_k(t)])

# ---- (4) T_ell membership: apex squared norm ----
import sympy as sp
l = sp.symbols('l', positive=True)
apex = (1 - l/2, l/(2*sp.sqrt(3)))
print("apex |.|^2 - (1-l+l^2/3) =", sp.simplify(apex[0]**2 + apex[1]**2 - (1 - l + l**2/3)))
# distances of (1/2, sqrt3/2) to the three lines through b=(1,0) of directions 0, pi/6, -pi/6
P = sp.Matrix([sp.Rational(1,2), sp.sqrt(3)/2]); b = sp.Matrix([1, 0])
for phi in (0, sp.pi/6, -sp.pi/6):
    nrm = sp.Matrix([-sp.sin(phi), sp.cos(phi)])
    print("dir", phi, "dist", sp.nsimplify(sp.simplify(abs((P - b).dot(nrm)))))
# 2 cos(th) sin(th - pi/6) == sin(2th - pi/6) - 1/2
th = sp.symbols('th')
print("product identity:", sp.simplify(sp.expand_trig(2*sp.cos(th)*sp.sin(th - sp.pi/6) - (sp.sin(2*th - sp.pi/6) - sp.Rational(1,2)))))
# sine values at vertices
print("sin(pi/10)sin(3pi/10) =", sp.nsimplify(sp.simplify(sp.sin(sp.pi/10)*sp.sin(3*sp.pi/10))),
      " sin(pi/12)sin(5pi/12) =", sp.simplify(sp.sin(sp.pi/12)*sp.sin(5*sp.pi/12)))
