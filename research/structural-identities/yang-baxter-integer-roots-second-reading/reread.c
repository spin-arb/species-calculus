/* Second reading of library/laws/yang-baxter-integer-roots.md.
 * Written without reading the author's census.c or witness.py.
 * Enumerates every involutive braided beta on A x A, |A| <= 5, and checks
 * the record's statements per solution.  Build: cc -O2 -o reread reread.c
 * Run: ./reread [mutation]   mutation 0 = none, 1 = sigma composed in the
 * opposite order in J, 2 = braid check disabled at a = 3, 3 = perturbed p_3.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXA 5
static int a, NP;
static int b[MAXA * MAXA]; /* beta on pair index x*a+y; -1 = undefined */
static int mutation = 0;
static long long nodes = 0, nsol = 0;

#define P(x, y) ((x) * a + (y))
#define F1(p) ((p) / a)
#define F2(p) ((p) % a)
static inline int sig(int x, int y) { return F1(b[P(x, y)]); } /* sigma_x(y) */
static inline int tau(int y, int x) { return F2(b[P(x, y)]); } /* tau_y(x) */

/* braid on (x,y,z) with possibly undefined entries: return 0 if violated */
static int braid_ok(int x, int y, int z) {
    int p, q, r, s;
    /* LHS: beta x 1, 1 x beta, beta x 1 */
    p = b[P(x, y)]; if (p < 0) return 1;
    int l1 = F1(p), l2 = F2(p), l3 = z;
    q = b[P(l2, l3)]; if (q < 0) return 1;
    l2 = F1(q); l3 = F2(q);
    r = b[P(l1, l2)]; if (r < 0) return 1;
    l1 = F1(r); l2 = F2(r);
    /* RHS: 1 x beta, beta x 1, 1 x beta */
    int r1 = x, r2, r3;
    s = b[P(y, z)]; if (s < 0) return 1;
    r2 = F1(s); r3 = F2(s);
    s = b[P(r1, r2)]; if (s < 0) return 1;
    r1 = F1(s); r2 = F2(s);
    s = b[P(r2, r3)]; if (s < 0) return 1;
    r2 = F1(s); r3 = F2(s);
    return l1 == r1 && l2 == r2 && l3 == r3;
}
static int all_braid_ok(void) {
    if (mutation == 2 && a == 3) return 1;
    for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) for (int z = 0; z < a; z++)
        if (!braid_ok(x, y, z)) return 0;
    return 1;
}

/* ---------- checks ---------- */
#define NCHK 40
static const char *cname[NCHK] = {
    "T1 J equivariant n<=4", "C2 sigma fibre symmetric", "C2 tau fibre symmetric",
    "C2 reversed solution involutive+braided", "C2 fixed words have J const = w1 (n<=5)",
    "C2 parity d+ = |sigma_x^-1(x)| mod 2", "C2 N+(x) in sigma_x^-1(x)",
    "L3 (A)", "L3 (B)", "L4 tau_z(q)=tau_w(q) on tau_x(A)", "L4 conclusion",
    "L4 mirror", "D1 d+>=1 and d->=1", "D2 d+=d-", "C1 d+ const along arcs",
    "D3 c | N_c", "F sigma_x(z)=x <=> arc <=> tau_z(x)=z", "H fixed <=> J const (n<=5)",
    "INT p1..p8 integer-root power sums", "T5 conclusion where C1", "HYP x in tau_x(A)",
    "O3 |(s_x s_y)^-1(x)| = |s_x^-1(x)| on arcs", "OF |J^-1(x^n)| = |s_x^-1(x)|^(n-1), n<=5",
    "row sums of Phi = a", "J(id)=const w1 shape" };
static long long fails[NCHK], tests[NCHK];
#define CHECK(k, cond) do { tests[k]++; if (!(cond)) fails[k]++; } while (0)

static int pw[8];
static void J(const int *w, int n, int *out) {
    for (int k = 0; k < n; k++) {
        int c = w[k];
        if (mutation == 1) { for (int j = 0; j < k; j++) c = sig(w[j], c); }
        else { for (int j = k - 1; j >= 0; j--) c = sig(w[j], c); }
        out[k] = c;
    }
}
static int arc(int x, int y) { return b[P(x, y)] == P(x, y); }
static void decode(long long idx, int n, int *w) { for (int k = n - 1; k >= 0; k--) { w[k] = idx % a; idx /= a; } }

