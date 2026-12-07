# FLOATING POINT exploration of selection rules for the six-point problem:
# z_1<=...<=z_6<=z_1+2pi (gaps d_i = z_{i+1}-z_i >= 0, sum 2pi); want x with
# f_j(x) = 4|sin((x-z_j)/2) sin((x-z_{j+3})/2)| >= 1 for j=1,2,3.
import math, random, sys
P = math.pi

def zs(d):
    z = [0.0]
    for i in range(5):
        z.append(z[-1] + d[i])
    return z

def fmin(x, z):
    return min(4 * abs(math.sin((x - z[j]) / 2) * math.sin((x - z[j + 3]) / 2)) for j in range(3))

def gap_mid(d, i):
    z = zs(d)
    return z[i] + d[i] / 2  # gap i between z_i and z_{i+1} (0-based)

def sample_d(rng):
    t = rng.random()
    if t < 0.3:
        w = [rng.expovariate(1) for _ in range(6)]
    elif t < 0.6:  # some zero gaps
        w = [rng.expovariate(1) if rng.random() < 0.6 else 0.0 for _ in range(6)]
        if sum(w) == 0:
            w[0] = 1
    else:  # near equality cases
        base = rng.choice([[1, 1, 1, 1, 1, 1], [0, 2, 0, 2, 0, 2], [0, 0, 2, 1, 1, 2],
                           [0, 1.5, 0, 1.5, 0, 1.5], [2, 0, 1, 2, 1, 0]])
        sh = rng.randrange(6)
        base = base[sh:] + base[:sh]
        eps = 10 ** rng.uniform(-6, -0.5)
        w = [max(0.0, b + eps * rng.uniform(-1, 1)) for b in base]
    s = sum(w)
    return [2 * P * x / s for x in w]

def best(z, n=2000):
    b = -1
    for k in range(n):
        b = max(b, fmin(2 * P * k / n, z))
    return b

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    worst = {}
    examples = {}
    for it in range(N):
        d = sample_d(rng)
        z = zs(d)
        mids = [fmin(gap_mid(d, i), z) for i in range(6)]
        rules = {
            "max_i fmin(mid gap i)": max(mids),
            "mid of largest gap": mids[max(range(6), key=lambda i: d[i])],
            # largest d_i + (d_{i-1}+d_{i+1})/2 ... heuristic scores
            "mid of gap max d_i - d_{i+3}": mids[max(range(6), key=lambda i: d[i] - d[(i + 3) % 6])],
            "mid of gap max 2d_i+d_{i-1}+d_{i+1}": mids[max(range(6), key=lambda i: 2 * d[i] + d[i - 1] + d[(i + 1) % 6])],
            "mid of gap max d_i+d_{i-1}+d_{i+1}-d_{i+3}": mids[max(range(6), key=lambda i: d[i] + d[i - 1] + d[(i + 1) % 6] - d[(i + 3) % 6])],
            "mid of gap max 2d_i - d_{i+2}-d_{i+4}": mids[max(range(6), key=lambda i: 2 * d[i] - d[(i + 2) % 6] - d[(i + 4) % 6])],
        }
        for k, v in rules.items():
            if v < worst.get(k, 9):
                worst[k] = v
                examples[k] = d
    print("FLOAT, N =", N)
    for k in worst:
        print(f"{k:45s} worst={worst[k]:.6f}  d/pi={[round(x / P, 4) for x in examples[k]]}")
