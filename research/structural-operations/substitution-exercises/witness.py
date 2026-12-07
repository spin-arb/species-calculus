#!/usr/bin/env python3
"""Finite witness for library/laws/substitution-exercises.md (bll-2013 Ex. 2.14-2.22, 2.24-2.26,
2.28, 2.29). Exhaustive on small sets; finite checks are evidence, not proofs of general laws.

Run: python3 research/structural-operations/substitution-exercises/witness.py [--mutate NAME]
Each section counts its elementary checks; --mutate injects one named fault and the run must fail.
"""
import sys
import os
from fractions import Fraction
from math import factorial, comb, prod

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sp import *  # noqa: E402,F401,F403
import functools  # noqa: E402

MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
COUNT = {}


def ok(section, cond, msg=""):
    COUNT[section] = COUNT.get(section, 0) + 1
    if not cond:
        raise AssertionError(f"[{section}] {msg}")


def add_checks(section, k):
    COUNT[section] = COUNT.get(section, 0) + k


U_ = lambda n: frozenset(range(1, n + 1))

# =============================================================== §1  Ex. 2.14: substitution
# a) F(G) is a species: identity and composition laws of the transport (2.12).
for F, G, nmax in [(E, Eplus, 4), (L, Eplus, 4), (C, Lplus, 4), (S, A, 3), (Cha, Eplus, 4)]:
    for n in range(nmax + 1):
        add_checks("2.14a", functorial_check(Comp(F, G), n))

# b i) associativity (F o G) o H -> F o (G o H): regroup the outer partition by unions.


def assoc_fwd(s, U):
    pi, (rho, f, gR), hs = s          # pi partition of U; (F o G)-structure on pi; H on blocks of pi
    hs = dict(hs)
    union = {R: frozenset().union(*R) for R in rho}
    big = frozenset(union.values())
    f2 = F_.transport(f, union)       # F-structure moved from rho to the unions
    if MUT == "assoc":
        f2 = f
    inner = frozenset((union[R], (R, g, frozenset((b, hs[b]) for b in R))) for R, g in gR)
    return (big, f2, inner)


def assoc_bwd(t, U):
    big, f2, inner = t
    inner = dict(inner)
    pi = frozenset(b for B in big for b in inner[B][0])
    rho_of = {B: inner[B][0] for B in big}
    back = {B: rho_of[B] for B in big}
    f = F_.transport(f2, back)
    gR = frozenset((rho_of[B], inner[B][1]) for B in big)
    hs = frozenset(p for B in big for p in inner[B][2])
    return (pi, (frozenset(rho_of.values()), f, gR), hs)


for F_, G_, H_, nmax in [(E, Eplus, Eplus, 4), (L, Lplus, Eplus, 4), (C, Eplus, Lplus, 4),
                         (Ek(2), Eplus, C, 4)]:
    lhs, rhs = Comp(Comp(F_, G_), H_), Comp(F_, Comp(G_, H_))
    for n in range(nmax + 1):
        add_checks("2.14b-i", iso_check(lhs, rhs, assoc_fwd, n, assoc_bwd))

# b ii) F o X = F = X o F


def right_unit(s, U):
    pi, f, _ = s
    return F_.transport(f, {b: next(iter(b)) for b in pi})


def left_unit(s, U):
    pi, _, gamma = s
    return next(iter(gamma))[1]


for F_ in [E, L, C, Par, A, Cha]:
    Fp = Restrict(F_, lambda s, U: len(U) > 0, F_.name + "+")
    for n in range(5):
        add_checks("2.14b-ii", iso_check(Comp(F_, X), F_, right_unit, n))
        add_checks("2.14b-ii", iso_check(Comp(X, Fp), Fp, left_unit, n))
    # X o F needs F[empty] = empty (Def. 2.14); read through (2.11) anyway, it loses F[empty]
    ok("2.14b-ii", len(Comp(X, F_).on(0)) == 0 and (len(F_.on(0)) == 1) == (F_.name not in ("C", "A")))

# b iii) (F + K) o G = F o G + K o G ; b iv) (F K) o G = (F o G)(K o G)


def distr_sum(s, U):
    pi, (tag, f), gamma = s
    return (tag, (pi, f, gamma))


def distr_prod(s, U):
    pi, (P1, f, k), gamma = s
    g = dict(gamma)
    U1 = frozenset().union(*P1) if P1 else frozenset()
    return (U1, (P1, f, frozenset((b, g[b]) for b in P1)),
            (pi - P1, k, frozenset((b, g[b]) for b in pi - P1)))


for F_, K_, G_ in [(E, L, Eplus), (C, Ek(2), Lplus), (L, S, A)]:
    for n in range(5 if G_ is not A else 4):
        add_checks("2.14b-iii", iso_check(Comp(Sum(F_, K_), G_), Sum(Comp(F_, G_), Comp(K_, G_)), distr_sum, n))
        add_checks("2.14b-iv", iso_check(Comp(Prod(F_, K_), G_), Prod(Comp(F_, G_), Comp(K_, G_)), distr_prod, n))

