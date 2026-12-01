/* Heuristic search (simulated annealing) for seeds: n distinct residues of Z_N whose sums of d distinct elements
   cover Z_N.  Energy = number of uncovered residues.  Output: "FOUND d n N : s_1 ... s_n" or "FAIL d n N best=E".
   Exploration only; every reported seed is re-checked exactly by verify.py.
   Usage: ./anneal d n N iters restarts seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int d, n, N;
static int S[64], inS[1 << 16];
static int *cnt;
static int tsum[1 << 20], nt;
static unsigned long long rng_s;
static inline unsigned long long rnd(void) { rng_s ^= rng_s << 13; rng_s ^= rng_s >> 7; rng_s ^= rng_s << 17; return rng_s; }
static inline double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
/* all sums of k-subsets of S minus index skip, starting at index i */
static void sums_rec(int i, int k, int skip, int acc) {
  if (k == 0) { tsum[nt++] = acc; return; }
  for (int j = i; j <= n - 1; j++) { if (j == skip) continue; if (n - j < k) break; sums_rec(j + 1, k - 1, skip, (acc + S[j]) % N); }
}
static int full_count(void) {
  memset(cnt, 0, sizeof(int) * N); nt = 0; sums_rec(0, d, -1, 0);
  for (int i = 0; i < nt; i++) cnt[tsum[i]]++;
  int E = 0; for (int r = 0; r < N; r++) E += (cnt[r] == 0); return E;
}
int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage\n"); return 2; }
  d = atoi(argv[1]); n = atoi(argv[2]); N = atoi(argv[3]);
  long long iters = atoll(argv[4]); int restarts = atoi(argv[5]); rng_s = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[6]) * 2654435761ULL;
  cnt = calloc(N, sizeof(int));
  int bestE = N;
  for (int rs = 0; rs < restarts; rs++) {
    memset(inS, 0, sizeof(int) * N);
    for (int i = 0; i < n; i++) { int y; do y = rnd() % N; while (inS[y]); S[i] = y; inS[y] = 1; }
    int E = full_count();
    double T0 = 1.5, T1 = 0.02;
    for (long long it = 0; it < iters && E > 0; it++) {
      double T = T0 * pow(T1 / T0, (double)it / iters);
      int xi = rnd() % n, x = S[xi], y; do y = rnd() % N; while (inS[y]);
      nt = 0; sums_rec(0, d - 1, xi, 0);
      int dE = 0;
      for (int i = 0; i < nt; i++) { int r = tsum[i] + x; if (r >= N) r -= N; if (--cnt[r] == 0) dE++; }
      for (int i = 0; i < nt; i++) { int r = tsum[i] + y; if (r >= N) r -= N; if (cnt[r]++ == 0) dE--; }
      if (dE <= 0 || urand() < exp(-dE / T)) { S[xi] = y; inS[x] = 0; inS[y] = 1; E += dE; }
      else {
        for (int i = 0; i < nt; i++) { int r = tsum[i] + y; if (r >= N) r -= N; cnt[r]--; }
        for (int i = 0; i < nt; i++) { int r = tsum[i] + x; if (r >= N) r -= N; cnt[r]++; }
      }
    }
    if (E < bestE) bestE = E;
    if (E == 0) {
      printf("FOUND %d %d %d :", d, n, N); for (int i = 0; i < n; i++) printf(" %d", S[i]); printf("\n"); return 0;
    }
  }
  printf("FAIL %d %d %d best=%d\n", d, n, N, bestE); return 1;
}
