/* EXACT (integer brute force).  mode 0: p_2(n) = largest N such that some n-subset of Z_N (WLOG containing 0)
   has its sums of two distinct elements covering Z_N.
   mode 1: c(m) = largest even N such that some m-subset B of Z_N (WLOG 0 in B) has
   {b_i+b_j+N/2 : i<j} u {2 b_k} = Z_N and no b_i - b_j = N/2  ("circle plus centre", n = m+1 points).
   Scans N downward from the trivial bound; prints the first N that works with an example.
   Usage: ./bases mode size   (size = n for mode 0, m for mode 1)
   Build: gcc -O2 -o bases bases.c */
#include <stdio.h>
#include <stdlib.h>
static int N, k, mode, B[64], found;
static int cnt[256];
static int covered;
static void add(int s, int d) { s %= N; if (d > 0) { if (cnt[s]++ == 0) covered++; } else { if (--cnt[s] == 0) covered--; } }
static void put(int idx, int b, int d) {
  int h = N / 2;
  for (int i = 0; i < idx; i++) add(B[i] + b + (mode ? h : 0), d);
  if (mode) add(2 * b, d);
}
static int maxnew(int idx) { /* upper bound on new labels from remaining elements */
  int r = k - idx, tot = 0;
  for (int j = 0; j < r; j++) tot += idx + j + (mode ? 1 : 0);
  return tot;
}
static void rec(int idx, int start) {
  if (found) return;
  if (idx == k) { if (covered == N) found = 1; return; }
  if (covered + maxnew(idx) < N) return;
  for (int b = start; b < N && !found; b++) {
    if (mode) { int bad = 0; for (int i = 0; i < idx; i++) if ((b - B[i] + N) % N == N / 2) bad = 1; if (bad) continue; }
    B[idx] = b; put(idx, b, 1); rec(idx + 1, b + 1); if (!found) put(idx, b, -1);
  }
}
int main(int argc, char **argv) {
  mode = atoi(argv[1]); k = atoi(argv[2]);
  int top = mode ? (k * (k + 1) / 2) : (k * (k - 1) / 2);
  for (N = top; N >= 2; N--) {
    if (mode && N % 2) continue;
    for (int i = 0; i < 256; i++) cnt[i] = 0;
    covered = 0; found = 0;
    B[0] = 0; put(0, 0, 1);
    rec(1, 1);
    if (found) {
      printf("mode %d size %d: largest N = %d, set =", mode, k, N);
      for (int i = 0; i < k; i++) printf(" %d", B[i]);
      printf("\n"); fflush(stdout); return 0;
    }
  }
  printf("mode %d size %d: none\n", mode, k); return 0;
}
