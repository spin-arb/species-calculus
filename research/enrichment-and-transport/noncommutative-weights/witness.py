#!/usr/bin/env python3
"""Finite checks for library/laws/noncommutative-weights.md.

Weights live in the free algebra Q<a, b, c> (noncommutative polynomials,
represented as dicts word -> Fraction).  A series is a list of such
polynomials, entry n being the *ordinary* coefficient of x^n (x central).
Brute-force sides enumerate set partitions and structures directly; series
sides are computed by algebra in Q<a,b,c>[[x]].  The two are never derived
from one another.  Run: python3 witness.py   (exit status 0 iff all pass)
"""
from fractions import Fraction
from itertools import permutations, product
from math import factorial, comb
import random
import sys

N = 6  # truncation order for series and brute force

# ---------- noncommutative polynomials ----------

def P(*words, coef=1):
    out = {}
    for w in words:
        key = tuple(w)
        out[key] = out.get(key, Fraction(0)) + Fraction(coef)
    return {k: v for k, v in out.items() if v}

ONE = {(): Fraction(1)}
ZERO = {}

def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Fraction(0)) + v
    return {k: v for k, v in r.items() if v}

def pscale(p, c):
    c = Fraction(c)
    return {k: v * c for k, v in p.items() if v * c}

def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = k1 + k2
            r[k] = r.get(k, Fraction(0)) + v1 * v2
    return {k: v for k, v in r.items() if v}

def psum(ps):
    r = {}
    for p in ps:
        r = padd(r, p)
    return r

def pprod(ps):
    r = ONE
    for p in ps:
        r = pmul(r, p)
    return r

def show(p):
    if not p:
        return "0"
    return " + ".join(f"{v}*{''.join(k) or '1'}" for k, v in sorted(p.items()))

# ---------- series in x (x central), ordinary coefficients ----------

def s_zero():
    return [ZERO] * (N + 1)

def s_add(f, g):
    return [padd(a, b) for a, b in zip(f, g)]

def s_sub(f, g):
    return [padd(a, pscale(b, -1)) for a, b in zip(f, g)]

def s_scale(f, c):
    return [pscale(a, c) for a in f]

def s_mul(f, g):
    out = []
    for n in range(N + 1):
        out.append(psum(pmul(f[i], g[n - i]) for i in range(n + 1)))
    return out

def s_deriv(f):
    return [pscale(f[n + 1], n + 1) for n in range(N)] + [ZERO]

def s_integ(f):
    return [ZERO] + [pscale(f[n], Fraction(1, n + 1)) for n in range(N)]

def s_pow(f, k):
    r = [ONE] + [ZERO] * N
    for _ in range(k):
        r = s_mul(r, f)
    return r

def s_inv(f):
    """Two-sided inverse of a series with constant term 1."""
    assert f[0] == ONE
    g = [ONE] + [ZERO] * N
    for n in range(1, N + 1):
        g[n] = pscale(psum(pmul(f[i], g[n - i]) for i in range(1, n + 1)), -1)
    return g

def s_exp(f):
    assert f[0] == ZERO
    r = s_zero()
    for k in range(N + 1):
        r = s_add(r, s_scale(s_pow(f, k), Fraction(1, factorial(k))))
    return r

def s_ordered_exp(a, side):
    """Solve Y' = A Y (side='left') or Y' = Y A (side='right'), Y(0) = 1, by Picard iteration."""
    y = [ONE] + [ZERO] * N
    for _ in range(N + 1):
        rhs = s_mul(a, y) if side == "left" else s_mul(y, a)
        y = s_add([ONE] + [ZERO] * N, s_integ(rhs))
    return y

def egf_coeff(f, n):
    """|F[n]|_w = n! * [x^n] F(x)."""
    return pscale(f[n], factorial(n))

def series_from_inventories(inv):
    return [pscale(inv[n], Fraction(1, factorial(n))) for n in range(N + 1)]

