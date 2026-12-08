"""Witness for library/laws/block-type-collisions.md (standard library only).

Species are handled in the E-basis: a dict mapping a partition mu (a tuple in
decreasing order) to an integer coefficient, standing for sum c_mu E_mu with
E_mu = E_{mu_1} E_{mu_2} ... (X = E_1).  These are genuine species when every
coefficient is >= 0.  Derivatives are taken at species level by the Leibniz
rule E_mu' = sum_i E_{mu - e_i}, E_j' = E_{j-1}, E_0 = 1.  Cycle indices are
used only in low degree, in the power-sum basis.  Type series are computed
from block-decomposition Corollary 5:
    K~ = R~ + Z_B(R~(x), R~(x^2), ...) - R~ . Z_{B'}(R~(x), ...),
    R~ = x exp(sum_k H(x^k)/k),  H = Z_{B'}(R~(x), R~(x^2), ...),
and Z_{E_j}(S(x), S(x^2), ...) = [t^j] exp(sum_k t^k S(x^k)/k).
"""
from fractions import Fraction
from math import factorial
from collections import Counter
import sys

N = 22  # frozen in log.md
checks = 0
failures = 0


def ok(cond, msg):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        print("FAIL:", msg)


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def norm(mu):
    return tuple(sorted((m for m in mu if m > 0), reverse=True))