/* root multiset counts at a=5, keyed by sorted roots string */
static char keys[64][32]; static long long keycnt[64]; static int nkeys = 0;
static void tally(const char *k) {
    for (int i = 0; i < nkeys; i++) if (!strcmp(keys[i], k)) { keycnt[i]++; return; }
    strcpy(keys[nkeys], k); keycnt[nkeys++] = 1;
}
static long long count_by_digraph4 = 0;

static void check_solution(void) {
    int n, w[8], v[8], Jw[8], Jv[8];
    pw[0] = 1; for (int i = 1; i < 8; i++) pw[i] = pw[i - 1] * a;
    /* T1 equivariance */
    for (n = 2; n <= 4; n++) for (long long i = 0; i < pw[n]; i++) {
        decode(i, n, w); J(w, n, Jw);
        for (int j = 0; j + 1 < n; j++) {
            memcpy(v, w, sizeof v); int q = b[P(w[j], w[j + 1])];
            v[j] = F1(q); v[j + 1] = F2(q); J(v, n, Jv);
            int ok = 1;
            for (int k = 0; k < n; k++) { int kk = k == j ? j + 1 : k == j + 1 ? j : k; if (Jv[k] != Jw[kk]) ok = 0; }
            CHECK(0, ok);
        }
    }
    /* fibres */
    int S[MAXA][MAXA] = {{0}}, T[MAXA][MAXA] = {{0}};
    for (int x = 0; x < a; x++) for (int z = 0; z < a; z++) { S[x][sig(x, z)]++; T[x][tau(x, z)]++; }
    for (int x = 0; x < a; x++) { int rs = 0; for (int y = 0; y < a; y++) { CHECK(1, S[x][y] == S[y][x]); CHECK(2, T[x][y] == T[y][x]); rs += S[x][y]; } CHECK(23, rs == a); }
    /* reversal */
    { int ok = 1; int bo[MAXA * MAXA], save[MAXA * MAXA];
      for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) { int q = b[P(y, x)]; bo[P(x, y)] = P(F2(q), F1(q)); }
      for (int p = 0; p < NP; p++) if (bo[bo[p]] != p) ok = 0;
      memcpy(save, b, sizeof save); memcpy(b, bo, sizeof bo);
      int m = mutation; mutation = 0; if (!all_braid_ok()) ok = 0; mutation = m;
      memcpy(b, save, sizeof save); CHECK(3, ok); }
    /* degrees */
    int dp[MAXA] = {0}, dm[MAXA] = {0}, sx[MAXA] = {0};
    for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) if (arc(x, y)) { dp[x]++; dm[y]++; }
    for (int x = 0; x < a; x++) sx[x] = S[x][x];
    for (int x = 0; x < a; x++) {
        CHECK(5, (dp[x] - sx[x]) % 2 == 0);
        int ok = 1; for (int z = 0; z < a; z++) if (arc(x, z) && sig(x, z) != x) ok = 0; CHECK(6, ok);
        CHECK(12, dp[x] >= 1 && dm[x] >= 1); CHECK(13, dp[x] == dm[x]);
        int inimg = 0; for (int t = 0; t < a; t++) if (tau(x, t) == x) inimg = 1; CHECK(20, inimg);
        if (inimg) { ok = 1; for (int z = 0; z < a; z++) if ((sig(x, z) == x) != arc(x, z)) ok = 0; CHECK(10, ok); }
        int inimg2 = 0; for (int t = 0; t < a; t++) if (sig(x, t) == x) inimg2 = 1;
        if (inimg2) { ok = 1; for (int z = 0; z < a; z++) if ((tau(x, z) == x) != arc(z, x)) ok = 0; CHECK(11, ok); }
        for (int z = 0; z < a; z++) if (sig(x, z) == x) {
            int ww = tau(z, x);
            for (int t = 0; t < a; t++) { int q = tau(x, t); CHECK(9, tau(z, q) == tau(ww, q)); }
        }
    }
    /* Lemma 3 */
    for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) for (int z = 0; z < a; z++) {
        if (arc(y, z)) { int q = b[P(x, y)], u = F1(q), vv = F2(q); CHECK(7, arc(u, sig(vv, z))); }
        if (arc(x, y)) { int q = b[P(y, z)], u = F1(q), vv = F2(q); CHECK(8, arc(tau(u, x), vv)); }
    }
    /* C1, F */
    int c1 = 1;
    for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) if (arc(x, y) && dp[x] != dp[y]) c1 = 0;
    CHECK(14, c1);
    { int ok = 1; for (int x = 0; x < a; x++) for (int z = 0; z < a; z++) {
        int A1 = sig(x, z) == x, A2 = arc(x, z), A3 = tau(z, x) == z; if (A1 != A2 || A2 != A3) ok = 0; } CHECK(16, ok); }
    int N[MAXA + 1] = {0}; for (int x = 0; x < a; x++) N[dp[x]]++;
    for (int c = 1; c <= a; c++) CHECK(15, N[c] % c == 0);
    /* walks p_n via degrees of words */
    long long p[10] = {0};
    { long long cnt[MAXA], nc[MAXA]; for (int x = 0; x < a; x++) cnt[x] = 1;
      for (n = 1; n <= 8; n++) { long long s = 0; for (int x = 0; x < a; x++) s += cnt[x]; p[n] = s;
        for (int y = 0; y < a; y++) { nc[y] = 0; for (int x = 0; x < a; x++) if (arc(x, y)) nc[y] += cnt[x]; }
        memcpy(cnt, nc, sizeof cnt); } }
    if (mutation == 3) p[3] += 1;
    /* INT: find multiset of positive integer roots with sum p1 matching p1..p8 via Newton on power sums */
    { /* the multiset is determined by p1..pa via Newton; we search multiplicities m_c, c=1..a */
      int found = 0; int m[MAXA + 1]; char key[32] = "";
      /* brute force multiplicities with sum c*m_c... power sums: sum m_c c^n */
      int lim[MAXA + 1]; for (int c = 1; c <= a; c++) lim[c] = a / c;
      int idx[MAXA + 1] = {0};
      while (1) {
          long long ok = 1;
          for (n = 1; n <= 8 && ok; n++) { long long s = 0, cn; for (int c = 1; c <= a; c++) { cn = 1; for (int e = 0; e < n; e++) cn *= c; s += idx[c] * cn; } if (s != p[n]) ok = 0; }
          if (ok) { found++; for (int c = 1; c <= a; c++) m[c] = idx[c]; }
          int c = 1; while (c <= a && idx[c] == lim[c]) { idx[c] = 0; c++; } if (c > a) break; idx[c]++;
      }
      CHECK(18, found == 1);
      if (found == 1 && a == 5) { char *k = key; for (int c = a; c >= 1; c--) for (int e = 0; e < m[c]; e++) k += sprintf(k, "%d,", c); tally(key); }
      if (c1) { int ok = N[0] == 0 && found == 1; if (ok) for (int c = 1; c <= a; c++) if (m[c] * c != N[c]) ok = 0; CHECK(19, ok); }
    }
    /* fixed words, H, OF */
    for (n = 1; n <= 5; n++) { long long fib[MAXA] = {0};
      for (long long i = 0; i < pw[n]; i++) {
        decode(i, n, w); J(w, n, Jw);
        int fixed = 1; for (int j = 0; j + 1 < n; j++) if (!arc(w[j], w[j + 1])) fixed = 0;
        int cst = 1; for (int k = 0; k < n; k++) if (Jw[k] != Jw[0]) cst = 0;
        if (fixed) CHECK(4, cst && Jw[0] == w[0]);
        CHECK(17, fixed == cst);
        if (cst) fib[Jw[0]]++;
      }
      for (int x = 0; x < a; x++) { long long e = 1; for (int k = 1; k < n; k++) e *= sx[x]; CHECK(22, fib[x] == e); } }
    /* O3 */
    for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) if (arc(x, y)) {
        int c = 0; for (int z = 0; z < a; z++) if (sig(x, sig(y, z)) == x) c++; CHECK(21, c == sx[x]); }
    /* the 2-regular digraph at a = 4 */
    if (a == 4) { static const int D[4][4] = {{1,1,0,0},{1,0,0,1},{0,0,1,1},{0,1,1,0}};
      int same = 1; for (int x = 0; x < 4; x++) for (int y = 0; y < 4; y++) if (arc(x, y) != D[x][y]) same = 0;
      if (same) count_by_digraph4++; }
}

