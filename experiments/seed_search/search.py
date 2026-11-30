"""Heuristic search (not exhaustive) for restricted 2-bases of Z_N: k-subsets A of Z_N such that every residue is a sum
a+b of two DISTINCT elements of A.  Such a seed with N/k^2 > 7/18 would improve sigma_2 (Paper I, Prop. B-blowup(b)).
Method: simulated annealing on the number of uncovered residues; moves replace one element of A by one outside A;
0 is kept in A (translation invariance: if A works, so does A - a for any a in A).
Every reported hit is re-checked from scratch with exact integer arithmetic.
Usage: python3 search.py k N seconds [seed]      (prints one line per hit, or 'none')
"""
import sys, random, time, math

def uncovered_count(cnt):
    return sum(1 for c in cnt if c == 0)

def check(A, N):
    S = {(a + b) % N for i, a in enumerate(A) for b in A[i + 1:]}
    return len(A) == len(set(A)) and S == set(range(N))

def run(k, N, seconds, seed):
    rng = random.Random(seed)
    t_end = time.time() + seconds
    hits = []
    while time.time() < t_end:
        A = [0] + rng.sample(range(1, N), k - 1)
        inA = [False] * N
        for a in A: inA[a] = True
        cnt = [0] * N
        for i in range(k):
            for j in range(i + 1, k):
                cnt[(A[i] + A[j]) % N] += 1
        unc = uncovered_count(cnt)
        T = 2.0
        steps = 0
        while unc > 0 and time.time() < t_end and steps < 400000:
            steps += 1
            i = rng.randrange(1, k)                    # never remove 0
            a = A[i]
            b = rng.randrange(1, N)
            if inA[b]:
                continue
            # delta: remove a, add b
            d = 0
            for x in A:
                if x == a: continue
                r = (a + x) % N
                cnt[r] -= 1
                if cnt[r] == 0: d += 1
            for x in A:
                if x == a: continue
                r = (b + x) % N
                if cnt[r] == 0: d -= 1
                cnt[r] += 1
            if d <= 0 or rng.random() < math.exp(-d / T):
                A[i] = b; inA[a] = False; inA[b] = True; unc += d
            else:                                      # undo
                for x in A:
                    if x == a: continue
                    cnt[(b + x) % N] -= 1
                    cnt[(a + x) % N] += 1
            T = max(0.05, T * 0.99997)
        if unc == 0:
            B = sorted(A)
            assert check(B, N)
            hits.append(B)
            print(f"HIT k={k} N={N} ratio={N/k**2:.4f} A={B}", flush=True)
            return hits
    return hits

if __name__ == "__main__":
    k, N, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    h = run(k, N, secs, seed)
    if not h:
        print(f"none k={k} N={N} in {secs:.0f}s (seed {seed})", flush=True)