# b v) F o 0 = F_0 (the restriction of F to the empty set); F[empty] = empty iff F(0) = 0
for F_ in [E, L, C, ONE, Eplus, Par]:
    for n in range(5):
        lhs = Comp(F_, ZERO).on(n)
        F0 = F_.on(0) if n == 0 else []
        ok("2.14b-v", len(lhs) == len(F0), f"F o 0 on [{n}]")
    ok("2.14b-v", (len(F_.on(0)) == 0) == (F_.name in ("C", "E+")))

# c) (F o G)(x) = F(G(x)) by counting, with EGF composition done independently.


def egf(F_, N):
    return [Fraction(len(F_.on(n)), factorial(n)) for n in range(N + 1)]


def egf_compose(f, g):
    N = len(f) - 1
    assert g[0] == 0
    out = [Fraction(0)] * (N + 1)
    power = [Fraction(1)] + [Fraction(0)] * N
    for m in range(N + 1):
        for i in range(N + 1):
            out[i] += f[m] * power[i]
        power = [sum(power[j] * g[i - j] for j in range(i + 1)) for i in range(N + 1)]
    return out


for F_, G_ in [(E, Eplus), (L, Eplus), (C, Lplus), (S, A), (Cha, C), (Ek(2), Lplus)]:
    N = 5 if G_ is not A else 4
    lhs = egf(Comp(F_, G_), N)
    rhs = egf_compose(egf(F_, N), egf(G_, N))
    if MUT == "egf-compose":
        rhs[3] += 1
    for a, b in zip(lhs, rhs):
        ok("2.14c", a == b, f"{F_.name}({G_.name})(x)")

# =============================================================== §2  Ex. 2.15: Stirling numbers


def perm_cycles(s):
    f = dict(s)
    seen, cyc = set(), []
    for x in srt(f):
        if x in seen:
            continue
        c, y = [], x
        while y not in seen:
            seen.add(y)
            c.append(y)
            y = f[y]
        cyc.append(tuple(c))
    return cyc


def perm_to_EkC(s, U):
    cs = perm_cycles(s)
    blocks = frozenset(frozenset(c) for c in cs)
    return (blocks, blocks, frozenset((frozenset(c), C.transport(c, {x: x for x in c})) for c in cs))


for k in range(0, 5):
    Sk = Restrict(S, lambda s, U, k=k: len(perm_cycles(s)) == k, f"S[{k}]")
    Park = Restrict(Par, lambda s, U, k=k: len(s) == k, f"Par[{k}]")
    for n in range(6):
        add_checks("2.15a", iso_check(Sk, Comp(Ek(k), C), perm_to_EkC, n))
        add_checks("2.15a", iso_check(Park, Comp(Ek(k), Eplus), lambda s, U: (s, s, frozenset((b, b) for b in s)), n))


@functools.lru_cache(maxsize=None)
def c_(n, k):
    if n == 0:
        return 1 if k == 0 else 0
    if k == 0:
        return 0
    return c_(n - 1, k - 1) + (n - 1) * c_(n - 1, k)


@functools.lru_cache(maxsize=None)
def S_(n, k):
    if n == 0:
        return 1 if k == 0 else 0
    if k == 0:
        return 0
    return S_(n - 1, k - 1) + k * S_(n - 1, k)


# brute-force numbers agree with the recurrences (c), n <= 6
for n in range(7):
    perms_n = S.on(n)
    parts_n = Par.on(n)
    for k in range(n + 1):
        ok("2.15c", sum(1 for s in perms_n if len(perm_cycles(s)) == k) == c_(n, k))
        ok("2.15c", sum(1 for p in parts_n if len(p) == k) == S_(n, k))

# b) EGFs: (log 1/(1-x))^k / k! and (e^x - 1)^k / k!, to degree 12
N = 12
logser = [Fraction(0)] + [Fraction(1, n) for n in range(1, N + 1)]
expm1 = [Fraction(0)] + [Fraction(1, factorial(n)) for n in range(1, N + 1)]


def spow(a, k):
    out = [Fraction(1)] + [Fraction(0)] * N
    for _ in range(k):
        out = [sum(out[j] * a[i - j] for j in range(i + 1)) for i in range(N + 1)]
    return out


for k in range(0, 7):
    L1, L2 = spow(logser, k), spow(expm1, k)
    for n in range(N + 1):
        ok("2.15b", L1[n] / factorial(k) == Fraction(c_(n, k), factorial(n)))
        ok("2.15b", L2[n] / factorial(k) == Fraction(S_(n, k), factorial(n)))

