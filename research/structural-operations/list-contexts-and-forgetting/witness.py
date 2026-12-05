"""Finite witnesses for the list-contexts-and-forgetting investigation.

Standard library only; run `python3 witness.py`. Every check is finite and can refute a claimed
statement; none proves one. Ranges are printed with each result. The general arguments are in
library/constructions/one-hole-word-contexts.md and library/laws/differentiation-and-forgetting.md.
"""

import itertools
import random
from collections import Counter
from fractions import Fraction
from math import factorial

OK = []


def check(name, cond, detail=""):
    if not cond:
        raise SystemExit(f"FAILED: {name} {detail}")
    OK.append(name)
    print(f"ok  {name}{(' — ' + detail) if detail else ''}")


def words(alphabet, maxlen):
    for n in range(maxlen + 1):
        for w in itertools.product(alphabet, repeat=n):
            yield "".join(w)


# 1. L' = L.L on labelled sets: forward/inverse and naturality --------------------------------
STAR = "*"


def L(U):
    return [tuple(p) for p in itertools.permutations(list(U))]


def fwd(order):  # linear order on U + {*} -> (left order, right order)
    i = order.index(STAR)
    return order[:i], order[i + 1:]


def inv(pair):
    return pair[0] + (STAR,) + pair[1]


def LL(U):
    out = []
    for k in range(len(U) + 1):
        for left in itertools.combinations(U, k):
            right = [u for u in U if u not in left]
            for lo in itertools.permutations(left):
                for ro in itertools.permutations(right):
                    out.append((tuple(lo), tuple(ro)))
    return out


for n in range(0, 6):
    U = list(range(1, n + 1))
    dom = L(U + [STAR])
    cod = LL(U)
    images = [fwd(s) for s in dom]
    check(f"L'[U] -> (L.L)[U] bijective, |U|={n}", sorted(images, key=repr) == sorted(cod, key=repr) and len(set(images)) == len(images)
          and all(inv(fwd(s)) == s for s in dom) and all(fwd(inv(p)) == p for p in cod),
          f"{len(dom)} structures")
    if n <= 4:
        nat = True
        for perm in itertools.permutations(U):
            sigma = dict(zip(U, perm))
            sp = dict(sigma, **{STAR: STAR})
            for s in dom:
                lhs = fwd(tuple(sp[x] for x in s))
                a, b = fwd(s)
                rhs = (tuple(sigma[x] for x in a), tuple(sigma[x] for x in b))
                nat &= lhs == rhs
        check(f"naturality of L' = L.L under all of S_{n}", nat)

# 2. The context monoid C(M) = M x M^op and its action ------------------------------------------


def cmul(p, q):  # (u,v)*(a,b) = (ua, bv)
    return (p[0] + q[0], q[1] + p[1])


def act(p, x):
    return p[0] + x + p[1]


ctx = [(u, v) for u in words("ab", 2) for v in words("ab", 2)]
check("C(A*) associative with unit (eps,eps), |A|=2, |u|,|v|<=2",
      all(cmul(cmul(p, q), r) == cmul(p, cmul(q, r)) for p in ctx for q in ctx for r in ctx[:9])
      and all(cmul(("", ""), p) == p == cmul(p, ("", "")) for p in ctx))
check("action is a homomorphism: act(p*q, x) = act(p, act(q, x)), |x|<=2",
      all(act(cmul(p, q), x) == act(p, act(q, x)) for p in ctx for q in ctx for x in words("ab", 2)))

# 3. Kernel of the action -----------------------------------------------------------------------


def signature(p, alphabet, maxlen):
    return tuple(act(p, x) for x in words(alphabet, maxlen))


for alphabet in ("ab", "abc"):
    pairs = [(u, v) for u in words(alphabet, 3) for v in words(alphabet, 3) if len(u) + len(v) <= 4]
    sigs = Counter(signature(p, alphabet, 1) for p in pairs)
    check(f"faithful on test words eps and letters, |A|={len(alphabet)}, |u|+|v|<=4",
          max(sigs.values()) == 1, f"{len(pairs)} contexts")

