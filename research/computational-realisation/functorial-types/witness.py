"""Finite checks for funct.py under the frozen rule of log.md (F1-F7).

Run: python3 witness.py [--quick]      (standard library only)
"""
import sys, time, random
from math import factorial, gcd
from itertools import permutations
from collections import Counter
import funct as Fn
import typegen as T
import fixrank as FR

QUICK = "--quick" in sys.argv
LIMIT = 70000
checks, fails = Counter(), []

def ok(tag, cond, info=""):
    checks[tag] += 1
    if not cond:
        fails.append((tag, info))
        if len(fails) < 20: print("FAIL", tag, info)

P, P2 = Fn.pset(), Fn.pset_k(2)
EP = Fn.epoint()
def compo(F, G): return Fn.FComp(F, G)

def zoo():
    A = T.rooted_trees()
    graphs = compo(P, P2)
    return [
        ("graphs P□P2", graphs, 5),
        ("graphs (E·E)□(E2·E) generic", compo(Fn.pset(True), P2), 5),
        ("digraphs w/ loops P□(E•×E•)", compo(P, T.Cart(EP, EP)), 3),
        ("ternary relations P□(E•)^×3", compo(P, T.Cart(EP, T.Cart(EP, EP))), 2),
        ("hypergraphs P□P", compo(P, P), 3),
        ("C□E• (neutral right)", compo(T.C, EP), 5),
        ("E•□C (neutral left)", compo(EP, T.C), 5),
        ("C□P2", compo(T.C, P2), 4),
        ("S□P2", compo(T.S, P2), 4),
        ("L□P2", compo(T.L, P2), 4),
        ("E2□P", compo(T.E_(2), P), 5),
        ("E3□P2", compo(T.E_(3), P2), 5),
        ("X·(P□P2)", T.X * graphs, 5),
        ("(P□P2)'", T.Der(graphs), 4),
        ("(P□P2)•", T.Point(graphs), 4),
        ("(P□P2)×C", T.Cart(graphs, T.C), 4),
        ("P□(P□P2)", compo(P, graphs), 3),
        ("(P□P2)∘(X·E) (outer operand)", graphs(T.X * T.E), 4),
        ("C∘(P2□P) (inner operand)", T.C(compo(P2, P)), 3),
        ("E∘(P2□P) (inner operand)", T.E(compo(P2, P)), 3),
        ("P□A (rooted trees)", compo(P, A), 3),
        ("P□E2(X·E)", compo(P, T.E_(2)(T.X * T.E)), 4),
        ("P□C", compo(P, T.C), 4),
        ("(X+X)□P2", compo(T.X + T.X, P2), 3),
        ("P2□P (pairs of subsets)", compo(P2, P), 3),
    ]

def lab_ok(F, n): return F.count(n) <= LIMIT

def orbits(F, n):
    """Brute-force S_n-orbits of F[[n]] (transposition and n-cycle generate S_n)."""
    U = tuple(range(n))
    structs = F.enum(U)
    idx = {s: i for i, s in enumerate(structs)}
    assert len(idx) == len(structs) == F.count(n)
    gens = []
    if n >= 2:
        t = {i: i for i in U}; t[0], t[1] = 1, 0; gens.append(t)
        gens.append({i: (i + 1) % n for i in U})
    parent = list(range(len(structs)))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for g in gens:
        for i, s in enumerate(structs):
            j = idx[F.transport(s, g)]
            a, b = find(i), find(j)
            if a != b: parent[a] = b
    return structs, idx, [find(i) for i in range(len(structs))]

def perm_of_type(lam, n, rng):
    base = FR.std_perm(lam)
    p = list(range(n)); rng.shuffle(p)
    return {p[x]: p[base[x]] for x in range(n)}