# d) sum_k s(n,k) x^k = x(x-1)...(x-n+1) and sum_k S(n,k) x^<k> = x^n, at integers x in [-6, 9]
for n in range(10):
    for x in range(-6, 10):
        falling = prod(x - j for j in range(n))
        ok("2.15d", sum((-1) ** (n - k) * c_(n, k) * x ** k for k in range(n + 1)) == falling)
        ok("2.15d", sum(S_(n, k) * prod(x - j for j in range(k)) for k in range(n + 1)) == x ** n)

# =============================================================== §3  Ex. 2.16, 2.17: types
R = Ring(6)


def Z(F_, N=6):
    return brute_Z(F_, N)


def eqZ(sec, p, q, msg=""):
    diff = R.add(p, R.scale(q, -1))
    ok(sec, not diff, f"{msg}: differs at {sorted(diff.items())[:3]}")


part = [1, 1, 2, 3, 5, 7, 11, 15, 22]
E_of_C = [1] + [2 ** (n - 1) for n in range(1, 9)]     # coefficients of (1 - x)/(1 - 2x)
ok("2.16", all(part[n] == E_of_C[n] for n in range(3)) and part[3] != E_of_C[3])
ok("2.16", [int(c) for c in R.spec_types(Z(S))] == part[:7])
# brute-force types: E~(x) = 1/(1-x), C~(x) = x/(1-x); composite of type series is (1-x)/(1-2x)
ok("2.16", [int(c) for c in R.spec_types(Z(E))] == [1] * 7)
ok("2.16", [int(c) for c in R.spec_types(Z(C))] == [0] + [1] * 6)

# 2.17: (2.13) b from (2.13) c: specialise x_k -> x^k on both sides
for F_, G_ in [(S, C), (L, Eplus), (C, Lplus), (Ek(2), Eplus), (E, A)]:
    N = 5
    R5 = Ring(N)
    ZF, ZG = brute_Z(F_, N), brute_Z(G_, N)
    lhs = R5.spec_types(brute_Z(Comp(F_, G_), N))
    Gt = R5.spec_types(ZG)
    # Z_F(G~(x), G~(x^2), ...) computed in one variable via the Ring with x_k -> x^k
    # direct one-variable evaluation of Z_F(G~(x), G~(x^2), ...)
    val = [Fraction(0)] * (N + 1)
    for e, c in ZF.items():
        term = [Fraction(1)] + [Fraction(0)] * N
        for k, a in enumerate(e, start=1):
            gk1 = [Fraction(0)] * (N + 1)
            for d in range(N + 1):
                if d * k <= N:
                    gk1[d * k] += Gt[d]
            for _ in range(a):
                term = [sum(term[j] * gk1[i - j] for j in range(i + 1)) for i in range(N + 1)]
        val = [v + c * t for v, t in zip(val, term)]
    for a, b in zip(lhs, val):
        ok("2.17", a == b, f"(2.13)b for {F_.name}({G_.name})")

# =============================================================== §4  Ex. 2.18: End = S(A)


def endo_to_SA(s, U):
    f = dict(s)
    rec = set()
    for x in f:
        y = x
        for _ in range(len(f)):
            y = f[y]
        rec.add(y)                    # f^n(x) is recurrent
    rec_cl = set()
    for r in rec:                     # all points of the cycles
        y = r
        while True:
            rec_cl.add(y)
            y = f[y]
            if y == r:
                break
    root_of = {}
    for x in f:
        y = x
        while y not in rec_cl:
            y = f[y]
        root_of[x] = y
    blocks = {r: frozenset(x for x in f if root_of[x] == r) for r in rec_cl}
    perm = frozenset((blocks[r], blocks[f[r]]) for r in rec_cl)
    trees = frozenset((blocks[r], (r, frozenset((x, f[x]) for x in blocks[r] if x != r))) for r in rec_cl)
    return (frozenset(blocks.values()), perm, trees)


def SA_to_endo(t, U):
    pi, perm, trees = t
    perm = dict(perm)
    trees = dict(trees)
    f = {}
    for b, (r, edges) in trees.items():
        f.update(dict(edges))
        f[r] = trees[perm[b]][0] if MUT != "endo-root" else r
    return frozenset(f.items())


for n in range(5):
    add_checks("2.18a", iso_check(End, Comp(S, A), endo_to_SA, n, SA_to_endo))

R5 = Ring(5)
ZA, ZEnd, ZS = brute_Z(A, 5), brute_Z(End, 5), brute_Z(S, 5)
eqZ("2.18a", ZEnd, R5.pleth(ZS, ZA), "Z_End = Z_S o Z_A")
# Z_S = prod_k 1/(1 - x_k)
prodS = R5.const(1)
for k in range(1, 6):
    prodS = R5.mul(prodS, R5.inv(R5.add(R5.const(1), R5.scale(R5.var(k), -1))))