pairs = [(u, v) for u in words("a", 4) for v in words("a", 4)]
classes = {}
for p in pairs:
    classes.setdefault(signature(p, "a", 5), set()).add(len(p[0]) + len(p[1]))
check("one-letter alphabet: two contexts act equally iff |u|+|v| agree (tested on |x|<=5)",
      all(len(s) == 1 for s in classes.values()) and len(classes) == 9)


def compose(p, q):  # permutations as tuples, (p.q)(i) = p(q(i))
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens):
    e = tuple(range(len(gens[0])))
    seen, frontier = {e}, [e]
    while frontier:
        g = frontier.pop()
        for h in gens:
            k = compose(g, h)
            if k not in seen:
                seen.add(k)
                frontier.append(k)
    return sorted(seen)


for name, gens in (("S_3", [(1, 0, 2), (1, 2, 0)]), ("D_4", [(1, 2, 3, 0), (2, 1, 0, 3)]),
                   ("Z_4", [(1, 2, 3, 0)])):
    G = closure(gens)
    centre = [z for z in G if all(compose(z, g) == compose(g, z) for g in G)]
    sig = Counter(tuple(compose(compose(u, x), v) for x in G) for u in G for v in G)
    check(f"group {name}: each action class of C(G) has |Z(G)| elements",
          set(sig.values()) == {len(centre)}, f"|G|={len(G)}, |Z(G)|={len(centre)}")

# 4. Occurrence contexts: ordered product rule, morphism chain rule, abelianisation -------------


def occ(w, a):
    return Counter((w[:i], w[i + 1:]) for i, c in enumerate(w) if c == a)


good = True
for p in words("ab", 3):
    for q in words("ab", 3):
        rhs = Counter({(u, v + q): m for (u, v), m in occ(p, "a").items()})
        rhs.update({(p + u, v): m for (u, v), m in occ(q, "a").items()})
        good &= occ(p + q, "a") == rhs
check("ordered product rule d(pq) = d(p).(1,q) + (p,1).d(q), |p|,|q|<=3", good)

random.seed(1998)
good = True
for _ in range(300):
    h = {c: "".join(random.choice("xy") for _ in range(random.randint(0, 3))) for c in "ab"}
    hw = lambda w: "".join(h[c] for c in w)
    w = "".join(random.choice("ab") for _ in range(random.randint(0, 5)))
    rhs = Counter()
    for a in "ab":
        for (u, v), m in occ(w, a).items():
            for (s, t), m2 in occ(h[a], "x").items():
                rhs[cmul((hw(u), hw(v)), (s, t))] += m * m2
    good &= occ(hw(w), "x") == rhs
check("morphism chain rule d_x h(w) = sum_a C(h)(d_a w) * d_x h(a), 300 random cases", good)

good = all(
    sum(Counter(u + v).get("a", 0) == w.count("a") - 1 for (u, v) in occ(w, "a").elements())
    == w.count("a") for w in words("ab", 5))
check("abelianisation: each context of an a-occurrence has |w|_a - 1 letters a, |w|<=5", good)

# 5. Shared grammars: occurrence context = path product; path copying ---------------------------


def random_slp(rng, nrules):
    rules = {}
    names = ["a", "b"]
    for i in range(nrules):
        rules[f"N{i}"] = (rng.choice(names), rng.choice(names))
        names.append(f"N{i}")
    return rules, names[-1]


def val(rules, s, memo):
    if s not in rules:
        return s
    if s not in memo:
        memo[s] = val(rules, rules[s][0], memo) + val(rules, rules[s][1], memo)
    return memo[s]