# ---------- combinatorics ----------

def set_partitions(elems):
    elems = list(elems)
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

# number of unweighted structures on a k-set
COUNT = {
    "E": lambda k: 1,
    "L": lambda k: factorial(k),
    "C": lambda k: factorial(k - 1) if k >= 1 else 0,
}

def inner_inventory(spec, k):
    """spec: list of (kind, size, weight-poly); inventory |G[k-set]|_v."""
    return psum(pscale(w, COUNT[kind](k)) for kind, size, w in spec if size == k)

def inner_series(spec):
    return series_from_inventories([inner_inventory(spec, n) for n in range(N + 1)])

FAILS = []
NCHECK = [0]

def check(name, ok, detail=""):
    NCHECK[0] += 1
    status = "ok " if ok else "FAIL"
    print(f"[{status}] {name}" + (f"  ({detail})" if detail else ""))
    if not ok:
        FAILS.append(name)

a, b, c = P("a"), P("b"), P("c")

# G = X_a + E_2 weighted b (+ C_3 weighted c): g_1 = a, g_2 = b, g_3 = 2c
G_SPEC = [("E", 1, a), ("E", 2, b), ("C", 3, c)]
G = inner_series(G_SPEC)

# ---------- §2 sum and product keep their laws, with order ----------

def brute_product(f_inv, g_inv, n):
    tot = ZERO
    for mask in range(1 << n):
        k = bin(mask).count("1")
        tot = padd(tot, pmul(f_inv(k), g_inv(n - k)))
    return tot

F_SPEC = [("L", 1, c), ("E", 2, P("a", "b")), ("C", 3, a)]
for n in range(N + 1):
    lhs = brute_product(lambda k: inner_inventory(F_SPEC, k), lambda k: inner_inventory(G_SPEC, k), n)
    rhs = egf_coeff(s_mul(inner_series(F_SPEC), G), n)
    check(f"§2 product law (F.G)_w(x) = F_w(x) G_v(x), n={n}", lhs == rhs)

xa = inner_series([("E", 1, a)])
xb = inner_series([("E", 1, b)])
ab_inv = egf_coeff(s_mul(xa, xb), 2)
ba_inv = egf_coeff(s_mul(xb, xa), 2)
check("§2 X_a.X_b and X_b.X_a have inventories 2ab != 2ba on a 2-set",
      ab_inv == P("ab", coef=2) and ba_inv == P("ba", coef=2) and ab_inv != ba_inv,
      f"{show(ab_inv)} vs {show(ba_inv)}")

# derivative: |F'[n]| = |F[n+1]| and series law
for n in range(N):
    check(f"§2 derivative law F'_w(x) = d/dx F_w(x), n={n}",
          inner_inventory(G_SPEC, n + 1) == egf_coeff(s_deriv(G), n))

# ---------- §3 substitution: the unordered product ----------

def comp_inventory(n, f_count, order, spec=G_SPEC, f_weight=ONE):
    """Inventory of F o G on [n] with block weights multiplied in the given order.
    order: 'min' (increasing minima), 'min-desc', 'sym' (average over all block orders)."""
    tot = ZERO
    for part in set_partitions(range(1, n + 1)):
        k = len(part)
        fk = f_count(k)
        if fk == 0:
            continue
        if order == "sym":
            ws = [inner_inventory(spec, len(B)) for B in part]
            avg = pscale(psum(pprod(perm) for perm in permutations(ws)), Fraction(1, factorial(k)))
            term = avg
        else:
            blocks = sorted(part, key=min, reverse=(order == "min-desc"))
            term = pprod(inner_inventory(spec, len(B)) for B in blocks)
        tot = padd(tot, pscale(pmul(f_weight, term), fk))
    return tot