eqZ("2.18a", ZS, prodS, "Z_S")
At = R5.spec_types(ZA)
endt = R5.spec_types(ZEnd)
ok("2.18a", [int(c) for c in endt] == [1, 1, 3, 7, 19, 47])
# End~ = prod_k 1/(1 - A~(x^k)), one variable
val = [Fraction(1)] + [Fraction(0)] * 5
for k in range(1, 6):
    ak = [Fraction(0)] * 6
    for d in range(6):
        if d * k <= 5:
            ak[d * k] += At[d]
    geo = [Fraction(1)] + [Fraction(0)] * 5
    term = [Fraction(1)] + [Fraction(0)] * 5
    for _ in range(5):
        term = [sum(term[j] * ak[i - j] for j in range(i + 1)) for i in range(6)]
        geo = [g + t for g, t in zip(geo, term)]
    val = [sum(val[j] * geo[i - j] for j in range(i + 1)) for i in range(6)]
ok("2.18a", val == endt)

# 2.18 b) (2.15) c determines Z_A: iterate Phi(Z) = x_1 exp(sum_k Z_k / k) from 0
R6 = Ring(6)
Zit = {}
for it in range(7):
    s = {}
    for k in range(1, 7):
        s = R6.add(s, R6.scale(R6.adams(Zit, k), Fraction(1, k)))
    new = R6.mul(R6.var(1), R6.exp(s))
    # contraction: the degree < it part is already final after `it` steps
    Zit = new
ZA6 = brute_Z(A, 5)
for e, c in R6.add(Zit).items():
    if R6.wt(e) <= 5:
        e5 = e[:5]
        ok("2.18b", ZA6.get(e5, 0) == c, "iterated (2.15c) vs brute Z_A")
for e, c in ZA6.items():
    ok("2.18b", Zit.get(tuple(e) + (0,), 0) == c)
ok("2.18b", [int(c) for c in R6.spec_types(Zit)] == [0, 1, 1, 2, 4, 9, 20])
ok("2.18b", [c * factorial(n) for n, c in enumerate(R6.spec_egf(Zit))] == [0, 1, 2, 9, 64, 625, 7776])

# =============================================================== §5  Ex. 2.19: Bal, Par, S


def bal_to_LE(s, U):
    blocks = frozenset(s)
    return (blocks, tuple(s), frozenset((b, b) for b in s))


for n in range(6):
    add_checks("2.19a", iso_check(Bal, Comp(L, Eplus), bal_to_LE, n))
    add_checks("2.19b", iso_check(Par, Comp(E, Eplus), lambda s, U: (s, s, frozenset((b, b) for b in s)), n))
    add_checks("2.19c", iso_check(S, Comp(E, C), perm_to_EkC, n))

R6 = Ring(6)
ZEplus = R6.add(R6.exp(R6.add(*[R6.scale(R6.var(k), Fraction(1, k)) for k in range(1, 7)])), R6.const(-1))
ZBal_formula = R6.inv(R6.add(R6.const(1), R6.scale(ZEplus, -1)))       # 1/(2 - exp(...))
ZBal = brute_Z(Bal, 6)
eqZ("2.19a", ZBal, ZBal_formula, "(2.10) c")
ok("2.19a", [int(c) for c in R6.spec_types(ZBal)] == [1] + [2 ** (n - 1) for n in range(1, 7)])  # (1-x)/(1-2x)
ok("2.19a", [c * factorial(n) for n, c in enumerate(R6.spec_egf(ZBal))] == [1, 1, 3, 13, 75, 541, 4683])
ZPar = brute_Z(Par, 6)
ZPar_formula = R6.exp(R6.add(*[R6.scale(R6.adams(ZEplus, k), Fraction(1, k)) for k in range(1, 7)]))
if MUT == "par-adams":
    ZPar_formula = R6.exp(R6.add(*[R6.scale(ZEplus, Fraction(1, k)) for k in range(1, 7)]))
eqZ("2.19b", ZPar, ZPar_formula, "(2.18) c")
ok("2.19b", [int(c) for c in R6.spec_types(ZPar)] == part[:7])
ok("2.19b", [c * factorial(n) for n, c in enumerate(R6.spec_egf(ZPar))] == [1, 1, 2, 5, 15, 52, 203])
# (2.19) a in one variable: prod 1/(1-x^k) = exp(sum_k (1/k) x^k/(1-x^k)), degree 12
N = 12
lhs = [Fraction(1)] + [Fraction(0)] * N
for k in range(1, N + 1):
    geo = [Fraction(1) if i % k == 0 else Fraction(0) for i in range(N + 1)]
    lhs = [sum(lhs[j] * geo[i - j] for j in range(i + 1)) for i in range(N + 1)]