def paths(rules, s, memo, ctxt=("", "")):
    if s not in rules:
        yield ctxt, s
        return
    y, z = rules[s]
    yield from paths(rules, y, memo, cmul(ctxt, ("", val(rules, z, memo))))
    yield from paths(rules, z, memo, cmul(ctxt, (val(rules, y, memo), "")))


rng = random.Random(5)
good = True
for _ in range(200):
    rules, start = random_slp(rng, rng.randint(1, 7))
    memo = {}
    w = val(rules, start, memo)
    got = [(c, leaf) for c, leaf in paths(rules, start, memo)]
    good &= [c[0] + leaf + c[1] for c, leaf in got] == [w] * len(w)
    good &= [len(c[0]) for c, _ in got] == list(range(len(w)))
check("grammar: path product of step contexts is the occurrence's context, 200 random SLPs", good)

# 6. Cycle indices, derivatives and forgetting --------------------------------------------------


def cycle_type(perm):
    n, seen, ct = len(perm), set(), [0] * (len(perm) + 1)
    for i in range(n):
        if i not in seen:
            k, j = 0, i
            while j not in seen:
                seen.add(j)
                j = perm[j]
                k += 1
            ct[k] += 1
    return tuple(ct[1:])


def poly_add(P, mono, c):
    P[mono] = P.get(mono, 0) + c
    if P[mono] == 0:
        del P[mono]


def molecular_structures(n, H, U):
    """Structures of X^n/H on the list U: classes {f.h : h in H} of bijections f: [n] -> U."""
    seen, out = set(), []
    for f in itertools.permutations(U):
        if f in seen:
            continue
        cls = frozenset(tuple(f[h[i]] for i in range(n)) for h in H)
        seen |= cls
        out.append(cls)
    return out


def Z_bruteforce(structs_on, n):
    """Degree-n part of Z_F from the definition, fix F[sigma] counted by brute force."""
    U = list(range(n))
    S = structs_on(U)
    Z = {}
    for sigma in itertools.permutations(U):
        fix = sum(1 for s in S if frozenset(tuple(sigma[x] for x in f) for f in s) == s)
        poly_add(Z, cycle_type(sigma) + (0,) * (6 - n), Fraction(fix, factorial(n)))
    return Z


def d1(Z):
    out = {}
    for mono, c in Z.items():
        if mono[0]:
            poly_add(out, (mono[0] - 1,) + mono[1:], c * mono[0])
    return out


def specialise(Z):  # x_1 -> y, x_i -> x^i (i >= 2): monomial (deg_y, deg_x)
    out = {}
    for mono, c in Z.items():
        poly_add(out, (mono[0], sum((i + 2) * e for i, e in enumerate(mono[1:]))), c)
    return out


def types(Z):  # Z(x, x^2, ...) as a dict degree -> count
    out = {}
    for mono, c in Z.items():
        poly_add(out, sum((i + 1) * e for i, e in enumerate(mono)), c)
    return out


def deriv_structs(n, H):
    """F'[U] = F[U + {*}] for F = X^n/H, with * encoded as the extra label 'S'."""
    return lambda U: [frozenset(tuple(x for x in f) for f in s)
                      for s in molecular_structures(n, H, list(U) + ["S"])]


def Z_deriv_bruteforce(n, H):
    m = n - 1
    U = list(range(m))
    S = deriv_structs(n, H)(U)
    Z = {}
    for sigma in itertools.permutations(U):
        sp = dict(zip(U, sigma), S="S")
        fix = sum(1 for s in S if frozenset(tuple(sp[x] for x in f) for f in s) == s)
        poly_add(Z, cycle_type(sigma) + (0,) * (6 - m), Fraction(fix, factorial(m)))
    return Z


