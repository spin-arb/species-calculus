#!/usr/bin/env python3
"""Witness for library/laws/weighted-multiplicative-survivors.md.

Pure standard library, exact integer polynomial arithmetic in t.  Self-contained.
Polynomials in t are lists of integer coefficients, lowest degree first.

W1  Support lemma: for random matrices over N[t], whenever [t^e] tr A^n > 0
    then [t^(me)] tr A^(mn) > 0 (n, m small).
W2  The two survivors violate support closure: #1 has [t]p_1 = 2, [t^2]p_2 = 0;
    #10 has [t]p_2 = 4, [t^2]p_4 = 0 (and [t^2]p_3 = 0).
W3  Survivor #1 certificate with a removable 2-cycle: the 4 x 4 matrix A over
    N[t] has characteristic polynomial P_E(x)(x^2 - t^2) exactly; for k <= 120,
    tr A^k - (t^k + (-t)^k) = p_k(E), and tr A^k >= A_00^k + A_22^k >= 2 t^k
    coefficientwise; hence p_k in N[t] there (the proof for all k is the record's).
W4  Necklace components: E1 (x^2 - t^2) and E10 (x^4 - t^2) have every a_d in N[t]
    for d <= 40, while E1 and E10 alone do not (d = 2, d = 4).
W5  Power sums of #10 in N[t] for k <= 400 (finite evidence only).
W6  Removable-cycle lemma on random data: for random A over N[t] and a chosen
    (d, w), Sum_i [w](A^d)_ii = s implies tr A^(dm) >= s' w^m with
    s' = Sum_i n_i^m >= s (checked for m <= 4).
Mutations (each must be detected): M1 perturbed certificate entry; M2 the
correction term dropped (tr A^k compared with p_k directly); M3 the wrong
removable factor x^2 - t for #1 (necklace a_2 negative); M4 a fake sequence
with closed support replaced by one that is not, in the W2 test.
"""
import random, sys

def padd(a, b):
    n = max(len(a), len(b)); r = [0] * n
    for i, v in enumerate(a): r[i] += v
    for i, v in enumerate(b): r[i] += v
    return trim(r)

def psub(a, b): return padd(a, [-v for v in b])

def pmul(a, b):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b): r[i + j] += u * v
    return trim(r)

def trim(a):
    a = list(a)
    while a and a[-1] == 0: a.pop()
    return a

def pscale(a, c): return trim([c * v for v in a])

def psubs_pow(a, m):  # a(t^m)
    if not a: return []
    r = [0] * ((len(a) - 1) * m + 1)
    for i, v in enumerate(a): r[i * m] = v
    return trim(r)

def coef(a, e): return a[e] if 0 <= e < len(a) else 0

def nonneg(a): return all(v >= 0 for v in a)

def mmul(A, B):
    n = len(A)
    return [[trim(sum_polys([pmul(A[i][k], B[k][j]) for k in range(n)])) for j in range(n)] for i in range(n)]

def sum_polys(ps):
    r = []
    for p in ps: r = padd(r, p)
    return r

def trace(A): return sum_polys([A[i][i] for i in range(len(A))])