inner = [Fraction(0)] * (N + 1)
for k in range(1, N + 1):
    for m in range(1, N // k + 1):
        inner[k * m] += Fraction(1, k)
expo = [Fraction(1)] + [Fraction(0)] * N
term = [Fraction(1)] + [Fraction(0)] * N
for m in range(1, N + 1):
    term = [sum(term[j] * inner[i - j] for j in range(i + 1)) / m for i in range(N + 1)]
    expo = [a + b for a, b in zip(expo, term)]
ok("2.19c", lhs == expo)

# =============================================================== §6  Ex. 2.20, 2.21: Moebius, Z_C


def moeb_test(a, R_):
    b = R_.add(*[R_.scale(R_.adams(a, k), Fraction(1, k)) for k in range(1, R_.N + 1)])
    mu = (lambda k: 1) if MUT == "moebius" else mobius
    back = R_.add(*[R_.scale(R_.adams(b, k), Fraction(mu(k), k)) for k in range(1, R_.N + 1)])
    return b, back


R7 = Ring(7)
import random
rng = random.Random(20261207)
for trial in range(25):
    a = {}
    for e in list(R7.add(*[R7.pow(R7.add(*[R7.var(k) for k in range(1, 8)]), m) for m in range(1, 4)])):
        if rng.random() < 0.3:
            a[e] = Fraction(rng.randint(-5, 5), rng.randint(1, 4))
    a = {e: c for e, c in a.items() if c}
    b, back = moeb_test(a, R7)
    eqZ("2.20", back, a, "Moebius inversion =>")
    # <= direction: start from b, form a, recover b
    a2 = R7.add(*[R7.scale(R7.adams(b, k), Fraction(mobius(k), k)) for k in range(1, 8)])
    b2 = R7.add(*[R7.scale(R7.adams(a2, k), Fraction(1, k)) for k in range(1, 8)])
    eqZ("2.20", b2, b, "Moebius inversion <=")
# a constant term breaks summability: the constant term of sum_{k<=K} a_k / k is c * H_K
H = [sum(Fraction(1, k) for k in range(1, K + 1)) for K in range(1, 30)]
ok("2.20", all(H[i + 1] > H[i] for i in range(28)) and H[-1] > 3)

# 2.21 a) Z_C = sum phi(k)/k log 1/(1-x_k), against brute force; b) x/(1-x) = sum phi(k)/k log 1/(1-x^k)
R6 = Ring(6)
ZC_formula = {}
for k in range(1, 7):
    ZC_formula = R6.add(ZC_formula, R6.scale(R6.log1p(R6.scale(R6.var(k), -1)), Fraction(-phi(k), k)))
if MUT == "phi-to-mu":
    ZC_formula = {}
    for k in range(1, 7):
        ZC_formula = R6.add(ZC_formula, R6.scale(R6.log1p(R6.scale(R6.var(k), -1)), Fraction(-mobius(k), k)))
eqZ("2.21a", brute_Z(C, 6), ZC_formula, "(2.20)")
# the route of the exercise: log Z_S = sum_k M_k with M = log 1/(1-x_1); invert
M = R6.scale(R6.log1p(R6.scale(R6.var(1), -1)), -1)
b = R6.add(*[R6.adams(M, k) for k in range(1, 7)])
eqZ("2.21a", b, R6.log(brute_Z(S, 6)), "log Z_S = sum_k M_k")
a = R6.add(*[R6.scale(R6.adams(b, k), Fraction(mobius(k), k)) for k in range(1, 7)])
eqZ("2.21a", a, ZC_formula, "Moebius route")
N = 14
rhs = [Fraction(0)] * (N + 1)
for k in range(1, N + 1):
    for m in range(1, N // k + 1):
        rhs[k * m] += Fraction(phi(k), k) / m
ok("2.21b", rhs == [Fraction(0)] + [Fraction(1)] * N)

# =============================================================== §7  Ex. 2.22: connected parts


def graph_to_EGc(s, U):
    comps = []
    left = set(U)
    while left:
        x = min(left)
        comp, todo = {x}, [x]
        while todo:
            y = todo.pop()
            for e in s:
                if y in e:
                    for z in e:
                        if z not in comp:
                            comp.add(z)
                            todo.append(z)
        comps.append(frozenset(comp))
        left -= comp
    lt = (lambda e, b: e < b) if MUT == "graph" else (lambda e, b: e <= b)
    pi = frozenset(comps)
    return (pi, pi, frozenset((b, frozenset(e for e in s if lt(e, b))) for b in pi))


for n in range(6):
    add_checks("2.22", iso_check(Graph, Comp(E, ConnGraph), graph_to_EGc, n))

R5 = Ring(5)
ZG, ZGc = brute_Z(Graph, 5), brute_Z(ConnGraph, 5)
logs = R5.log(ZG)
ZGc_formula = R5.add(*[R5.scale(R5.adams(logs, k), Fraction(mobius(k), k)) for k in range(1, 6)])
eqZ("2.22c", ZGc, ZGc_formula, "Z_{F^c} = sum mu(k)/k log Z_F(x_k, ...)")
eqZ("2.22c", ZG, R5.exp(R5.add(*[R5.scale(R5.adams(ZGc, k), Fraction(1, k)) for k in range(1, 6)])), "Ex. 2.20 c")
# a) and b) are the specialisations
egfG = R5.spec_egf(ZG)
egfGc = R5.spec_egf(ZGc)
ok("2.22a", [c * factorial(n) for n, c in enumerate(egfG)] == [1, 1, 2, 8, 64, 1024])
ok("2.22a", [c * factorial(n) for n, c in enumerate(egfGc)] == [0, 1, 1, 4, 38, 728])


def series_log(f):
    N = len(f) - 1
    g = [Fraction(0)] + f[1:]
    out, term = [Fraction(0)] * (N + 1), [Fraction(1)] + [Fraction(0)] * N
    for m in range(1, N + 1):
        term = [sum(term[j] * g[i - j] for j in range(i + 1)) for i in range(N + 1)]
        out = [o + Fraction((-1) ** (m + 1), m) * t for o, t in zip(out, term)]
    return out


ok("2.22a", series_log(egfG) == egfGc)
tG, tGc = R5.spec_types(ZG), R5.spec_types(ZGc)
ok("2.22b", [int(c) for c in tG] == [1, 1, 2, 4, 11, 34] and [int(c) for c in tGc] == [0, 1, 1, 2, 6, 21])
lt = series_log(tG)
rhs = [Fraction(0)] * 6
for k in range(1, 6):
    for d in range(6):
        if d * k <= 5:
            rhs[d * k] += Fraction(mobius(k), k) * lt[d]
ok("2.22b", rhs == tGc)

# =============================================================== §8  Ex. 2.24: odd octopuses
OctOdd = Comp(C, Lodd)


def lucas(n):
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


for n in range(1, 7):
    ok("2.24a", len(OctOdd.on(n)) == factorial(n - 1) * (lucas(n) + (-1) ** (n + 1) - (MUT != "lucas")), f"n={n}")
R6 = Ring(6)
ZOO = {}
for k in range(1, 7):
    num = R6.add(R6.const(1), R6.scale(R6.pow(R6.var(k), 2), -1))                  # 1 - x_k^2
    den = R6.add(num, R6.scale(R6.var(k), -1))                                       # 1 - x_k - x_k^2
    ZOO = R6.add(ZOO, R6.scale(R6.add(R6.log(num), R6.scale(R6.log(den), -1)), Fraction(phi(k), k)))
eqZ("2.24b", brute_Z(OctOdd, 6), ZOO, "Z of odd-tentacle octopuses")

# =============================================================== §9  Ex. 2.25, 2.26: families F(G_n)


def restrict_card(G_, n):
    return Restrict(G_, lambda s, U, n=n: len(U) == n, f"{G_.name}_{n}")


# a) counterexample: F = 1 (or E), G = X: F(G_n)[empty] is non-empty for every n
for F_ in [ONE, E, S]:
    ok("2.25a", all(len(Comp(F_, restrict_card(Eplus, n)).on(0)) == 1 for n in range(1, 12)))
# with F(0) = 0, F(G_n)[U] is empty for n > |U|
for F_ in [C, Eplus, Lplus]:
    for m in range(5):
        for n in range(m + 1, 7):
            ok("2.25a", len(Comp(F_, restrict_card(Eplus, n)).on(m)) == 0)

# b) Oct_reg = sum_n C(X^n): series i-iii
N = 6
octreg_counts = [sum(len(Comp(C, Lk(n)).on(m)) for n in range(1, m + 1)) for m in range(N + 1)]
ok("2.25b", [Fraction(c, factorial(m)) for m, c in enumerate(octreg_counts)] ==
   [Fraction(0)] + [Fraction(sum(divisors(m)), m) for m in range(1, N + 1)])
R6 = Ring(6)
ZOR_brute = {}
for n in range(1, 7):
    ZOR_brute = R6.add(ZOR_brute, brute_Z(Comp(C, Lk(n)), 6))
ok("2.25b", [int(c) for c in R6.spec_types(ZOR_brute)] == [0] + [len(divisors(m)) for m in range(1, 7)])
ZOR = {}
for k in range(1, 7):
    for n in range(1, 7):
        ZOR = R6.add(ZOR, R6.scale(R6.log1p(R6.scale(R6.pow(R6.var(k), n), -1)), Fraction(-phi(k), k)))
eqZ("2.25b", ZOR_brute, ZOR, "Z_Octreg")

# c) Cha = (1 + X)(1 + sum_n E2(X^n)): isomorphism and series


OnePlusX = Sum(ONE, X)


def sum_over_n(make, name):
    def structs(U):
        out = []
        for n in range(1, len(U) + 1):
            out += [(n, s) for s in make(n).structs(U)]
        return out
    return Species(name, structs, lambda s, sig: (s[0], make(s[0]).transport(s[1], sig)))


E2Xn = sum_over_n(lambda n: Comp(Ek(2), Lk(n)), "sum E2(X^n)")
OnePlusE2 = Sum(ONE, E2Xn)
ChaRHS = Prod(OnePlusX, OnePlusE2)


def cha_iso(s, U):
    """Cut a chain at its middle: the middle point (odd length) is the X factor, and the two
    halves, each read from its outer end inwards, form an unordered pair of n-lists."""
    t = min(s, key=key)
    m, h = len(t), len(t) // 2
    mid = frozenset(t[h:m - h])
    a = (1, mid) if mid else (0, frozenset())
    if m <= 1:
        return (mid, a, (0, frozenset()))
    left, right = t[:h], t[m - h:][::-1]
    Bl, Br = frozenset(left), frozenset(right)
    pi = frozenset([Bl, Br])
    return (mid, a, (1, (h, (pi, pi, frozenset([(Bl, left), (Br, right)])))))


for n in range(7):
    add_checks("2.25c", iso_check(Cha, ChaRHS, cha_iso, n))
ZCha_brute = brute_Z(Cha, 6)
x1, x2 = R6.var(1), R6.var(2)
geo = lambda p: R6.inv(R6.add(R6.const(1), R6.scale(p, -1)))
inner = R6.add(R6.mul(R6.pow(x1, 2), geo(R6.pow(x1, 2))), R6.mul(x2, geo(x2)))
ZCha = R6.mul(R6.add(R6.const(1), x1), R6.add(R6.const(1), R6.scale(inner, Fraction(1, 2))))
if MUT == "cha-x2":
    ZCha = R6.mul(R6.add(R6.const(1), x1), R6.add(R6.const(1), R6.scale(R6.mul(R6.pow(x1, 2), geo(R6.pow(x1, 2))), 1)))
eqZ("2.25c", ZCha_brute, ZCha, "Z_Cha")
ok("2.25c", [int(c) for c in R6.spec_types(ZCha)] == [1] * 7)
ok("2.25c", [c * factorial(n) for n, c in enumerate(R6.spec_egf(ZCha))] == [1, 1, 1, 3, 12, 60, 360])

# 2.26: prod_n F(G_n) with F(0) = 1: brute force on the description vs the series product
def prod_family(F_, G_, U):
    """Pi_n F(G_n)-structures: a partition of U, a G-structure per block, and for each block size
    n an F-structure on the set of blocks of size n (on the empty set when there are none)."""
    assert len(F_.on(0)) == 1, "F(0) = 1"
    out = []
    for pi in set_partitions(U):
        blocks = srt(pi)
        gs = [G_.structs(b) for b in blocks]
        if any(not g for g in gs):
            continue
        sizes = sorted({len(b) for b in pi})
        fstructs = [F_.structs(frozenset(b for b in pi if len(b) == n)) for n in sizes]
        if any(not f for f in fstructs):
            continue
        for gch in product(*gs):
            for fch in product(*fstructs):
                out.append((pi, frozenset(zip(sizes, fch)), frozenset(zip(blocks, gch))))
    return out


for F_, G_ in [(L, Eplus), (S, C), (E, Lplus), (Cha, Eplus)]:
    N = 6
    ser = [Fraction(1)] + [Fraction(0)] * N
    for n in range(1, N + 1):
        gn = [Fraction(0)] * (N + 1)
        gn[n] = Fraction(len(G_.on(n)), factorial(n))
        ser = [sum(ser[j] * t[i - j] for j in range(i + 1)) for i, t in
               [(i, egf_compose(egf(F_, N), gn)) for i in range(N + 1)]]
    for m in range(N + 1):
        ok("2.26", Fraction(len(prod_family(F_, G_, U_(m))), factorial(m)) == ser[m], f"{F_.name},{G_.name},{m}")
# Ex. 2.9's literal definition: if F(0) = 0, every Pi_n F(G_n)-structure needs s_n in F(G_n)[empty]
# = F[empty] = empty for the infinitely many n with U_n empty, so there are none (a finite set):
# the family is multiplicable with product 0. If F(0) >= 2 the empty set alone carries infinitely many.
ok("2.26", len(Eplus.on(0)) == 0 and len(Sum(ONE, ONE).on(0)) == 2)

# =============================================================== §10 Ex. 2.28: reduced posets


def red_compose_to_ord(t, U):
    """Red(L+)-structure (pi, reduced order on blocks, a chain per block) -> order on U."""
    pi, P, gamma = t
    g = dict(gamma)
    rel = set()
    for b in pi:
        ch = g[b]
        for i in range(len(ch)):
            for j in range(i + 1, len(ch)):
                rel.add((ch[i], ch[j]))
    for b1, b2 in P:
        for x in b1:
            for y in b2:
                rel.add((x, y))
    return frozenset(rel)


for n in range(6):
    comp = Comp(Red, Lplus)
    imgs = [red_compose_to_ord(t, U_(n)) for t in comp.on(n)]
    ords = Ord.on(n)
    ok("2.28a", len(set(imgs)) == len(imgs) == len(ords) and set(imgs) == set(ords), f"n={n}")
    if n <= 4:
        for sig in perms(n):
            for t, im in zip(comp.on(n), imgs):
                ok("2.28a", red_compose_to_ord(comp.transport(t, sig), U_(n)) == Ord.transport(im, sig))
ok("2.28a", [len(Ord.on(n)) for n in range(6)] == [1, 1, 3, 19, 219, 4231])
R5 = Ring(5)
ZOrd, ZRed = brute_Z(Ord, 5), brute_Z(Red, 5)
# Ord = Red(L+) in series, and the inverse form iii) Z_Red = Z_Ord(x_1/(1+x_1), x_2/(1+x_2), ...)
eqZ("2.28a", ZOrd, R5.pleth(ZRed, R5.mul(R5.var(1), R5.inv(R5.add(R5.const(1), R5.scale(R5.var(1), -1))))))
sub = lambda k: R5.mul(R5.var(k), R5.inv(R5.add(R5.const(1), R5.var(k))))
if MUT == "red-sign":
    sub = lambda k: R5.mul(R5.var(k), R5.inv(R5.add(R5.const(1), R5.scale(R5.var(k), -1))))
eqZ("2.28b-iii", ZRed, R5.subst(ZOrd, sub), "Z_Red = Z_Ord(x_k/(1+x_k))")
redt = R5.spec_types(ZRed)
ordt = R5.spec_types(ZOrd)
ok("2.28b-ii", [int(c) for c in ordt] == [1, 1, 2, 5, 16, 63])
ok("2.28b-ii", redt == R5.spec_types(R5.subst(ZOrd, sub)))
rede = R5.spec_egf(ZRed)
ok("2.28b-i", rede == R5.spec_egf(R5.subst(ZOrd, sub)))
ok("2.28b", [len(Red.on(n)) for n in range(6)] == [c * factorial(n) for n, c in enumerate(rede)])
print("reduced posets, labelled n = 0..5:", [len(Red.on(n)) for n in range(6)],
      "unlabelled:", [int(c) for c in redt])

# =============================================================== §11 Ex. 2.29: set successor


def succ(U):
    return U | {U}


def deriv_by_successor(F_):
    def structs(U):
        Up = succ(U)
        assert len(Up) == len(U) + 1
        return F_.structs(Up)

    def transport(s, sig):
        U = frozenset(sig)
        V = frozenset(sig.values())
        sp = dict(sig)
        sp[U] = V if MUT != "succ" else U  # the canonical extension sends *_U = U to *_V = V
        return F_.transport(s, sp)
    return Species(F_.name + "'", structs, transport)


for F_ in [L, C, E, Par, Cha]:
    D = deriv_by_successor(F_)
    for n in range(5):
        add_checks("2.29", functorial_check(D, n) if n <= 3 else 0)
        ok("2.29", len(D.on(n)) == len(F_.on(n + 1)))
        ok("2.29", U_(n) not in U_(n))
# transport between different sets: U = {1,2,3} -> V = {4,5,6} -> W = {7,8,9}
import itertools
for F_ in [L, C, Cha]:
    D = deriv_by_successor(F_)
    U3, V3, W3 = frozenset({1, 2, 3}), frozenset({4, 5, 6}), frozenset({7, 8, 9})
    for img1 in itertools.permutations(srt(V3)):
        s1 = dict(zip(srt(U3), img1))
        for img2 in itertools.permutations(srt(W3)):
            s2 = dict(zip(srt(V3), img2))
            for st in D.structs(U3):
                try:
                    good = D.transport(D.transport(st, s1), s2) == D.transport(st, compose(s2, s1))
                    good = good and D.transport(st, s1) in set(D.structs(V3))
                except KeyError:
                    good = False
                ok("2.29", good, "successor transport between different sets")
# F'(x) = d/dx F(x) on the EGF of C: |C'[n]| = n! means C'(x) = 1/(1-x)
ok("2.29", [len(deriv_by_successor(C).on(n)) for n in range(5)] == [factorial(n) for n in range(5)])

# =============================================================== report
total = sum(COUNT.values())
for k in COUNT:
    print(f"{k:12s} {COUNT[k]}")
print(f"total {total} checks, 0 failures" + (f" (mutation {MUT} NOT detected)" if MUT else ""))
if MUT:
    sys.exit(1)