E = lambda n: [tuple(range(n))]
SPECIES = {
    "X^2": (2, E(2)),
    "E_2": (2, list(itertools.permutations(range(2)))),
    "C_3": (3, closure([(1, 2, 0)])),
    "X^3": (3, E(3)),
    "C_4": (4, closure([(1, 2, 3, 0)])),
    "X^4/V_4": (4, closure([(1, 0, 3, 2), (2, 3, 0, 1)])),
}
Zs, dZs = {}, {}
for name, (n, H) in SPECIES.items():
    Zs[name] = Z_bruteforce(lambda U, n=n, H=H: molecular_structures(n, H, U), n)
    dZs[name] = Z_deriv_bruteforce(n, H)
    check(f"Prop 1.4.8(c) on {name}: brute-force Z_(F') = d/dx1 Z_F", dZs[name] == d1(Zs[name]))

check("X^2 and E_2: equal type series, unequal derivative type series",
      types(Zs["X^2"]) == types(Zs["E_2"]) and types(dZs["X^2"]) != types(dZs["E_2"]),
      f"{types(dZs['X^2'])} vs {types(dZs['E_2'])}")
check("C_4 and X^4/V_4: unequal cycle index, equal Z(y, x^2, x^3, ...)",
      Zs["C_4"] != Zs["X^4/V_4"] and specialise(Zs["C_4"]) == specialise(Zs["X^4/V_4"]))
three_C3 = {k: 3 * c for k, c in Zs["C_3"].items()}
check("3C_3 and X^3 (Exercise 1.4.24, m=2): equal d/dx1 Z, cycle indices differ by an x1-free term",
      d1(three_C3) == d1(Zs["X^3"]) and all(m[0] == 0 for m in
      set(three_C3) ^ set(Zs["X^3"]) | {k for k in three_C3 if three_C3.get(k) != Zs["X^3"].get(k)}))

for name in ("C_4", "X^4/V_4"):
    n, H = SPECIES[name]
    U = ["p", "q", "r"]
    S = deriv_structs(n, H)(U)
    reps = [[f for f in s if f[0] == "S"] for s in S]
    seqs = [r[0][1:] for r in reps]
    ok = all(len(r) == 1 for r in reps) and sorted(seqs) == sorted(itertools.permutations(U))
    for perm in itertools.permutations(U):
        sp = dict(zip(U, perm), S="S")
        for s, q in zip(S, seqs):
            t = frozenset(tuple(sp[x] for x in f) for f in s)
            tq = [f for f in t if f[0] == "S"][0][1:]
            ok &= tq == tuple(sp[x] for x in q)
    check(f"{name} regular: F' = L_3 via the representative sending 1 to *, natural under S_3", ok)


def types_of_substitution(ZF, Gt, deg):
    """Coefficient of x^deg in Z_F(G~(x), G~(x^2), ...) (bll-1998 Theorem 1.4.2 b), G~ a dict."""
    def series_pow(s, e, k):
        out = {0: 1}
        for _ in range(e):
            nxt = {}
            for d1_, c1 in out.items():
                for d2, c2 in s.items():
                    if d1_ + k * d2 <= deg:
                        nxt[d1_ + k * d2] = nxt.get(d1_ + k * d2, 0) + c1 * c2
            out = nxt
        return out
    total = Fraction(0)
    for mono, c in ZF.items():
        prod = {0: Fraction(1)}
        for i, e in enumerate(mono):
            f = series_pow(Gt, e, i + 1)
            nxt = {}
            for a, ca in prod.items():
                for b, cb in f.items():
                    if a + b <= deg:
                        nxt[a + b] = nxt.get(a + b, 0) + ca * cb
            prod = nxt
        total += c * prod.get(deg, 0)
    return total


G_tilde = {1: 1, 2: 1}  # G = X + X^2: one type in each of sizes 1 and 2
tc = types_of_substitution(Zs["C_4"], G_tilde, 6)
tv = types_of_substitution(Zs["X^4/V_4"], G_tilde, 6)
check("substitution does not descend to Z(y, x^2, ...): C_4(X+X^2) vs (X^4/V_4)(X+X^2), size 6",
      (tc, tv) == (2, 3), f"{tc} vs {tv} isomorphism types")

print(f"{len(OK)} checks passed")
