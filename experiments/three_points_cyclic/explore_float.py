# FLOATING POINT exploration (not part of any proof).
# 1. Checks the reformulation: (V)-data (tau, alpha)  <->  six cyclically ordered points z_1..z_6
#    (chords Z_jZ_{j+3}), and "some T_k passes" <-> "some X on the circle has |XZ_j||XZ_{j+3}| >= 1".
# 2. Tests candidate selection rules for the good point X.
import math, random, sys
P = math.pi
EPS = 1e-9

def R(t):  # paper's R, defined for t >= -pi/6
    return math.acos(max(-1.0, min(1.0, 0.5 - math.sin(t))))

def passes_paper(tau3, al3, tol=EPS):
    """some T_k passes, conditions (A),(B),(C) as in the paper (float)."""
    tau = [tau3[0], tau3[1], tau3[2], -tau3[0], -tau3[1], -tau3[2]]
    al = [al3[i % 3] for i in range(6)]
    best = -9
    for k in range(6):
        km, kp = (k - 1) % 6, (k + 1) % 6
        if min(tau[km], tau[k], tau[kp]) < -P / 6 - tol:
            continue
        Rm, Rk, Rp = R(tau[km]), R(tau[k]), R(tau[kp])
        sA = Rm + Rk - al[km]
        sB = Rk + Rp - al[k]
        sC = Rm + Rp - al[km] - al[k]
        best = max(best, min(sA, sB, sC))
    return best

def random_V_data(rng):
    """random (tau, alpha) satisfying (V), alpha>0, sum alpha = pi (rejection)."""
    while True:
        tau = [rng.uniform(-P / 2, P / 2) for _ in range(3)]
        w = [rng.expovariate(1) for _ in range(3)]
        s = sum(w)
        al = [P * x / s for x in w]
        d = [abs(tau[1] - tau[0]), abs(tau[2] - tau[1]), abs(-tau[0] - tau[2])]
        if all(al[i] >= d[i] for i in range(3)):
            return tau, al

def to_z(tau, al):
    """six endpoints: z_j = psi_j - p_j, z_{j+3} = psi_j + p_j, p_j = pi/2 + tau_j."""
    psi = [0.0, al[0], al[0] + al[1]]
    p = [P / 2 + t for t in tau]
    z = [psi[j] - p[j] for j in range(3)] + [psi[j] + p[j] for j in range(3)]
    return z

def f_all(x, z):
    return [4 * abs(math.sin((x - z[j]) / 2) * math.sin((x - z[j + 3]) / 2)) for j in range(3)]

def best_X(z, n=4000):
    """max over x of min_j f_j(x): grid + golden refinement (float)."""
    best, bx = -1, 0
    for i in range(n):
        x = 2 * P * i / n
        m = min(f_all(x, z))
        if m > best:
            best, bx = m, x
    h = 2 * P / n
    for _ in range(60):  # local refinement
        for x in (bx - h, bx + h):
            m = min(f_all(x, z))
            if m > best:
                best, bx = m, x
        h *= 0.7
    return best, bx

if __name__ == "__main__":
    rng = random.Random(1)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    worst_agree = 0
    ordered_ok = 0
    minbest = 9
    for it in range(N):
        tau, al = random_V_data(rng)
        z = to_z(tau, al)
        # cyclic order check: z_1<=z_2<=...<=z_6<=z_1+2pi
        zz = z + [z[0] + 2 * P]
        if all(zz[i] <= zz[i + 1] + 1e-12 for i in range(6)):
            ordered_ok += 1
        mp = passes_paper(tau, al)
        mb, _ = best_X(z, 1500)
        minbest = min(minbest, mb)
        if (mp >= -1e-7) != (mb >= 1 - 1e-6):
            worst_agree += 1
            print("disagree", tau, al, mp, mb)
    print("FLOAT: samples", N, "cyclically ordered", ordered_ok, "disagreements", worst_agree,
          "min over samples of max_x min_j f_j =", minbest)