# ------------------------------------------------------------------ F1, F2, F4
def run_zoo(rng):
    for name, F, nmax in zoo():
        for n in range(0, nmax + 1):
            if not lab_ok(F, n): break
            U = tuple(range(n))
            structs, idx, root = orbits(F, n)
            ntypes = len(set(root))
            # labelled ranking: rank∘unrank, naturality
            if F.count(n) <= 4000:
                seen = set()
                for r in range(F.count(n)):
                    s = F.unrank(U, r); seen.add(s)
                    ok("L-rank", F.rank(U, s) == r, (name, n, r))
                ok("L-onto", seen == set(structs), (name, n))
            for lam in FR.partitions(n):
                lam = FR.norm(lam)
                sig = FR.std_perm(lam)
                fixed = [s for s in structs if F.transport(s, sig) == s]
                f = FR.fix_count(F, lam)
                ok("F1-fix", f == len(fixed), (name, n, lam, f, len(fixed)))
                rs = range(f) if f <= 3000 else rng.sample(range(f), 300)
                outs = set()
                for r in rs:
                    s = FR.fix_unrank(F, U, sig, r)
                    outs.add(s)
                    ok("F2-in-fix", s in idx and F.transport(s, sig) == s, (name, n, lam, r))
                    if r % 7 == 0 or f <= 50:
                        for _ in range(2):
                            img = list(range(n)); rng.shuffle(img)
                            tau = {x: ("u", img[x]) for x in U}
                            tU = tuple(tau[x] for x in U)
                            tsig = {tau[x]: tau[sig[x]] for x in U}
                            ok("F2-natural", F.transport(s, tau) == FR.fix_unrank(F, tU, tsig, r), (name, n, lam, r))
                ok("F2-injective", len(outs) == len(rs), (name, n, lam))
            # F4: exact uniformity of types
            tot = FR.type_total(F, n)
            ok("F4-burnside", tot == factorial(n) * ntypes, (name, n, tot, ntypes))
            if tot <= 200000:
                w = FR.type_weights(F, n)
                got = Counter()
                for R in range(tot):
                    got[root[idx[FR.type_unrank(F, n, R, w)]]] += 1
                ok("F4-uniform", len(got) == ntypes and set(got.values()) <= {factorial(n)}, (name, n, ntypes, set(got.values())))
            print(f"  {name:34s} n={n}  |F[n]|={F.count(n):6d}  types={ntypes}", flush=True)

# ------------------------------------------------------------------ F3
def lcm(a, b): return a * b // gcd(a, b)

def src_231(lam, k):
    s = Counter(lam)
    tot = sum(gcd(i, j) * s[i] * s[j] for i in s for j in s if lcm(i, j) == k)
    v2 = tot + 2 * s[2 * k] - 2 * s[k] + (k % 2) * s[k]     # 2 × (2.31)
    assert v2 % 2 == 0; return v2 // 2

def src_231_derivation(lam, k):
    s = Counter(lam)
    tot = sum(gcd(i, j) * s[i] * s[j] for i in s for j in s if lcm(i, j) == k)
    v2 = tot - s[k] + 2 * s[2 * k] - s[k] * (k % 2 == 0)
    assert v2 % 2 == 0; return v2 // 2

def src_232(lam, k):
    s = Counter(lam)
    return sum(gcd(i, j) * s[i] * s[j] for i in s for j in s if lcm(i, j) == k)

def src_233(lam, k, m=3):
    s = Counter(lam); ls = list(s)
    tot = 0
    def rec(t, L, prod, num):
        nonlocal tot
        if t == m:
            if L == k:
                assert num % k == 0; tot += num // k * prod
            return
        for j in ls: rec(t + 1, lcm(L, j), prod * s[j], num * j)
    rec(0, 1, 1, 1)
    return tot

