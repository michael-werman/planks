"""FLOATING-POINT sanity checks (not certificates) for prop:three and the F^j_k formulas.
Run: python3 -I -B check_three_float.py"""
import math, random
random.seed(7)

def dist_line(X, Y, Z):
    (x, y), (a, b), (c, d) = X, Y, Z
    return abs((c - a) * (y - b) - (d - b) * (x - a)) / math.hypot(c - a, d - b)

def chord_ends(Y, Z):
    # intersections of line YZ with unit circle, as angles
    (a, b), (c, d) = Y, Z
    dx, dy = c - a, d - b
    A = dx*dx + dy*dy; B = 2*(a*dx + b*dy); C = a*a + b*b - 1
    disc = math.sqrt(max(B*B - 4*A*C, 0))
    out = []
    for sgn in (-1, 1):
        u = (-B + sgn*disc) / (2*A)
        out.append(math.atan2(b + u*dy, a + u*dx) % (2*math.pi))
    return out

def rand_pt():
    while True:
        x, y = random.uniform(-1, 1), random.uniform(-1, 1)
        if x*x + y*y <= 1:
            return (x, y)

worst = 9.0
for it in range(20000):
    if it % 2:
        c0 = rand_pt(); sc = 10**random.uniform(-4, 0)
        V = []
        while len(V) < 3:
            p = (c0[0] + sc*random.uniform(-1, 1), c0[1] + sc*random.uniform(-1, 1))
            if p[0]**2 + p[1]**2 <= 1: V.append(p)
    else:
        V = [rand_pt() for _ in range(3)]
    lines = [(V[0], V[1]), (V[1], V[2]), (V[2], V[0])]
    angs = sorted(a for L in lines for a in chord_ends(*L))
    best = 0.0
    for i in range(6):
        a0, a1 = angs[i], angs[(i + 1) % 6] + (2*math.pi if i == 5 else 0)
        m = (a0 + a1) / 2
        X = (math.cos(m), math.sin(m))
        best = max(best, min(dist_line(X, *L) for L in lines))
    worst = min(worst, best)
print("FLOAT: min over random triangles of max_k min-dist from arc midpoints =", worst)

# F^j_k formula vs direct geometry for random t (FLOAT)
vs = lambda u: math.sin(math.pi * u)
err = 0
for it in range(2000):
    raw = [random.random() for _ in range(6)]; S = sum(raw); t = [a / S for a in raw]
    pos = [0.0]
    for i in range(5): pos.append(pos[-1] + t[i])
    P = [(math.cos(2*math.pi*a), math.sin(2*math.pi*a)) for a in pos]
    for k in range(6):
        mk = pos[k] + t[k] / 2
        M = (math.cos(2*math.pi*mk), math.sin(2*math.pi*mk))
        tk = lambda j: t[j % 6]
        F1 = vs(tk(k)/2) * vs(tk(k)/2 + tk(k+1) + tk(k+2))
        F2 = vs(tk(k)/2) * vs(tk(k)/2 + tk(k-1) + tk(k-2))
        F3 = vs(tk(k)/2 + tk(k-1)) * vs(tk(k)/2 + tk(k+1))
        d1 = dist_line(M, P[k], P[(k+3) % 6]); d2 = dist_line(M, P[(k+1) % 6], P[(k-2) % 6])
        d3 = dist_line(M, P[(k+2) % 6], P[(k-1) % 6])
        err = max(err, abs(d1 - 2*F1), abs(d2 - 2*F2), abs(d3 - 2*F3))
print("FLOAT: max |dist - 2F| =", err)

# limit lines through b: covering radius (FLOAT grid)
b = (1.0, 0.0)
def dl(X, phi):
    return abs((X[0]-b[0])*(-math.sin(phi)) + (X[1]-b[1])*math.cos(phi))
mx = 0
for i in range(401):
    for j in range(401):
        X = (-1 + 2*i/400, -1 + 2*j/400)
        if X[0]**2 + X[1]**2 <= 1:
            mx = max(mx, min(dl(X, 0), dl(X, math.pi/6), dl(X, -math.pi/6)))
print("FLOAT: grid max-min distance to three limit lines =", mx)
