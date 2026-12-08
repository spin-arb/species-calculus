"""Second, independent witness for library/laws/weighted-multiplicative-survivors.md.

Written without reading the first witness. Exact arithmetic only (int, Fraction).
Characteristic polynomials by permutation expansion of det(xI - A) over Z[t][x]
(the first witness uses Faddeev-LeVerrier). Run: python3 witness.py
"""
from fractions import Fraction
from itertools import permutations
import random

CHECKS = 0
FAILS = 0


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL", label)


# ---- univariate polynomials in t over Z: dict exponent -> coefficient --------
def padd(*ps):
    r = {}
    for p in ps:
        for e, c in p.items():
            r[e] = r.get(e, 0) + c
    return {e: c for e, c in r.items() if c}


def pscale(p, k):
    return {e: k * c for e, c in p.items() if k * c}


def pmul(p, q):
    r = {}
    for e, c in p.items():
        for f, d in q.items():
            r[e + f] = r.get(e + f, 0) + c * d
    return {e: c for e, c in r.items() if c}


def psub(p, q):
    return padd(p, pscale(q, -1))


def nonneg(p):
    return all(c >= 0 for c in p.values())


def subst_pow(p, m):  # p(t) -> p(t^m)
    return {e * m: c for e, c in p.items()}


def T(*cs):  # T(a0, a1, ...) = a0 + a1 t + ...
    return {i: c for i, c in enumerate(cs) if c}


ZERO, ONE = {}, {0: 1}


def mono(e, c=1):
    return {e: c}


# ---- matrices over Z[t] ------------------------------------------------------
def mmul(A, B):
    n = len(A)
    return [[padd(*[pmul(A[i][k], B[k][j]) for k in range(n)]) for j in range(n)] for i in range(n)]


def trace(A):
    return padd(*[A[i][i] for i in range(len(A))])


def sign(perm):
    s, seen = 1, [False] * len(perm)
    for i in range(len(perm)):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                L += 1
            if L % 2 == 0:
                s = -s
    return s


def charpoly(A):
    """det(xI - A) as a list b[0..n] of t-polynomials, b[k] the coefficient of x^k."""
    n = len(A)
    res = [dict() for _ in range(n + 1)]
    for perm in permutations(range(n)):
        # product over i of (x [i==perm i] - A[i][perm i]) as poly in x with t-poly coefficients
        prod = [ONE]
        for i in range(n):
            j = perm[i]
            factor = [pscale(A[i][j], -1)] + ([ONE] if i == j else [])
            new = [dict() for _ in range(len(prod) + len(factor) - 1)]
            for a, pa in enumerate(prod):
                for b, fb in enumerate(factor):
                    new[a + b] = padd(new[a + b], pmul(pa, fb))
            prod = new
        s = sign(perm)
        for k, c in enumerate(prod):
            res[k] = padd(res[k], pscale(c, s))
    return res


def polyx_mul(P, Q):  # polys in x with t-poly coefficients, lists low->high
    r = [dict() for _ in range(len(P) + len(Q) - 1)]
    for a, pa in enumerate(P):
        for b, qb in enumerate(Q):
            r[a + b] = padd(r[a + b], pmul(pa, qb))
    return r


def polyx_eq(P, Q):
    n = max(len(P), len(Q))
    P = P + [dict()] * (n - len(P))
    Q = Q + [dict()] * (n - len(Q))
    return all(psub(a, b) == {} for a, b in zip(P, Q))


def power_sums(P, K):
    """Newton: P monic in x (list low->high). Returns p[1..K] of its roots."""
    N = len(P) - 1
    b = [P[N - k] for k in range(N + 1)]  # x^N + b1 x^{N-1} + ...
    p = [None]
    for k in range(1, K + 1):
        acc = pscale(b[k], k) if k <= N else {}
        for i in range(1, min(k - 1, N) + 1):
            acc = padd(acc, pmul(b[i], p[k - i]))
        p.append(pscale(acc, -1))
    return p


def PE(c1, c2):  # x^2 - c1 x + c2
    return [c2, pscale(c1, -1), ONE]