def lemma_248(lam, k):
    """Both sides of (2.35) and (2.36)."""
    s = Counter(lam)
    pw = lambda d: Counter(Fn.power_type(lam, d))
    a_l = sum(Fn.mobius(k // d) * pw(d)[1] ** 2 for d in Fn.divisors(k))
    a_r = k * sum(gcd(i, j) * s[i] * s[j] for i in s for j in s if lcm(i, j) == k)
    b_l = sum(Fn.mobius(k // d) * pw(d)[2] for d in Fn.divisors(k))
    b_r2 = 2 * k * s[2 * k] if k % 2 else k * (2 * s[2 * k] - s[k])
    return a_l == a_r, 2 * b_l == b_r2

def ctype_counts(mu):
    return Counter(mu)

def run_F3():
    inner = [("P2", P2, 7), ("E•×E•", T.Cart(EP, EP), 6), ("(E•)^×3", T.Cart(EP, T.Cart(EP, EP)), 5),
             ("P", P, 7), ("E•", EP, 7), ("C", T.C, 6), ("A", T.rooted_trees(), 5),
             ("E2(X·E)", T.E_(2)(T.X * T.E), 6), ("S", T.S, 5), ("P□P2", compo(P, P2), 4),
             ("E2·E2", T.E_(2) * T.E_(2), 6)]
    for name, G, nmax in inner:
        for n in range(0, nmax + 1):
            if G.count(n) > 20000: break
            for lam in FR.partitions(n):
                ok("F3-2.28", Fn.induced(G, lam) == Fn.direct_induced(G, lam), (name, lam))
    for n in range(0, 13):
        for lam in FR.partitions(n):
            lam = FR.norm(lam)
            m2 = Counter(Fn.induced(P2, lam)); md = Counter(Fn.induced(T.Cart(EP, EP), lam))
            m3 = Counter(Fn.induced(T.Cart(EP, T.Cart(EP, EP)), lam)) if n <= 9 else None
            for k in range(1, n * n * n + 2 if n <= 4 else 200):
                ok("F3-2.31", src_231(lam, k) == m2[k], (lam, k))
                ok("F3-2.31=derivation", src_231(lam, k) == src_231_derivation(lam, k), (lam, k))
                ok("F3-2.32", src_232(lam, k) == md[k], (lam, k))
                if m3 is not None and k <= 60: ok("F3-2.33", src_233(lam, k) == m3[k], (lam, k))
                if k <= 40:
                    a, b = lemma_248(lam, k)
                    ok("F3-2.35", a, (lam, k)); ok("F3-2.36", b, (lam, k))

# ------------------------------------------------------------------ F5
def burnside_independent(formula, n, kmax):
    tot = 0
    for lam in FR.partitions(n):
        c = sum(formula(lam, k) for k in range(1, kmax + 1))
        tot += factorial(n) // FR.zee(lam) * 2 ** c
    return tot // factorial(n)

def run_F5():
    G = compo(P, P2); D = compo(P, T.Cart(EP, EP)); R3 = compo(P, T.Cart(EP, T.Cart(EP, EP)))
    for n in range(0, 17 if not QUICK else 11):
        ok("F5-graphs", FR.type_total(G, n) // factorial(n) == burnside_independent(src_231, n, n * n), n)
    for n in range(0, 13 if not QUICK else 8):
        ok("F5-digraphs", FR.type_total(D, n) // factorial(n) == burnside_independent(src_232, n, n * n), n)
    for n in range(0, 9 if not QUICK else 6):
        ok("F5-ternary", FR.type_total(R3, n) // factorial(n) == burnside_independent(src_233, n, max(1, n ** 3)), n)
    print("  graphs t_n, n<=10:", [FR.type_total(G, n) // factorial(n) for n in range(11)])
    print("  digraphs-with-loops t_n, n<=6:", [FR.type_total(D, n) // factorial(n) for n in range(7)])
    print("  ternary relations t_n, n<=4:", [FR.type_total(R3, n) // factorial(n) for n in range(5)])
    print("  hypergraphs (P□P) t_n, n<=5:", [FR.type_total(compo(P, P), n) // factorial(n) for n in range(6)])

# ------------------------------------------------------------------ F6
def detect(mut, module, probe):
    module.MUT.add(mut)
    for mod in (T, FR, Fn):
        pass
    try:
        caught = probe()
    except (AssertionError, IndexError, KeyError) as e:
        caught = f"raised {type(e).__name__}"
    finally:
        module.MUT.discard(mut)
    ok("F6-mutation-detected", bool(caught), mut)
    print(f"  mutation {mut:22s} detected by: {caught}")

def fresh_zoo():
    """Fresh objects each time, so no memoised count masks a mutation."""
    p, p2, ep = Fn.pset(), Fn.pset_k(2), Fn.epoint()
    return [(compo(p, p2), 4), (compo(Fn.pset(), Fn.pset()), 3), (compo(T.C, Fn.pset_k(2)), 4),
            (compo(Fn.pset(), T.Cart(ep, Fn.epoint())), 3)]

def probe_all(rng):
    for F, nmax in fresh_zoo():
        for n in range(1, nmax + 1):
            U = tuple(range(n))
            structs, idx, root = orbits(F, n)
            if FR.type_total(F, n) != factorial(n) * len(set(root)): return f"F4-burnside n={n}"
            for lam in FR.partitions(n):
                lam = FR.norm(lam); sig = FR.std_perm(lam)
                fixed = {s for s in structs if F.transport(s, sig) == s}
                if FR.fix_count(F, lam) != len(fixed): return f"F1-fix n={n} lam={lam}"
                for r in range(min(FR.fix_count(F, lam), 40)):
                    s = FR.fix_unrank(F, U, sig, r)
                    if s not in fixed: return f"F2-in-fix n={n} lam={lam}"
                    img = list(range(n)); rng.shuffle(img)
                    tau = {x: ("u", img[x]) for x in U}
                    if F.transport(s, tau) != FR.fix_unrank(F, tuple(tau[x] for x in U), {tau[x]: tau[sig[x]] for x in U}, r):
                        return f"F2-natural n={n} lam={lam}"
            w = FR.type_weights(F, n); tot = sum(c * f for _, c, f in w)
            # the sampler with the frozen weights
            if "sampler-no-zee" in FR.MUT:
                tot2 = sum(f for _, c, f in w)
                got = Counter(root[idx[FR.type_unrank(F, n, R, w)]] for R in range(tot2))
                if len(set(got.values())) > 1: return f"F4-uniform n={n}"
                continue
            got = Counter(root[idx[FR.type_unrank(F, n, R, w)]] for R in range(min(tot, 50000)))
            if tot <= 50000 and set(got.values()) != {factorial(n)}: return f"F4-uniform n={n}"
    return False

def run_F6(rng):
    for mut, mod in [("induced-identity", Fn), ("mobius-swapped", Fn), ("glist-by-label", Fn),
                     ("sampler-no-zee", FR), ("cycles-by-label", FR)]:
        detect(mut, mod, lambda: probe_all(random.Random(5)))

# ------------------------------------------------------------------ F7
def run_F7(rng):
    G = compo(P, P2)
    for n in ((10, 20, 30) if not QUICK else (10, 20)):
        t = time.time(); w = FR.type_weights(G, n); t1 = time.time()
        for _ in range(20): FR.random_type(G, n, rng, w)
        t2 = time.time()
        print(f"  graphs n={n}: t_n={sum(c*f for _,c,f in w)//factorial(n)}; weights {t1-t:.2f} s; {(t2-t1)/20*1000:.1f} ms/sample")
    H = compo(P, P)
    for n in (5, 6):
        t = time.time(); w = FR.type_weights(H, n); t1 = time.time()
        for _ in range(5): FR.random_type(H, n, rng, w)
        t2 = time.time()
        print(f"  hypergraphs n={n}: t_n={sum(c*f for _,c,f in w)//factorial(n)}; weights {t1-t:.2f} s; {(t2-t1)/5*1000:.1f} ms/sample")

if __name__ == "__main__":
    rng = random.Random(20261208)
    t0 = time.time()
    print("F1, F2, F4: zoo"); run_zoo(rng)
    print("F3: induced cycle types and the source formulas"); run_F3()
    print("F5: independent Burnside counts"); run_F5()
    print("F6: mutations"); run_F6(rng)
    print("F7: scale (observation)"); run_F7(rng)
    print()
    for k in sorted(checks): print(f"{k:24s} {checks[k]}")
    print(f"total {sum(checks.values())} checks, {len(fails)} failures, {time.time()-t0:.0f} s")