def charpoly(A):
    """Faddeev-LeVerrier over Z[t]: returns [c0=1, c1, ..., cn] with det(xI - A) = sum c_k x^(n-k)."""
    n = len(A)
    I = [[[1] if i == j else [] for j in range(n)] for i in range(n)]
    c = [[1]]
    M = [[[] for _ in range(n)] for _ in range(n)]
    for k in range(1, n + 1):
        AM = mmul(A, M)
        M = [[padd(AM[i][j], c[-1] if i == j else []) for j in range(n)] for i in range(n)]
        tr = trace(mmul(A, M))
        assert all(v % k == 0 for v in tr)
        c.append(trim([-v // k for v in tr]))
    return c

def polyx_mul(P, Q):  # polynomials in x with Z[t] coefficients, highest degree first
    r = [[] for _ in range(len(P) + len(Q) - 1)]
    for i, a in enumerate(P):
        for j, b in enumerate(Q): r[i + j] = padd(r[i + j], pmul(a, b))
    return r

def powersums(c1, c2, N):
    p = [[2], trim(c1)]
    for k in range(2, N + 1): p.append(psub(pmul(c1, p[-1]), pmul(c2, p[-2])))
    return p

def powersums_monic(co, N):
    """co = [a1..ar] for x^r + a1 x^(r-1) + ... + ar; Newton's identities."""
    r = len(co); p = [None]
    for k in range(1, N + 1):
        s = pscale(co[k - 1], -k) if k <= r else []
        for i in range(1, min(k - 1, r) + 1): s = psub(s, pmul(co[i - 1], p[k - i]))
        p.append(s)
    return p

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

def necklace(p, N):
    a = [None]
    for n in range(1, N + 1):
        s = p[n]
        for d in divisors(n)[:-1]: s = psub(s, pscale(psubs_pow(a[d], n // d), d))
        assert all(v % n == 0 for v in s)
        a.append(trim([v // n for v in s]))
    return a

CHECKS = 0; FAIL = 0; QUIET = False
def check(cond, msg):
    global CHECKS, FAIL
    CHECKS += 1
    if not cond:
        FAIL += 1
        if not QUIET: print('FAIL', msg)

T2 = [0, 0, 1]
E1 = ([1, 2, 1], [0, 0, 3])
E10 = ([3, 1, 1], [2, 1, 3])
A1 = [[[1, 1], [1], [], []],
      [[0, 1], [], [0, 1], []],
      [[], [], [0, 1], [0, 0, 0, 2]],
      [[2], [], [1], [0, 0, 1]]]

def rand_mat(rng, n, deg=2, dens=0.5, cmax=2):
    return [[trim([rng.randint(0, cmax) if rng.random() < dens else 0 for _ in range(deg + 1)]) for _ in range(n)] for _ in range(n)]

def W1(rng):
    for trial in range(25):
        A = rand_mat(rng, rng.choice([2, 3]))
        pw = [None, A]
        for k in range(2, 9): pw.append(mmul(pw[-1], A))
        tr = [None] + [trace(pw[k]) for k in range(1, 9)]
        for n in range(1, 5):
            for e in range(len(tr[n])):
                if coef(tr[n], e) > 0:
                    for m in range(2, 8 // n + 1):
                        check(coef(tr[m * n], m * e) > 0, f'W1 support n={n} e={e} m={m}')

def support_closed(p, N):
    """True iff [t^e]p_n > 0 implies [t^{me}]p_{mn} > 0 whenever mn <= N."""
    for n in range(1, N + 1):
        for e in range(len(p[n])):
            if coef(p[n], e) > 0:
                for m in range(2, N // n + 1):
                    if coef(p[m * n], m * e) <= 0: return False, (n, e, m)
    return True, None

def W2(mutate=False):
    p1 = powersums(*E1, 8); p10 = powersums(*E10, 8)
    check(coef(p1[1], 1) == 2 and coef(p1[2], 2) == 0, 'W2 #1 support values')
    check(coef(p10[2], 1) == 4 and coef(p10[4], 2) == 0 and coef(p10[3], 2) == 0, 'W2 #10 support values')
    ok1, w1 = support_closed(p1, 8); ok10, w10 = support_closed(p10, 8)
    check(not ok1 and w1 == (1, 1, 2), f'W2 #1 first violation {w1}')
    check(not ok10, f'W2 #10 violation {w10}')
    # a genuine trace sequence passes the same test
    A = A1 if not mutate else None
    if mutate:
        return support_closed(p1, 8)[0]  # M4: the survivor sequence posing as a trace
    pw = [None, A1]
    for k in range(2, 9): pw.append(mmul(pw[-1], A1))
    trs = [None] + [trace(pw[k]) for k in range(1, 9)]
    check(support_closed(trs, 8)[0], 'W2 a trace sequence has closed support')
    return True

def W3(A=A1, N=120, correct=True):
    cp = charpoly(A)
    c1, c2 = E1
    target = polyx_mul([[1], pscale(c1, -1), c2], [[1], [], pscale(T2, -1)])
    ok_cp = all(trim(cp[i]) == trim(target[i]) for i in range(len(target)))
    check(ok_cp, 'W3 characteristic polynomial P_E (x^2 - t^2)')
    p = powersums(c1, c2, N)
    pw = A; allok = ok_cp
    for k in range(1, N + 1):
        if k > 1: pw = mmul(pw, A)
        tr = trace(pw)
        corr = [0] * (k + 1); corr[k] = 1 + (-1) ** k
        lhs = psub(tr, trim(corr)) if correct else tr
        good = (lhs == p[k]) and nonneg(p[k])
        diag = padd(pow_poly(A[0][0], k), pow_poly(A[2][2], k))
        good = good and nonneg(psub(tr, diag)) and coef(diag, k) >= 2
        check(good, f'W3 k={k}'); allok = allok and good
    return allok

def pow_poly(a, k):
    r = [1]
    for _ in range(k): r = pmul(r, a)
    return r

def W4(N=40):
    res = {}
    for name, (c1, c2), Q, d0 in [('#1', E1, [[1], [], pscale(T2, -1)], 2),
                                  ('#10', E10, [[1], [], [], [], pscale(T2, -1)], 4)]:
        a_plain = necklace(powersums_monic([pscale(c1, -1), c2], N), N)
        check(not nonneg(a_plain[d0]), f'W4 {name} a_{d0} negative without Q')
        full = polyx_mul([[1], pscale(c1, -1), c2], Q)
        a = necklace(powersums_monic(full[1:], N), N)
        good = all(nonneg(a[d]) for d in range(1, N + 1))
        check(good, f'W4 {name} with removable factor: a_d in N[t], d <= {N}')
        res[name] = good
    return res

def W4_mutant(N=12):
    c1, c2 = E1
    full = polyx_mul([[1], pscale(c1, -1), c2], [[1], [], [0, -1]])  # x^2 - t
    a = necklace(powersums_monic(full[1:], N), N)
    return all(nonneg(a[d]) for d in range(1, N + 1))

def W5(N=400):
    p = powersums(*E10, N)
    check(all(nonneg(p[k]) for k in range(1, N + 1)), f'W5 #10 p_k in N[t], k <= {N}')

def W6(rng):
    for trial in range(20):
        n = rng.choice([2, 3]); A = rand_mat(rng, n, deg=1, dens=0.6, cmax=2)
        d = rng.choice([1, 2, 3])
        Ad = A
        for _ in range(d - 1): Ad = mmul(Ad, A)
        for e in range(0, 2 * d + 1):
            ni = [coef(Ad[i][i], e) for i in range(n)]
            s = sum(ni)
            if s == 0: continue
            P = Ad
            for m in range(1, 5):
                if m > 1: P = mmul(P, Ad)
                check(coef(trace(P), m * e) >= sum(v ** m for v in ni) >= s, f'W6 d={d} e={e} m={m}')

def main():
    global CHECKS, FAIL, QUIET
    rng = random.Random(20261208)
    W1(rng); W2(); ok3 = W3(N=200); W4(); W5(N=1000); W6(rng)
    print(f'checks {CHECKS}, failures {FAIL}')
    # mutations
    det = {}
    Abad = [row[:] for row in A1]; Abad[3] = [[2], [], [1], [0, 1, 1]]
    saved = (CHECKS, FAIL); QUIET = True
    det['M1 perturbed certificate entry'] = not W3(Abad, N=6)
    det['M2 correction term dropped'] = not W3(A1, N=6, correct=False)
    det['M3 removable factor x^2 - t for #1'] = not W4_mutant()
    det['M4 survivor sequence posing as a trace'] = not W2(mutate=True)
    CHECKS, FAIL = saved
    for k, v in det.items(): print('mutation', k, 'detected' if v else 'NOT DETECTED')
    ok = FAIL == 0 and all(det.values())
    print('PASS' if ok else 'FAILURE')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