static void search(int p) {
    nodes++;
    while (p < NP && b[p] >= 0) p++;
    if (p == NP) { nsol++; check_solution(); return; }
    for (int q = p; q < NP; q++) if (b[q] < 0) {
        b[p] = q; b[q] = p;
        if (all_braid_ok()) search(p + 1);
        b[p] = -1; b[q] = -1;
    }
}

/* examples: id, flip, (tau y, tau x); and |A|=2 remark */
static int is_solution(void) {
    for (int p = 0; p < NP; p++) if (b[b[p]] != p) return 0;
    int m = mutation; mutation = 0; int ok = all_braid_ok(); mutation = m; return ok;
}
static int J_equivariant(int nmax) {
    int w[8], v[8], Jw[8], Jv[8];
    for (int n = 2; n <= nmax; n++) { long long pn = 1; for (int k = 0; k < n; k++) pn *= a;
      for (long long i = 0; i < pn; i++) { decode(i, n, w); J(w, n, Jw);
        for (int j = 0; j + 1 < n; j++) { memcpy(v, w, sizeof v); int q = b[P(w[j], w[j + 1])]; v[j] = F1(q); v[j + 1] = F2(q); J(v, n, Jv);
          for (int k = 0; k < n; k++) { int kk = k == j ? j + 1 : k == j + 1 ? j : k; if (Jv[k] != Jw[kk]) return 0; } } } }
    return 1;
}