# exact symmetrisation theorem: F unweighted, weight w(f) * Sym(block weights) gives F(G(x))
for fname in ["E", "L", "C"]:
    fser = series_from_inventories([P("", coef=COUNT[fname](k)) if COUNT[fname](k) else ZERO for k in range(N + 1)])
    # F(G(x)) = sum_k |F[k]|/k! G^k
    fg = s_zero()
    for k in range(N + 1):
        fg = s_add(fg, s_scale(s_pow(G, k), Fraction(COUNT[fname](k), factorial(k))))
    for n in range(N + 1):
        check(f"§3 symmetrised weights realise F(G(x)), F={fname}, n={n}",
              comp_inventory(n, COUNT[fname], "sym") == egf_coeff(fg, n))

# obstruction: E o (X_a + X_b) on a 2-set; every transport-invariant ordered weighting
def obstruction_n2():
    # structures on {1,2}: blocks {1},{2} with kinds k1,k2 in {a,b}
    structs = [(k1, k2) for k1 in "ab" for k2 in "ab"]
    swap = {(k1, k2): (k2, k1) for k1, k2 in structs}
    results = set()
    for orders in product([0, 1], repeat=len(structs)):
        weight = {}
        for (s, o) in zip(structs, orders):
            word = (s[0], s[1]) if o == 0 else (s[1], s[0])  # order blocks 1,2 or 2,1
            weight[s] = word
        if all(weight[s] == weight[swap[s]] for s in structs):  # transport-invariant
            inv = psum(P("".join(weight[s])) for s in structs)
            results.add(tuple(sorted(inv.items())))
    return results

expg = s_exp(s_add(xa, xb))
target = egf_coeff(expg, 2)
res = obstruction_n2()
check("§3 no transport-invariant ordered weighting of E o (X_a+X_b) on [2] has inventory (a+b)^2",
      len(res) == 2 and all(dict(r) != target for r in res),
      f"invariant weightings give {[show(dict(r)) for r in res]}; exp gives {show(target)}")

# naturally ordered outer species: L o G with list order = sum G^k = (1 - G)^{-1}
def brute_list_comp(n, spec=G_SPEC):
    tot = ZERO
    for part in set_partitions(range(1, n + 1)):
        for perm in permutations(part):
            tot = padd(tot, pprod(inner_inventory(spec, len(B)) for B in perm))
    return tot

geo = s_inv(s_sub([ONE] + [ZERO] * N, G))
for n in range(N + 1):
    check(f"§3 list-ordered L o G = (1 - G)^-1, n={n}", brute_list_comp(n) == egf_coeff(geo, n))

# no natural transformation C_3 -> L on a 3-set (cycles have a nontrivial automorphism)
def no_natural_map_C3_to_L():
    pts = (1, 2, 3)
    orders = list(permutations(pts))
    def canon_cycle(t):
        i = t.index(min(t))
        return t[i:] + t[:i]
    cycles = sorted({canon_cycle(t) for t in orders})
    perms = list(permutations(pts))
    def act_order(s, o):
        return tuple(s[p - 1] for p in o)
    def act_cycle(s, cyc):
        return canon_cycle(tuple(s[p - 1] for p in cyc))
    found = 0
    for choice in product(orders, repeat=len(cycles)):
        alpha = dict(zip(cycles, choice))
        if all(alpha[act_cycle(s, cy)] == act_order(s, alpha[cy]) for s in perms for cy in cycles):
            found += 1
    return found, len(orders) ** len(cycles)

found, tried = no_natural_map_C3_to_L()
check("§3 no equivariant map C[3] -> L[3]", found == 0, f"{tried} maps tried")

# ---------- §4 ordered labels: minimum-ordered substitution ----------

gprime = s_deriv(G)
y_left = s_ordered_exp(gprime, "left")
y_right = s_ordered_exp(gprime, "right")
for n in range(N + 1):
    check(f"§4 E o_min G solves Y' = G'Y, n={n}", comp_inventory(n, COUNT["E"], "min") == egf_coeff(y_left, n))
    check(f"§4 E o_min-desc G solves Y' = YG', n={n}", comp_inventory(n, COUNT["E"], "min-desc") == egf_coeff(y_right, n))