# ---------- E-basis species algebra ----------
def add(a, b, s=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + s * v
        if out[k] == 0:
            del out[k]
    return out


def scale(a, c):
    return {k: c * v for k, v in a.items() if c * v != 0}


def mul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = norm(k1 + k2)
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def deriv(a):
    out = {}
    for mu, c in a.items():
        for i in range(len(mu)):
            nu = norm(mu[:i] + (mu[i] - 1,) + mu[i + 1:])
            out[nu] = out.get(nu, 0) + c
    return {k: v for k, v in out.items() if v != 0}


def pos(a):
    return {k: v for k, v in a.items() if v > 0}


def neg(a):
    return {k: -v for k, v in a.items() if v < 0}


def degree_part(a, n):
    return {k: v for k, v in a.items() if sum(k) == n}


def P(k):
    """Power-sum species of mark-gap-constructions §1 (Z = p_k), E-basis."""
    out = {}
    for mu in partitions(k):
        m = Counter(mu)
        l = len(mu)
        num = k * factorial(l - 1)
        den = 1
        for v in m.values():
            den *= factorial(v)
        assert num % den == 0
        out[mu] = (-1) ** (l - 1) * (num // den)
    return out


# ---------- power-sum basis (low degree checks only) ----------
def z(lam):
    r = 1
    for i, m in Counter(lam).items():
        r *= i ** m * factorial(m)
    return r


def h_p(n):
    return {lam: Fraction(1, z(lam)) for lam in partitions(n)}


def pmul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = norm(k1 + k2)
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def padd(a, b, s=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + s * v
        if out[k] == 0:
            del out[k]
    return out


def Z_of(a):
    out = {}
    for mu, c in a.items():
        t = {(): Fraction(1)}
        for j in mu:
            t = pmul(t, h_p(j))
        out = padd(out, {k: c * v for k, v in t.items()})
    return out


def plethysm_into_h2(f):
    """f[h2] for f in power sums: p_k[h2] = (p_k^2 + p_{2k})/2."""
    out = {}
    for lam, c in f.items():
        t = {(): Fraction(1)}
        for k in lam:
            t = pmul(t, {(k, k): Fraction(1, 2), (2 * k,): Fraction(1, 2)})
        out = padd(out, {kk: c * v for kk, v in t.items()})
    return out


# ---------- univariate series ----------
def smul(a, b):
    out = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i):
                if b[j]:
                    out[i + j] += x * b[j]
    return out


def sexp(a):
    assert a[0] == 0
    # f' = a' f
    f = [Fraction(0)] * (N + 1)
    f[0] = Fraction(1)
    da = [i * a[i] for i in range(N + 1)]
    for n in range(1, N + 1):
        f[n] = sum(da[k] * f[n - k] for k in range(1, n + 1)) / n
    return f


def at_power(s, k):
    out = [0] * (N + 1)
    for i, x in enumerate(s):
        if i * k <= N:
            out[i * k] += x
    return out


def e_series(S, jmax):
    """[t^j] exp(sum_k t^k S(x^k)/k) for j <= jmax, as series in x."""
    # bivariate: coefficients c[j][n]; build log part L_j(x) = S(x^j)/j
    L = [None] + [[Fraction(v) / j for v in at_power(S, j)] for j in range(1, jmax + 1)]
    e = [[Fraction(0)] * (N + 1) for _ in range(jmax + 1)]
    e[0][0] = Fraction(1)
    # j e_j = sum_{k=1}^j k L_k e_{j-k}
    for j in range(1, jmax + 1):
        acc = [Fraction(0)] * (N + 1)
        for k in range(1, j + 1):
            t = smul([k * v for v in L[k]], e[j - k])
            acc = [x + y for x, y in zip(acc, t)]
        e[j] = [x / j for x in acc]
    return e


def subst_types(a, S):
    """Z_a(S(x), S(x^2), ...) for a in the E-basis."""
    jmax = max((max(mu) for mu in a if mu), default=0)
    e = e_series(S, max(jmax, 1))
    out = [Fraction(0)] * (N + 1)
    for mu, c in a.items():
        t = [Fraction(0)] * (N + 1)
        t[0] = Fraction(1)
        for j in mu:
            t = smul(t, e[j])
        out = [x + c * y for x, y in zip(out, t)]
    return out


def rooted_types(Bd):
    """R~ = x exp(sum_k H(x^k)/k), H = Z_{B'}(R~(x), ...), by iteration."""
    R = [Fraction(0)] * (N + 1)
    R[1] = Fraction(1)
    for _ in range(N + 1):
        H = subst_types(Bd, R)
        lg = [Fraction(0)] * (N + 1)
        for k in range(1, N + 1):
            hk = at_power(H, k)
            lg = [x + y / k for x, y in zip(lg, hk)]
        newR = [Fraction(0)] + sexp(lg)[:N]
        if newR == R:
            break
        R = newR
    return R


def K_types(B):
    Bd = deriv(B)
    R = rooted_types(Bd)
    ZB = subst_types(B, R)
    ZBd = subst_types(Bd, R)
    return [r + b - c for r, b, c in zip(R, ZB, smul(R, ZBd))], R


def egf(a, n):
    """labelled count n! [x^n] of an E-basis species."""
    tot = Fraction(0)
    for mu, c in a.items():
        if sum(mu) == n:
            d = 1
            for j in mu:
                d *= factorial(j)
            tot += Fraction(c * factorial(n), d)
    return tot


def show(a):
    return " + ".join(f"{v}·E{list(k)}" for k, v in sorted(a.items(), reverse=True))


print("== §0 power-sum species")
for k in range(1, 9):
    Zk = Z_of(P(k))
    ok(Zk == {(k,): Fraction(1)}, f"Z(P_{k}) = p_{k}")
    if k >= 2:
        ok(deriv(P(k)) == {}, f"P_{k}' = 0 in the E-basis")
print("P_2 =", show(P(2)))

print("== §1 the seed V4 = (P_4 - P_2^2)/2")
V4x2 = add(P(4), mul(P(2), P(2)), -1)
ok(all(v % 2 == 0 for v in V4x2.values()), "P_4 - P_2^2 is divisible by 2 in the E-basis")
V4 = {k: v // 2 for k, v in V4x2.items()}
print("V4 =", show(V4))
ok(Z_of(V4) == {(4,): Fraction(1, 2), (2, 2): Fraction(-1, 2)}, "Z(V4) = (p4 - p2^2)/2")
ok(deriv(V4) == {}, "V4' = 0 at species level (Leibniz in the E-basis)")
ok(sum(V4.values()) == 0, "V4 has type count 0")
ok(egf(V4, 4) == 0, "V4 has labelled count 0")
B4, Bt4 = pos(V4), neg(V4)
print("B4 =", show(B4), "  B~4 =", show(Bt4))
ok(deriv(B4) == deriv(Bt4), "B4' = B~4' (same E-basis expansion)")
print("B4' =", show(deriv(B4)))

print("== §2 degrees 2, 3: only p_2, p_3 have no part 1")
for n in (2, 3):
    ok([l for l in partitions(n) if 1 not in l] == [(n,)], f"degree {n}")
ok(len([l for l in partitions(4) if 1 not in l]) == 2, "degree 4 has two")

print("== §3 triangular completion to degree", N)
V = dict(V4)
corrections = {}
for n in range(5, N + 1):
    B, Bt = pos(V), neg(V)
    R = rooted_types(deriv(B))
    tau = subst_types(V, R)
    for m in range(n):
        ok(tau[m] == 0, f"tau vanishes in degree {m} before step {n}")
    t = tau[n]
    ok(t.denominator == 1, f"correction at {n} is an integer")
    t = int(t)
    if t:
        corrections[n] = -t
        V = add(V, scale(P(n), -t))
print("nonzero corrections t_n (V += t_n P_n):", corrections)

B, Bt = pos(V), neg(V)
ok(deriv(B) == deriv(Bt), "B' = B~' at species level for the completed pair")
for n in range(N + 1):
    ok(egf(V, n) == 0, f"labelled count of V zero in degree {n}")
KB, RB = K_types(B)
KBt, RBt = K_types(Bt)
ok(RB == RBt, "rooted type series agree (computed separately)")
for n in range(N + 1):
    ok(KB[n] == KBt[n], f"K~_B = K~_B~ in degree {n}")
print("K~_B  =", [int(x) for x in KB])
print("R~    =", [int(x) for x in RB])
types_B = [sum(v for k, v in B.items() if sum(k) == n) for n in range(N + 1)]
types_Bt = [sum(v for k, v in Bt.items() if sum(k) == n) for n in range(N + 1)]
print("types of B by degree :", types_B)
print("types of B~ by degree:", types_Bt)
ok(Z_of(degree_part(B, 4)) != Z_of(degree_part(Bt, 4)), "Z_B != Z_B~ in degree 4")
# Z_{K_B} - Z_{K_B~} = Z_V o Z_R; its degree-4 part is Z_{V_4} (Z_R = p1 + ...)
print("lowest cycle-index difference of K_B, K_B~: (p4 - p2^2)/2 in degree 4")

print("== §4 invisible pair (series-invariant-hierarchy): E2^2 + E4 vs X.E3 + E2(E2)")
h2 = h_p(2)
ZE2E2 = plethysm_into_h2(h2)
ZA = Z_of({(2, 2): 1, (4,): 1})
ZBt = padd(Z_of({(3, 1): 1}), ZE2E2)
ok(ZA == ZBt, "equal cycle index")
# derivatives: (E2^2 + E4)' = 2 X E2 + E3 ; (X E3)' + E2(E2)' = E3 + X E2 + X E2 (chain rule)
ok(deriv({(2, 2): 1, (4,): 1}) == {(2, 1): 2, (3,): 1}, "(E2^2 + E4)' = 2X.E2 + E3")
ok(add(deriv({(3, 1): 1}), {(2, 1): 1}) == {(2, 1): 2, (3,): 1}, "(X.E3)' + E2(E2)' = 2X.E2 + E3")

print("== §5 mutations")
# M1: omit the first correction
if corrections:
    n1 = min(corrections)
    Vm = add(V, scale(P(n1), -corrections[n1]))
    Bm, Btm = pos(Vm), neg(Vm)
    K1, _ = K_types(Bm)
    K2, _ = K_types(Btm)
    diff = [i for i in range(N + 1) if K1[i] != K2[i]]
    ok(diff and diff[0] == n1, f"M1 omitting t_{n1} detected first in degree {n1}")
    print("M1: first difference in degree", diff[0] if diff else None)
# M2: seed P_4 alone (type count 1)
Bm, Btm = pos(P(4)), neg(P(4))
K1, _ = K_types(Bm)
K2, _ = K_types(Btm)
diff = [i for i in range(N + 1) if K1[i] != K2[i]]
ok(diff and diff[0] == 4, "M2 seed P_4 detected in degree 4")
print("M2: first difference in degree", diff[0] if diff else None)
# M3: seed with nonzero type count, P_4 - P_2^2 + P_2^2... use P_2^2 (Z = p2^2)
Vm = mul(P(2), P(2))
K1, _ = K_types(pos(Vm))
K2, _ = K_types(neg(Vm))
diff = [i for i in range(N + 1) if K1[i] != K2[i]]
ok(diff and diff[0] == 4, "M3 seed P_2^2 detected in degree 4")
print("M3: first difference in degree", diff[0] if diff else None)

print(f"checks {checks}, failures {failures}")
sys.exit(1 if failures else 0)
