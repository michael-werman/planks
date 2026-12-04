#!/usr/bin/env python3
"""FLOATING POINT. Checks for the concyclic bound (NOTES.md, Proposition B):
for P on a circle C (centre o, radius R) with C inside the unit disc and largest angular gap gamma,
    rho(P) >= 2 R sin^2(gamma/4).
(1) random concyclic sets: report min of rho / (2R sin^2(gamma/4)) (must be >= 1);
(2) regular n-gons inscribed in the unit circle: rho vs 1 - cos(pi/n) = 2 sin^2(pi/(2n)) (equality?).
Uses ../planar_study/rho_fast.py. Usage: python3 concyclic.py [trials]"""
import sys, math, numpy as np
sys.path.insert(0, '../planar_study'); import rho_fast

def main(trials):
    rng = np.random.default_rng(7); worst = 9.0
    for t in range(trials):
        n = int(rng.integers(3, 10)); R = rng.uniform(0.05, 1.0)
        o = rng.normal(size=2); o *= rng.uniform(0, 1 - R) / np.hypot(*o)
        ang = np.sort(rng.uniform(0, 2 * math.pi, n))
        P = o + R * np.stack([np.cos(ang), np.sin(ang)], 1)
        gaps = np.diff(np.concatenate([ang, [ang[0] + 2 * math.pi]])); g = gaps.max()
        ratio = rho_fast.rho(P) / (2 * R * math.sin(g / 4) ** 2); worst = min(worst, ratio)
    print(f"(1) {trials} random concyclic sets: min rho/(2R sin^2(gamma/4)) = {worst:.6f}")
    for n in range(3, 13):
        P = np.array([(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)])
        r = rho_fast.rho(P); b = 1 - math.cos(math.pi / n)
        print(f"(2) inscribed regular {n}-gon: rho = {r:.7f}, 1-cos(pi/n) = {b:.7f}, n^2 rho = {n*n*r:.4f}")

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