# the exact third-order discrepancy for G = a x + b x^2/2
G2 = inner_series([("E", 1, a), ("E", 2, b)])
y3 = comp_inventory(3, COUNT["E"], "min", spec=[("E", 1, a), ("E", 2, b)])
e3 = egf_coeff(s_exp(G2), 3)
check("§4 n=3: E o_min G = aaa + ab + 2ba, exp(G) = aaa + 3/2(ab+ba)",
      y3 == padd(P("aaa", "ab"), P("ba", coef=2)) and e3 == padd(P("aaa"), P("ab", "ba", coef=Fraction(3, 2))),
      f"{show(y3)} | {show(e3)}")
check("§4 n=3 difference is half the commutator ba - ab", padd(y3, pscale(e3, -1)) == padd(P("ba", coef=Fraction(1, 2)), P("ab", coef=Fraction(-1, 2))))

# Magnus first correction: log of the ordered exponential to order x^3
def s_log(y):
    u = s_sub(y, [ONE] + [ZERO] * N)
    r = s_zero()
    for k in range(1, N + 1):
        r = s_add(r, s_scale(s_pow(u, k), Fraction((-1) ** (k + 1), k)))
    return r

omega = s_log(y_left)
comm = s_sub(s_mul(gprime, G), s_mul(G, gprime))  # [G', G]
magnus2 = s_add(G, s_scale(s_integ(comm), Fraction(1, 2)))
check("§4 log Y = G + (1/2) int [G', G] through order x^3",
      all(omega[n] == magnus2[n] for n in range(4)))
check("§4 ...and the two-term truncation fails at some order <= N (higher Magnus terms exist)",
      any(omega[n] != magnus2[n] for n in range(4, N + 1)))

# the average of the left and right ordered exponentials is not exp(G)
avg = s_scale(s_add(y_left, y_right), Fraction(1, 2))
eg = s_exp(G)
first_diff = next((n for n in range(N + 1) if avg[n] != eg[n]), None)
check("§4 (left + right)/2 is not exp(G): for this G they agree through n=4 and differ at n=5",
      first_diff == 5, f"first difference at n={first_diff}")

# commuting case: if G's coefficients commute, ordered = symmetrised
Gc = inner_series([("E", 1, a), ("E", 2, P("aa")), ("C", 3, P("aaa"))])
check("§4 coefficients in Q[a] (commuting): Y_left = Y_right = exp(G)",
      s_ordered_exp(s_deriv(Gc), "left") == s_exp(Gc) == s_ordered_exp(s_deriv(Gc), "right"))

# chain rule for o_min with unweighted F: (F o_min G)' = G' (F' o_min G)
for fname in ["E", "L", "C"]:
    fc = COUNT[fname]
    fprime = lambda k, fc=fc: fc(k + 1)
    comp = series_from_inventories([comp_inventory(n, fc, "min") for n in range(N + 1)])
    compd = series_from_inventories([comp_inventory(n, fprime, "min") for n in range(N + 1)])
    lhs = s_deriv(comp)
    rhs = s_mul(gprime, compd)
    check(f"§4 (F o_min G)' = G'.(F' o_min G), F={fname}", all(lhs[n] == rhs[n] for n in range(N)))

# with a noncentral outer weight the one-sided rule fails
fw = P("c")
comp = series_from_inventories([comp_inventory(n, COUNT["E"], "min", f_weight=fw) for n in range(N + 1)])
compd = series_from_inventories([comp_inventory(n, COUNT["E"], "min", f_weight=fw) for n in range(N + 1)])
lhs = s_deriv(comp)
rhs = s_mul(gprime, compd)
check("§4 outer weight c (not central): (E_c o_min G)' != G'.(E_c o_min G)", any(lhs[n] != rhs[n] for n in range(N)))
check("§4 ...but (E_c o_min G)' = c.G'.(E o_min G)",
      all(lhs[n] == s_mul([fw] + [ZERO] * N, s_mul(gprime, y_left))[n] for n in range(N)))