def necklace(p, D):
    """a_n with p_n = sum_{c|n} c * a_c(t^{n/c}), computed recursively."""
    a = [None]
    for n in range(1, D + 1):
        rest = p[n]
        for c in range(1, n):
            if n % c == 0:
                rest = psub(rest, pscale(subst_pow(a[c], n // c), c))
        assert all(v % n == 0 for v in rest.values())
        a.append({e: v // n for e, v in rest.items()})
    return a


S1 = (T(1, 2, 1), T(0, 0, 3))          # #1: ((1+t)^2, 3t^2)
S10 = (T(3, 1, 1), T(2, 1, 3))         # #10: (3+t+t^2, 2+t+3t^2)

# ---- §1 Corollary 1.1: the four coefficients ----------------------------------
p1 = power_sums(PE(*S1), 4)
p10 = power_sums(PE(*S10), 4)
check(p1[1] == T(1, 2, 1), "#1 p1")
check(p1[2] == T(1, 4, 0, 4, 1), "#1 p2 = 1 + 4t + 4t^3 + t^4")
check(p1[1].get(1, 0) == 2 and p1[2].get(2, 0) == 0, "#1 support break (1,1) -> (2,2)")
check(p10[2] == T(5, 4, 1, 2, 1), "#10 p2 = 5 + 4t + t^2 + 2t^3 + t^4")
check(p10[4].get(0) == 17 and p10[4].get(1) == 32 and p10[4].get(2, 0) == 0 and p10[4].get(3) == 16,
      "#10 p4 = 17 + 32t + 0t^2 + 16t^3 + ...")
check(p10[2].get(1, 0) == 4, "#10 [t]p2 = 4")
# p_1 of #10: (1,1) -> (2,2)? [t]p1 = 1, [t^2]p2 = 1 > 0: no break there, so the record's choice of (2,1)->(4,2) is the right one
check(p10[1].get(1, 0) == 1 and p10[2].get(2, 0) == 1, "#10 (1,1)->(2,2) does not break (control on the choice)")


# ---- §1 Theorem 1 on random real matrices with rational exponents -------------
def fmul(p, q):
    r = {}
    for e, c in p.items():
        for f, d in q.items():
            r[e + f] = r.get(e + f, 0) + c * d
    return {e: c for e, c in r.items() if c}


def fmmul(A, B):
    n = len(A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = {}
            for k in range(n):
                for e, c in fmul(A[i][k], B[k][j]).items():
                    acc[e] = acc.get(e, 0) + c
            row.append({e: c for e, c in acc.items() if c})
        out.append(row)
    return out


def ftrace(A):
    acc = {}
    for i in range(len(A)):
        for e, c in A[i][i].items():
            acc[e] = acc.get(e, 0) + c
    return acc


rng = random.Random(20261208)
exps = [Fraction(k, 2) for k in range(-2, 5)]
for trial in range(30):
    n = rng.choice([2, 3])
    A = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for _ in range(rng.choice([0, 0, 1, 2])):
                e = rng.choice(exps)
                A[i][j][e] = A[i][j].get(e, 0) + Fraction(rng.randint(1, 9), rng.randint(1, 7))
    pw = [None, A]
    for k in range(2, 10):
        pw.append(fmmul(pw[-1], A))
    tr = [None] + [ftrace(pw[k]) for k in range(1, 10)]
    for nn in range(1, 5):
        for e in tr[nn]:
            for m in range(1, 9 // nn + 1):
                check(tr[nn * m].get(e * m, 0) > 0, f"support closure trial {trial} n={nn} e={e} m={m}")

# ---- §2 Proposition 2: a sanity instance, (1+t)(1+2t) cannot be split as series with infinite support ----
# (the proof is elementary; here only: a product of two non-negative truncated series with infinite tails
# leaves a non-zero tail, the support-sum identity)
f = {Fraction(k): Fraction(1, 2 ** k) for k in range(12)}
g = {Fraction(0): 1, Fraction(1): 2}
h = fmul(f, g)
check(set(h) == {a + b for a in f for b in g}, "supp(fg) = supp f + supp g for non-negative coefficients")

# ---- §3 Corollary 4 ------------------------------------------------------------
t, t2, t3 = mono(1), mono(2), mono(3)
A1 = [[T(1, 1), ONE, ZERO, ZERO],
      [t, ZERO, t, ZERO],
      [ZERO, ZERO, t, pscale(t3, 2)],
      [T(2), ZERO, ONE, t2]]
X2mT2 = [pscale(t2, -1), {}, ONE]
cp = charpoly(A1)
check(polyx_eq(cp, polyx_mul(PE(*S1), X2mT2)), "Cor 4: det(xI - A) = P_E1 (x^2 - t^2)")


def minor_sum(A, k):
    from itertools import combinations
    out = []
    for S in combinations(range(len(A)), k):
        sub = [[A[i][j] for j in S] for i in S]
        c = charpoly(sub)
        out.append((S, pscale(c[0], (-1) ** k)))  # det(sub) = (-1)^k * charpoly(sub)(0)
    return out


m2 = dict(minor_sum(A1, 2))
check(m2[(0, 1)] == T(0, -1) and m2[(0, 2)] == T(0, 1, 1) and m2[(0, 3)] == T(0, 0, 1, 1)
      and m2[(1, 2)] == {} and m2[(1, 3)] == {} and m2[(2, 3)] == T(0, 0, 0, -1), "Cor 4: the six 2x2 minors")
check(padd(*m2.values()) == T(0, 0, 2), "Cor 4: sum of 2x2 minors = 2t^2")
m3 = dict(minor_sum(A1, 3))
check(m3[(0, 1, 2)] == T(0, 0, -1) and m3[(0, 1, 3)] == T(0, 0, 0, -1)
      and m3[(0, 2, 3)] == T(0, 0, 0, -1, -1) and m3[(1, 2, 3)] == {}, "Cor 4: the four 3x3 minors")
check(dict(minor_sum(A1, 4))[(0, 1, 2, 3)] == T(0, 0, 0, 0, -3), "Cor 4: det A = -3t^4")

A1sq = mmul(A1, A1)
ns = [A1sq[i][i].get(2, 0) for i in range(4)]
check(ns == [1, 0, 1, 0], "Cor 4: n_i = [t^2](A^2)_ii = (1,0,1,0), sum = d = 2")

K = 120
pE1 = power_sums(PE(*S1), K)
P = A1
for k in range(1, K + 1):
    if k > 1:
        P = mmul(P, A1)
    trk = trace(P)
    q = pscale(mono(k), 2) if k % 2 == 0 else {}
    check(psub(trk, q) == pE1[k], f"Cor 4: tr A^{k} - q_k = p_k")
    check(nonneg(pE1[k]), f"Cor 4: p_{k}(#1) in N[t]")

# Necklace view: a_2(E1) = 2t - t^2 + 2t^3 (WMC Cor 2), and a_c(E1 (x^2 - t^2)) = a_c(E1) + [c=2] t^2, all in N[t]
aE1 = necklace(pE1, 40)
check(aE1[2] == T(0, 2, -1, 2), "#1 a_2 = 2t - t^2 + 2t^3")
pX = power_sums(polyx_mul(PE(*S1), X2mT2), 40)
aX = necklace(pX, 40)
for c in range(1, 41):
    check(aX[c] == padd(aE1[c], t2 if c == 2 else {}), f"#1 necklace shift at c={c}")
    check(nonneg(aX[c]), f"#1 (x^2 - t^2) necklace component c={c} in N[t]")


# ---- §3 Theorem 3 on random matrices whose characteristic polynomial has a factor x^d - t^e ----------
def divides_by(cp, d, e):
    """remainder of cp (list low->high, monic) on division by x^d - t^e; quotient if zero."""
    r = [dict(c) for c in cp]
    N = len(r) - 1
    qt = [dict() for _ in range(max(N - d + 1, 1))]
    for k in range(N, d - 1, -1):
        c = r[k]
        if c:
            qt[k - d] = c
            r[k] = {}
            r[k - d] = padd(r[k - d], pmul(c, mono(e)))
    return all(not r[k] for k in range(d)), qt


rng = random.Random(7)
entries = [ZERO, ZERO, ONE, t, t2, T(1, 1), T(0, 1, 1), mono(3)]
hits = 0
tried = 0
while hits < 25 and tried < 40000:
    tried += 1
    n = rng.choice([3, 4])
    A = [[rng.choice(entries) for _ in range(n)] for _ in range(n)]
    cp = charpoly(A)
    for d in (1, 2, 3):
        for e in (1, 2, 3):
            ok, qt = divides_by(cp, d, e)
            if not ok or len(qt) < 1:
                continue
            # strip pure x^j factors to get x^j P_E; Theorem 3 does not need P_E of degree 2
            pq = power_sums(qt, 30)
            if not nonneg(pq[d]):
                continue
            # a pure block-triangular split with a bare d-cycle is the trivial case; keep all hits anyway
            hits += 1
            for k in range(1, 31):
                check(nonneg(pq[k]), f"Thm 3 random hit {hits}: p_{k}(E) in N[t]")
check(hits >= 10, f"Thm 3: at least 10 random hits (got {hits} in {tried} draws)")
THM3 = (hits, tried)

# ---- §4 Evidence 5 -------------------------------------------------------------
X4mT2 = [pscale(t2, -1), {}, {}, {}, ONE]
pE10 = power_sums(PE(*S10), 1000)
check(all(nonneg(pE10[k]) for k in range(1, 1001)), "#10 p_k in N[t], k <= 1000")
aE10 = necklace(pE10, 40)
check(aE10[4] == T(3, 8, -1, 4, 2, 3, 1, 1), "#10 a_4 = 3 + 8t - t^2 + 4t^3 + 2t^4 + 3t^5 + t^6 + t^7")
check(all(nonneg(aE10[c]) for c in (1, 2, 3)), "#10 a_1..a_3 in N[t]")
p10x = power_sums(polyx_mul(PE(*S10), X4mT2), 40)
a10x = necklace(p10x, 40)
check(a10x[4] == T(3, 8, 0, 4, 2, 3, 1, 1), "#10 (x^4 - t^2): a_4 = 3 + 8t + 4t^3 + 2t^4 + 3t^5 + t^6 + t^7")
for c in range(1, 41):
    check(nonneg(a10x[c]), f"#10 (x^4 - t^2) a_{c} in N[t]")
check(nonneg(pE10[4]), "#10 hypothesis p_4 in N[t]")
p10xx = power_sums(polyx_mul(polyx_mul(PE(*S10), X4mT2), X2mT2), 30)
a10xx = necklace(p10xx, 30)
check(all(nonneg(a10xx[c]) for c in range(1, 31)), "#10 (x^4 - t^2)(x^2 - t^2) necklace components in N[t], d <= 30")
# degree-0 skeleton: P_E10 at t = 0 is (x-1)(x-2)
check(S10[0].get(0) == 3 and S10[1].get(0) == 2, "#10 at t = 0: x^2 - 3x + 2 = (x-1)(x-2)")

# ---- second-reading additions: Theorem 3' hypotheses and the reduced target of section 4.1 --------------
check(pE10[4].get(2, 0) >= 0 and pE10[2].get(2, 0) >= 0, "several-factor theorem (survivor-ten Thm 1, unsigned): [t^2]p_4(E10) >= 0 and [t^2]p_2(E10) >= 0")
X2pT = [t, {}, ONE]
check(polyx_eq(polyx_mul(X2pT, X2mT := [pscale(t, -1), {}, ONE]), X4mT2), "(x^2 + t)(x^2 - t) = x^4 - t^2")
C2 = [[ZERO, ONE], [t, ZERO]]
check(polyx_eq(charpoly(C2), X2mT), "the 2-cycle [[0,1],[t,0]] has characteristic polynomial x^2 - t")
pplus = power_sums(polyx_mul(PE(*S10), X2pT), 40)
aplus = necklace(pplus, 40)
check(aplus[2] == T(1, 1, 0, 1), "reduced target P10 (x^2 + t): a_2 = 1 + t + t^3")
check(all(nonneg(aplus[c]) for c in range(1, 41)), "reduced target P10 (x^2 + t): necklace components in N[t], d <= 40")
for k in range(1, 41):
    q = pscale(mono(k // 2), 2 * (-1) ** (k // 2)) if k % 2 == 0 else {}
    check(psub(pplus[k], q) == pE10[k], f"reduced target: p_k(P10 (x^2 + t)) = p_k(E10) + 2(-t)^(k/2), k={k}")

# Lemma 4.2's box for the 4 x 4 reduced target: degrees and largest coefficients of pi_1..pi_4
box = [(max(pplus[l]), max(pplus[l].values())) for l in range(1, 5)]
check(box == [(2, 3), (4, 5), (6, 12), (8, 32)], f"Lemma 4.2: (deg, max coef) of pi_1..pi_4 = {box}")
check(max(mc // l for l, (_, mc) in enumerate(box, 1)) == 8 and max(d for d, _ in box) == 8, "Lemma 4.2: box t-degree <= 8, coefficient <= 8")
# the five admissible diagonals of Proposition 4.3 (and six for size 5), by the e2 condition
def diagonals(n, target_e2):
    def comps(k, parts):
        if parts == 1:
            yield (k,)
            return
        for i in range(k + 1):
            for r in comps(k - i, parts - 1):
                yield (i,) + r
    out = set()
    for a in comps(3, n):
        for b in comps(1, n):
            for c in comps(1, n):
                parts = tuple(sorted(zip(a, b, c)))
                d = [T(*x) for x in parts]
                e2 = padd(*[pmul(d[i], d[j]) for i in range(n) for j in range(i + 1, n)])
                if nonneg(psub(e2, target_e2)):
                    out.add(parts)
    return out
check(len(diagonals(4, padd(S10[1], t))) == 5, "Prop 4.3: five admissible 4 x 4 diagonals")
check(len(diagonals(5, padd(S10[1], t))) == 6, "Evidence 4.4: six admissible 5 x 5 diagonals")
# the solver's positive control: the 4 x 4 certificate it returned for survivor #1 is a certificate
A1z = [[T(1, 1), t, ZERO, pscale(t3, 2)],
       [ONE, ZERO, ZERO, pscale(t2, 2)],
       [T(0, 0, 0, 0, 1, 1), T(1, 0, 0, 1, 0, 1), t, T(0, 0, 0, 1, 1, 1)],
       [ZERO, t, ZERO, t2]]
check(polyx_eq(charpoly(A1z), polyx_mul(PE(*S1), X2mT2)), "solver control: a second certificate of P_E1 (x^2 - t^2)")

# ---- negative controls -----------------------------------------------------------
controls = []
# N1: a perturbed entry breaks the characteristic polynomial identity
B = [row[:] for row in A1]
B[3][0] = T(1)
controls.append(("N1 entry A[3][0] = 1 instead of 2", not polyx_eq(charpoly(B), polyx_mul(PE(*S1), X2mT2))))
# N2: subtracting (d+1) w^m instead of d w^m makes some p_k negative
P = A1
bad = False
for k in range(1, 21):
    if k > 1:
        P = mmul(P, A1)
    if k % 2 == 0 and not nonneg(psub(trace(P), pscale(mono(k), 3))):
        bad = True
controls.append(("N2 correction 3t^k instead of 2t^k", bad))
# N3: the survivor's own power sums fail support closure (so they are no trace of a real matrix)
controls.append(("N3 p_k(#1) as if a trace: (1,1) in support, (2,2) not", p1[1].get(1, 0) > 0 and p1[2].get(2, 0) == 0))
# N4: Theorem 3 without its integrality: the support-closure argument fails for x^2 - t (a removable factor with a
# fractional rate) because E1 (x^2 - t) has a negative necklace component
pbad = power_sums(polyx_mul(PE(*S1), [pscale(t, -1), {}, ONE]), 10)
abad = necklace(pbad, 10)
controls.append(("N4 x^2 - t does not repair #1", any(not nonneg(abad[c]) for c in range(1, 11))))
for label, detected in controls:
    check(detected, "control not detected: " + label)

print("Second witness for weighted-multiplicative-survivors")
print(f"- Cor 1.1 coefficients for #1 and #10; Theorem 1 on 30 random real matrices (rational exponents, mn <= 9)")
print(f"- Cor 4: characteristic polynomial by permutation expansion, all principal minors, n_i, tr A^k - q_k = p_k for k <= {K}")
print(f"- Thm 3: {THM3[0]} random matrices over N[t] with a factor x^d - t^e found in {THM3[1]} draws; p_k(E) in N[t], k <= 30")
print("- several-factor theorem hypotheses for E10 (x^4 - t^2)(x^2 - t^2); reduced target P10 (x^2 + t): necklace components (d <= 40) and power sums (k <= 40)")
print("- Lemma 4.2 box for the 4 x 4 target; admissible diagonals (5 at size 4, 6 at size 5); the solver control matrix for #1")
print("- Evidence 5: p_k(#10) in N[t] for k <= 1000; necklace components with x^4 - t^2 (d <= 40) and (x^4 - t^2)(x^2 - t^2) (d <= 30)")
for label, detected in controls:
    print(f"- control {label}: {'rejected' if detected else 'NOT REJECTED'}")
print(f"checks: {CHECKS}, failures: {FAILS}")
print("PASS" if FAILS == 0 else "FAIL")