int main(int argc, char **argv) {
    int maxa = MAXA;
    if (argc > 1) mutation = atoi(argv[1]);
    if (argc > 2) maxa = atoi(argv[2]);
    for (a = 1; a <= maxa; a++) {
        NP = a * a; for (int p = 0; p < NP; p++) b[p] = -1;
        memset(fails, 0, sizeof fails); memset(tests, 0, sizeof tests);
        nodes = 0; nsol = 0; nkeys = 0; count_by_digraph4 = 0;
        search(0);
        printf("a=%d solutions=%lld nodes=%lld\n", a, nsol, nodes);
        for (int k = 0; k < NCHK; k++) if (tests[k]) printf("  %-45s tests=%lld fails=%lld\n", cname[k], tests[k], fails[k]);
        if (a == 5) for (int i = 0; i < nkeys; i++) printf("  roots {%s} %lld\n", keys[i], keycnt[i]);
        if (a == 4) printf("  solutions with D = 0->{0,1},1->{0,3},2->{2,3},3->{1,2}: %lld\n", count_by_digraph4);
        /* examples */
        int ex_ok = 1;
        for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) b[P(x, y)] = P(x, y);
        ex_ok &= is_solution();
        for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) b[P(x, y)] = P(y, x);
        ex_ok &= is_solution();
        /* every involution tau of A */
        int t[MAXA], ninv = 0, nok = 0;
        long long lim = 1; for (int k = 0; k < a; k++) lim *= a;
        for (long long i = 0; i < lim; i++) { decode(i, a, t); int inv = 1; for (int x = 0; x < a; x++) if (t[t[x]] != x) inv = 0; if (!inv) continue;
          ninv++; for (int x = 0; x < a; x++) for (int y = 0; y < a; y++) b[P(x, y)] = P(t[y], t[x]);
          int ok = is_solution(); int c1 = 1; for (int x = 0; x < a; x++) { int d = 0; for (int y = 0; y < a; y++) if (b[P(x, y)] == P(x, y)) d++; if (d != 1) c1 = 0; }
          if (ok && c1) nok++; }
        printf("  examples: id and flip solutions=%d; (tau y,tau x) solution with d+=1 for %d of %d involutions tau\n", ex_ok, nok, ninv);
    }
    /* |A| = 2 remark: involutions of A x A, braided or not, J-equivariant n<=4 */
    a = 2; NP = 4; { int nb = 0, ne = 0, neb = 0; int perm[4];
      for (int i = 0; i < 256; i++) { int x = i; for (int k = 0; k < 4; k++) { perm[k] = x % 4; x /= 4; }
        int inv = 1; for (int k = 0; k < 4; k++) if (perm[perm[k]] != k) inv = 0; if (!inv) continue;
        memcpy(b, perm, sizeof perm); int br = is_solution(); int eq = J_equivariant(4);
        nb += br; ne += eq; if (eq && !br) neb++; }
      printf("a=2 involutions: braided %d, J-equivariant(n<=4) %d, equivariant but not braided %d\n", nb, ne, neb); }
    return 0;
}