# ---------- §5 derivative of list-ordered substitution: two-sided contexts ----------

def brute_list_comp_derivative(n, spec=G_SPEC):
    """Structures of (L o G)' on [n]: ordered partitions of [n] + {*}; weight computed two ways:
    directly, and as the context (left product, right product) acting on the *-block weight."""
    tot_direct, tot_context = ZERO, ZERO
    for part in set_partitions(["*"] + list(range(1, n + 1))):
        for perm in permutations(part):
            ws = [inner_inventory(spec, len(B)) for B in perm]
            tot_direct = padd(tot_direct, pprod(ws))
            i = next(j for j, B in enumerate(perm) if "*" in B)
            left, right = pprod(ws[:i]), pprod(ws[i + 1:])
            tot_context = padd(tot_context, pmul(pmul(left, ws[i]), right))
    return tot_direct, tot_context

two_sided = s_zero()
for k in range(1, N + 1):
    for i in range(k):
        two_sided = s_add(two_sided, s_mul(s_mul(s_pow(G, i), gprime), s_pow(G, k - 1 - i)))
for n in range(N):
    d, ctx = brute_list_comp_derivative(n)
    check(f"§5 (L o G)' = sum_i G^i G' G^(k-1-i) via contexts, n={n}", d == ctx == egf_coeff(two_sided, n))

# naive chain rule fails: d/dx G^2 != 2 G G' and != 2 G' G
G2s = s_pow(G2, 2)
d = s_deriv(G2s)
check("§5 d/dx G^2 = G'G + GG' but != 2GG' and != 2G'G",
      d == s_add(s_mul(s_deriv(G2), G2), s_mul(G2, s_deriv(G2)))
      and d != s_scale(s_mul(G2, s_deriv(G2)), 2) and d != s_scale(s_mul(s_deriv(G2), G2), 2))
check("§5 d/dx (1-G)^-1 = Y G' Y with Y = (1-G)^-1",
      s_deriv(geo)[:N] == s_mul(s_mul(geo, gprime), geo)[:N])

# ---------- §6 inverses ----------

rec = s_integ(s_mul(s_deriv(y_left), s_inv(y_left)))
check("§6 G = int Y' Y^-1 recovers G from the min-ordered composite", rec[:N] == G[:N])
rec_r = s_integ(s_mul(s_inv(y_right), s_deriv(y_right)))
check("§6 G = int Y^-1 Y' recovers G from the min-desc composite", rec_r[:N] == G[:N])
check("§6 G = 1 - Y^-1 recovers G from L o G", s_sub([ONE] + [ZERO] * N, s_inv(geo)) == G)
check("§6 log Y_left != G (the commutative inverse fails)", s_log(y_left) != G)

# random inner species
random.seed(20261206)
for trial in range(5):
    spec = [(random.choice("ELC"), random.randint(1, 4), P("".join(random.choice("ab") for _ in range(random.randint(1, 2)))))
            for _ in range(3)]
    Gr = inner_series(spec)
    yl = s_ordered_exp(s_deriv(Gr), "left")
    ok = all(comp_inventory(n, COUNT["E"], "min", spec=spec) == egf_coeff(yl, n) for n in range(N + 1))
    rec = s_integ(s_mul(s_deriv(yl), s_inv(yl)))
    check(f"§4/§6 random G #{trial}: Y' = G'Y brute force and inversion", ok and rec[:N] == Gr[:N])

print(f"\n{NCHECK[0]} checks, {len(FAILS)} failed; truncation N={N}")
sys.exit(1 if FAILS else 0)
