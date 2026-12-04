/* Simulated annealing search for restricted modular 2-bases: A subset of Z_N, |A| = m, with
   {a + a' mod N : a != a' in A} = Z_N.  For points on a circle (circle model of NOTES.md) this is exactly "the m
   points span N exactly equally spaced directions pi j / N" (up to rotation), i.e. budget N / m^2.
   Usage: basis_sa m N iters seed  -> prints a basis if found (exit 0) or the best uncovered count (exit 1).
   Exact integer arithmetic; the search is heuristic (failure to find proves nothing). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static unsigned long long rs;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

int main(int argc, char **argv) {
    int m = atoi(argv[1]), N = atoi(argv[2]);
    long iters = atol(argv[3]);
    rs = 88172645463325252ULL ^ (unsigned long long)atol(argv[4]) * 2654435761ULL;
    int *A = malloc(m * sizeof(int)), *cnt = calloc(N, sizeof(int)), *in = calloc(N, sizeof(int));
    for (int i = 0; i < m; i++) { int a; do a = rnd() % N; while (in[a]); in[a] = 1; A[i] = a; }
    for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) cnt[(A[i] + A[j]) % N]++;
    int unc = 0; for (int s = 0; s < N; s++) unc += cnt[s] == 0;
    int best = unc;
    double T0 = 2.0, T1 = 0.05;
    for (long it = 0; it < iters && unc > 0; it++) {
        double T = T0 * pow(T1 / T0, (double)it / iters);
        int i = rnd() % m, b; do b = rnd() % N; while (in[b]);
        int a = A[i], d = 0;
        for (int j = 0; j < m; j++) if (j != i) { int s = (a + A[j]) % N; if (--cnt[s] == 0) d++; }
        for (int j = 0; j < m; j++) if (j != i) { int s = (b + A[j]) % N; if (cnt[s]++ == 0) d--; }
        if (d <= 0 || urand() < exp(-d / T)) { A[i] = b; in[a] = 0; in[b] = 1; unc += d; if (unc < best) best = unc; }
        else {
            for (int j = 0; j < m; j++) if (j != i) { int s = (b + A[j]) % N; cnt[s]--; }
            for (int j = 0; j < m; j++) if (j != i) { int s = (a + A[j]) % N; cnt[s]++; }
        }
    }
    if (unc == 0) {
        /* verify from scratch */
        memset(cnt, 0, N * sizeof(int));
        for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) cnt[(A[i] + A[j]) % N]++;
        for (int s = 0; s < N; s++) if (!cnt[s]) { printf("VERIFY FAILED\n"); return 2; }
        printf("FOUND m=%d N=%d N/m^2=%.4f A=", m, N, (double)N / m / m);
        for (int i = 0; i < m; i++) printf("%d%c", A[i], i + 1 < m ? ',' : '\n');
        return 0;
    }
    printf("NOTFOUND m=%d N=%d best_uncovered=%d\n", m, N, best);
    return 1;
}
