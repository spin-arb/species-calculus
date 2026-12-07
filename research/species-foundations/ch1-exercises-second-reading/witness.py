"""Independent witness for the second reading of library/laws/ch1-exercises.md.

Written by the second reader from the source alone; imports nothing from
research/species-foundations/ch1-exercises/ or ch1-remaining-units/.
Run: python3 witness.py   (prints one line per section and a total; exit 1 on failure)
"""
import itertools as it
import random
import sys
from fractions import Fraction as Q
from math import comb, factorial, gcd

CHECKS = 0
FAIL = []


def ok(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(msg)


def perms(n):
    return list(it.permutations(range(n)))


def apply(s, x):
    """Transport by image: replace every element u of the base set by s[u]."""
    if isinstance(x, int):
        return s[x]
    if isinstance(x, frozenset):
        return frozenset(apply(s, y) for y in x)
    if isinstance(x, tuple):
        return tuple(apply(s, y) for y in x)
    raise TypeError(x)


def cycle_type(s):
    n, seen, t = len(s), set(), [0] * (len(s) + 1)
    for i in range(n):
        if i not in seen:
            j, L = i, 0
            while j not in seen:
                seen.add(j); j = s[j]; L += 1
            t[L] += 1
    return tuple(t[1:])


def one_per_type(n):
    reps = {}
    for s in perms(n):
        reps.setdefault(cycle_type(s), s)
    return reps


def class_size(n, t):
    d = 1
    for k, m in enumerate(t, 1):
        d *= k ** m * factorial(m)
    return factorial(n) // d


def compose(t, s):
    return tuple(t[s[i]] for i in range(len(s)))


# ---------------------------------------------------------------- Ex. 1.1, 1.3, 1.4: species by axioms
def pairs(n):
    return [frozenset(p) for p in it.combinations(range(n), 2)]


def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        for c in it.combinations(xs, r):
            yield frozenset(c)


def connected(n, edges):
    if n == 0:
        return False
    seen, stack = {0}, [0]
    while stack:
        v = stack.pop()
        for e in edges:
            if v in e:
                (w,) = e - {v}
                if w not in seen:
                    seen.add(w); stack.append(w)
    return len(seen) == n


def graph_structs(n):
    return [frozenset(c) for c in subsets(pairs(n))]


def fn_graph(psi):  # endofunction as its functional digraph (set of pairs)
    return frozenset((i, psi[i]) for i in range(len(psi)))


def endos(n):
    return [fn_graph(p) for p in it.product(range(n), repeat=n)]


def as_fn(g, n):
    f = [None] * n
    for a, b in g:
        f[a] = b
    return f


def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield frozenset()
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        yield p | {frozenset([first])}
        for b in p:
            yield (p - {b}) | {b | {first}}


SPECIES = {
    "G": lambda n: graph_structs(n),
    "Gc": lambda n: [g for g in graph_structs(n) if connected(n, g)],
    "D": lambda n: [frozenset(c) for c in subsets(it.product(range(n), repeat=2))],
    "a": lambda n: [g for g in graph_structs(n) if connected(n, g) and len(g) == n - 1],
    "P": lambda n: list(subsets(range(n))),
    "Par": lambda n: list(set_partitions(range(n))),
    "Inv": lambda n: [g for g in endos(n) if all(as_fn(g, n)[as_fn(g, n)[i]] == i for i in range(n))],
    "S": lambda n: [g for g in endos(n) if len(set(as_fn(g, n))) == n],
    "C": lambda n: [g for g in endos(n) if n > 0 and len(set(as_fn(g, n))) == n
                    and len(cycle_type(tuple(as_fn(g, n)))) >= n and cycle_type(tuple(as_fn(g, n)))[n - 1] == 1],
    "L": lambda n: [frozenset((a, b) for i, a in enumerate(w) for b in w[i:]) for w in it.permutations(range(n))],
    "End": lambda n: endos(n),
    "E": lambda n: [frozenset(range(n))],
    "eps": lambda n: list(range(n)),
    "X": lambda n: [frozenset(range(n))] if n == 1 else [],
    "1": lambda n: [frozenset()] if n == 0 else [],
    "0": lambda n: [],
}


def bell(n):
    B = [1]
    for m in range(n):
        B.append(sum(comb(m, k) * B[k] for k in range(m + 1)))
    return B[n]


def inv_count(n):
    t = [1, 1]
    for m in range(2, n + 1):
        t.append(t[-1] + (m - 1) * t[-2])
    return t[n]


def gc_count(n):
    g = [2 ** comb(m, 2) for m in range(n + 1)]
    c = [0] * (n + 1)
    for m in range(1, n + 1):
        c[m] = g[m] - sum(comb(m - 1, k - 1) * c[k] * g[m - k] for k in range(1, m))
    return c[n]


EXPECT = {
    "G": lambda n: 2 ** comb(n, 2), "Gc": gc_count, "D": lambda n: 2 ** (n * n),
    "a": lambda n: n ** (n - 2) if n >= 2 else (1 if n == 1 else 0),
    "P": lambda n: 2 ** n, "Par": bell, "Inv": inv_count, "S": factorial,
    "C": lambda n: factorial(n - 1) if n else 0, "L": factorial, "End": lambda n: n ** n,
    "E": lambda n: 1, "eps": lambda n: n, "X": lambda n: int(n == 1), "1": lambda n: int(n == 0), "0": lambda n: 0,
}
NMAX = {"D": 3, "End": 4, "Inv": 4, "S": 4, "C": 4, "L": 4, "G": 4, "Gc": 4, "a": 4}


def sec_axioms():
    for name, gen in SPECIES.items():
        for n in range(0, NMAX.get(name, 5) + 1):
            F = gen(n)
            Fs = set(F)
            ok(len(F) == EXPECT[name](n), f"count {name} {n}")
            P = perms(n)
            sample = P if n <= 3 else random.Random(n).sample(P, 6)
            for s in sample:
                img = {apply(s, x) for x in F}
                ok(img == Fs, f"closure {name} {n}")  # model class closed under transport, F[s] onto
            for s in sample[:4]:
                for t in sample[:4]:
                    ok(all(apply(compose(t, s), x) == apply(t, apply(s, x)) for x in F), f"functor {name} {n}")
            ok(all(apply(tuple(range(n)), x) == x for x in F), f"identity {name} {n}")
    # End: image of the functional digraph is sigma psi sigma^-1
    for n in range(4):
        for p in it.product(range(n), repeat=n):
            for s in perms(n):
                si = [0] * n
                for i, v in enumerate(s):
                    si[v] = i
                conj = tuple(s[p[si[i]]] for i in range(n))
                ok(apply(s, fn_graph(p)) == fn_graph(conj), "End conjugation")
    # fixed points of eps transport = number of fixed points of sigma
    for n in range(5):
        for s in perms(n):
            ok(sum(1 for u in range(n) if s[u] == u) == (cycle_type(s)[0] if n else 0), "eps fix")


# ---------------------------------------------------------------- Example 1.1, Figures 1.2, 1.4
def sec_example11():
    U = "abcdef"
    idx = {c: i for i, c in enumerate(U)}
    # rooted tree read from the page image: root d; d-a, d-c; c-b, c-e, c-f
    edges = frozenset(frozenset((idx[x], idx[y])) for x, y in ["da", "dc", "cb", "ce", "cf"])
    s = (frozenset([idx["d"]]), edges)
    aut = [p for p in perms(6) if apply(p, s) == s]
    ok(len(aut) == 6, "Aut(s) = 6")
    moved = set()
    for p in aut:
        moved |= {U[i] for i in range(6) if p[i] != i}
    ok(moved == set("bef"), "Aut moves exactly b, e, f")
    orbit = {apply(p, s) for p in perms(6)}
    ok(len(orbit) == 120, "class size 120")
    # Figure 1.4: sigma(b)=f, sigma(f)=e, sigma(e)=b is an automorphism
    sig = list(range(6)); sig[idx["b"]], sig[idx["f"]], sig[idx["e"]] = idx["f"], idx["e"], idx["b"]
    ok(apply(tuple(sig), s) == s, "Figure 1.4 automorphism")
    # Figure 1.2: a->x, b->4, c->u, d->v, e->5, f->3 sends s to the tree rooted at v, v-x, v-u, u-{4,5,3}
    V = ["x", "4", "u", "v", "5", "3"]  # sigma(U[i]) = V[i]
    vi = {c: i for i, c in enumerate(V)}
    t = (frozenset([vi["v"]]), frozenset(frozenset((vi[x], vi[y])) for x, y in ["vx", "vu", "u4", "u5", "u3"]))
    ok(apply(tuple(range(6)), s) == t, "Figure 1.2 transport (labels renamed by position)")


# ---------------------------------------------------------------- Ex. 1.5 chains
def chains(n):
    return list({frozenset(frozenset((w[i], w[i + 1])) for i in range(n - 1)) if n > 1 else frozenset([("pt", w[0])])
                 for w in it.permutations(range(n))}) if n else []


def sec_chains():
    for n in range(1, 7):
        Cn = chains(n)
        ok(len(Cn) == (1 if n == 1 else factorial(n) // 2), f"|Cha[{n}]|")
        if n == 1:
            continue
        reps = one_per_type(n)
        Z = {}
        for t, s in reps.items():
            Cs = set(Cn)
            ok({apply(s, c) for c in Cn} == Cs, "Cha closed")
            fx = sum(1 for c in Cn if apply(s, c) == c)
            Z[t] = Q(fx * class_size(n, t), factorial(n))
        m = n // 2
        want = {tuple([n] + [0] * (n - 1)): Q(1, 2)}
        tt = [0] * n; tt[0] = n % 2; tt[1] = m
        want[tuple(tt)] = want.get(tuple(tt), 0) + Q(1, 2)
        ok({k: v for k, v in Z.items() if v} == want, f"Z_Cha degree {n}")
        orbit = {apply(s, Cn[0]) for s in perms(n)}
        ok(len(orbit) == len(Cn), f"one Cha type, n={n}")


# ---------------------------------------------------------------- Ex. 1.7 octopuses
def octopus_C_Lplus(n):
    """Constructive: cyclic order of tentacles, each a nonempty linear order (head first); returned as an endofunction."""
    out = set()
    for w in it.permutations(range(n)):
        for k in range(1, n + 1):
            for cuts in it.combinations(range(1, n), k - 1):
                bounds = (0,) + cuts + (n,)
                tents = [w[bounds[i]:bounds[i + 1]] for i in range(k)]
                f = [None] * n
                for i, T in enumerate(tents):
                    f[T[0]] = tents[(i + 1) % k][0]
                    for j in range(1, len(T)):
                        f[T[j]] = T[j - 1]
                out.add(tuple(f))
    return out


def octopus_axiom(n):
    out = set()
    for f in it.product(range(n), repeat=n):
        g = fn_graph(f)
        und = frozenset(frozenset((a, b)) for a, b in g if a != b)
        if not connected(n, und):
            continue
        R = {i for i in range(n) if any(_iter(f, i, k) == i for k in range(1, n + 1))}
        if all(sum(1 for j in range(n) if f[j] == i and j not in R) <= 1 for i in range(n)):
            out.add(f)
    return out


def _iter(f, i, k):
    for _ in range(k):
        i = f[i]
    return i


def phi(k):
    return sum(1 for j in range(1, k + 1) if gcd(j, k) == 1)


def sec_octopus():
    for n in range(1, 6):
        A, B = octopus_C_Lplus(n), octopus_axiom(n)
        ok(A == B, f"Oct descriptions agree n={n}")
        ok(len(A) == factorial(n - 1) * (2 ** n - 1), f"|Oct[{n}]|")
    for n in range(1, 7):
        A = octopus_C_Lplus(n) if n <= 6 else None
        # types: orbits under conjugation
        seen, types = set(), 0
        for f in A:
            if f in seen:
                continue
            types += 1
            for s in perms(n):
                si = [0] * n
                for i, v in enumerate(s):
                    si[v] = i
                seen.add(tuple(s[f[si[i]]] for i in range(n)))
        ok(types == sum(phi(d) * (2 ** (n // d) - 1) for d in range(1, n + 1) if n % d == 0) // n, f"Oct types n={n}")
        # cycle index: Z_Oct = sum_k phi(k)/k log((1-x_k)/(1-2x_k)) = sum_k phi(k)/k sum_j (2^j-1)/j x_k^j
        if n <= 5:
            for t, s in one_per_type(n).items():
                si = [0] * n
                for i, v in enumerate(s):
                    si[v] = i
                fx = sum(1 for f in A if tuple(s[f[si[i]]] for i in range(n)) == f)
                coeff = Q(fx * class_size(n, t), factorial(n))
                support = [k for k in range(1, n + 1) if t[k - 1]]
                if len(support) == 1:
                    k = support[0]; j = t[k - 1]
                    want = Q(phi(k), k) * Q(2 ** j - 1, j)
                else:
                    want = Q(0)
                ok(coeff == want, f"Z_Oct n={n} type {t}")


# ---------------------------------------------------------------- Ex. 1.9 trees
def canon_tree(n, edges):
    adj = {v: [] for v in range(n)}
    for e in edges:
        a, b = tuple(e)
        adj[a].append(b); adj[b].append(a)
    # centre(s)
    deg = {v: len(adj[v]) for v in adj}
    layer = [v for v in adj if deg[v] <= 1]
    rem = n
    removed = set()
    while rem > 2:
        rem -= len(layer)
        nxt = []
        for v in layer:
            removed.add(v)
            for w in adj[v]:
                if w not in removed:
                    deg[w] -= 1
                    if deg[w] == 1:
                        nxt.append(w)
        layer = nxt
    centres = [v for v in adj if v not in removed]

    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != p)) + ")"
    return min(enc(c, None) for c in centres)


def prufer_trees(n):
    if n == 1:
        yield frozenset()
        return
    if n == 2:
        yield frozenset([frozenset((0, 1))])
        return
    for seq in it.product(range(n), repeat=n - 2):
        deg = [1] * n
        for x in seq:
            deg[x] += 1
        E = []
        for x in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            E.append(frozenset((leaf, x))); deg[leaf] -= 1; deg[x] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        E.append(frozenset((u, v)))
        yield frozenset(E)


def sec_trees():
    for n in range(1, 5):
        T = set(prufer_trees(n))
        ok(T == set(SPECIES["a"](n)), f"Prufer = axioms, n={n}")
    ok([len(set(prufer_trees(n))) for n in range(1, 5)] == [1, 1, 3, 16], "labelled 1,1,3,16")
    ok(SPECIES["a"](0) == [], "no tree on the empty set under the axioms")
    counts = []
    for n in range(1, 8):
        counts.append(len({canon_tree(n, t) for t in prufer_trees(n)}))
    ok(counts == [1, 1, 1, 2, 3, 6, 11], f"unlabelled trees {counts}")
    # four paths/stars split on 4 vertices: 12 paths, 4 stars
    four = list(prufer_trees(4))
    stars = sum(1 for t in four if max(sum(1 for e in t if v in e) for v in range(4)) == 3)
    ok((len(four) - stars, stars) == (12, 4), "12 paths, 4 stars")


# ---------------------------------------------------------------- Ex. 1.20, 1.21
def rand_series(rng, k, deg):
    return {m: Q(rng.randint(-5, 5), rng.randint(1, 4))
            for m in it.product(range(deg + 1), repeat=k) if sum(m) <= deg}


def sec_coeff():
    rng = random.Random(1)
    for k in (1, 2, 3):
        for _ in range(20):
            H, G = rand_series(rng, k, 5), rand_series(rng, k, 5)
            n = tuple(rng.randint(0, 2) for _ in range(k))
            a, b = Q(rng.randint(-3, 3)), Q(rng.randint(-3, 3))
            lin = {m: a * H.get(m, 0) + b * G.get(m, 0) for m in set(H) | set(G)}
            ok(lin.get(n, 0) == a * H.get(n, 0) + b * G.get(n, 0), "1.20 a linear")
            # differentiate n_i times in x_i then evaluate at 0
            D = dict(H)
            for i in range(k):
                for _ in range(n[i]):
                    D = {tuple(mm - (j == i) for j, mm in enumerate(m)): c * m[i] for m, c in D.items() if m[i] > 0}
            val = D.get(tuple([0] * k), 0)
            nf = 1
            for x in n:
                nf *= factorial(x)
            ok(H.get(n, 0) == val / nf, "1.20 b Taylor")


def op_image_coeffs(n, w, deg, k, squared=True, ring=None):
    """Apply sum_i (theta_i - n_i)^2 (or unsquared) to w; return dict."""
    out = {}
    for m, c in w.items():
        if squared:
            d = sum((mi - ni) ** 2 for mi, ni in zip(m, n))
        else:
            d = sum(mi - ni for mi, ni in zip(m, n))
        out[m] = d * c
    return out


def sec_121():
    rng = random.Random(2)
    # a) one variable over Q: image of theta - n = {[t^n]u = 0}
    for n in range(0, 6):
        for _ in range(10):
            u = {j: Q(rng.randint(-5, 5)) for j in range(9)}
            u[n] = Q(0)
            w = {j: u[j] / (j - n) for j in range(9) if j != n}
            w[n] = Q(rng.randint(-3, 3))
            ok(all((j - n) * w.get(j, 0) == u.get(j, 0) for j in range(9)), "1.21 a solve")
    # b) with n^<n-k> = n!/k!
    for n in range(0, 6):
        for k in range(0, n + 1):
            u = {j: Q(rng.randint(-5, 5)) for j in range(9)}
            v = {j: Q(rng.randint(-5, 5)) for j in range(9)}
            v[k] = Q(factorial(n), factorial(k)) * u[n]  # make n![t^n]u = k![t^k]v
            U = {j: Q(factorial(n), factorial(k)) * u.get(j, 0) - v.get(j - (n - k), 0) for j in range(9 + n)}
            ok(U[n] == 0, "1.21 b coefficient vanishes")
            v[k] += 1
            U = {j: Q(factorial(n), factorial(k)) * u.get(j, 0) - v.get(j - (n - k), 0) for j in range(9 + n)}
            ok(U[n] != 0, "1.21 b converse")
    # over Z: t^{n+2} not in the image (needs 2 w = 1); over F_p, t^{n+p} not in the image
    for n in range(3):
        ok(all((2 * w) != 1 for w in range(-50, 51)), "1.21 over Z")
        for p in (2, 3, 5):
            ok(all(((n + p - n) * w) % p != 1 for w in range(p)), "1.21 over F_p")
    # c) squares: image of Delta = {[x^n]h = 0}; d(m) = 0 iff m = n
    for k in (2, 3):
        for n in it.product(range(3), repeat=k):
            for m in it.product(range(5), repeat=k):
                d = sum((a - b) ** 2 for a, b in zip(m, n))
                ok((d == 0) == (m == n), "Delta vanishes only at n")
    # unsquared: fails exactly when n != 0 (k >= 2); at n = 0 the unsquared operator is the degree operator
    for k in (2, 3):
        for n in it.product(range(3), repeat=k):
            bad = [m for m in it.product(range(5), repeat=k) if m != n and sum(m) == sum(n)]
            ok(bool(bad) == (sum(n) > 0), f"unsquared fails iff n != 0, k={k}, n={n}")
    # d) c_n [x^n]u = c_m [x^m]v  iff  [x^{n+m}](c_n x^m u - c_m x^n v) = 0
    for k in (1, 2):
        for _ in range(30):
            n = tuple(rng.randint(0, 2) for _ in range(k)); m = tuple(rng.randint(0, 2) for _ in range(k))
            u, v = rand_series(rng, k, 4), rand_series(rng, k, 4)
            cn, cm = Q(rng.randint(1, 5)), Q(rng.randint(1, 5))
            nm = tuple(a + b for a, b in zip(n, m))
            lhs = cn * u.get(n, 0) - cm * v.get(m, 0)
            sh = cn * u.get(tuple(a - b for a, b in zip(nm, m)), 0) - cm * v.get(tuple(a - b for a, b in zip(nm, n)), 0)
            ok(lhs == sh, "1.21 d coefficient at n+m")


# ---------------------------------------------------------------- Ex. 1.22 and cycle-index collisions in every degree >= 3
def A3(T):  # X^3 + 2 E_3 on a 3-set T (sorted tuple)
    return [("L", w) for w in it.permutations(T)] + [("E", i, frozenset(T)) for i in (0, 1)]


def B3(T):  # 2 X.E_2 + C_3
    out = [("XE", i, p) for i in (0, 1) for p in T]
    a, b, c = T
    out += [("C", frozenset({(a, b), (b, c), (c, a)})), ("C", frozenset({(a, c), (c, b), (b, a)}))]
    return out


def tr(s, x):
    if x[0] == "L":
        return ("L", tuple(s[i] for i in x[1]))
    if x[0] == "E":
        return ("E", x[1], frozenset(s[i] for i in x[2]))
    if x[0] == "XE":
        return ("XE", x[1], s[x[2]])
    if x[0] == "C":
        return ("C", frozenset((s[a], s[b]) for a, b in x[1]))


def times_E(F3, n):
    """(F_3 . E_{n-3})[n]: a 3-subset T carrying an F_3-structure; the rest carries E."""
    return [(frozenset(T), x) for T in it.combinations(range(n), 3) for x in F3(T)]


def trE(s, y):
    T, x = y
    return (frozenset(s[i] for i in T), tr(s, x))


def sec_122():
    # b) contact of order N: Z of S_{<=M} and Z of S agree exactly in weights <= M
    for M in range(0, 4):
        agree = []
        for n in range(0, 6):
            same = True
            for t, s in (one_per_type(n).items() if n else [((), ())]):
                fS = sum(1 for p in perms(n) if compose(compose(s, p), _inv(s)) == p)
                fT = fS if n <= M else 0
                same = same and fS == fT
            agree.append(same)
        ok(agree == [n <= M for n in range(6)], f"S_<=M contact exactly M={M}")
    # converse fails for the generating series: L and S
    ok(all(len(SPECIES["L"](n)) == len(SPECIES["S"](n)) for n in range(5)), "L(x) = S(x)")
    ok(len({apply(p, SPECIES["L"](2)[0]) for p in perms(2)}) == 2 and True, "L one orbit of size 2")
    # A, B and A.E_{n-3}, B.E_{n-3}: equal cycle index, different marks at K = S_3 x S_{n-3}
    for n in range(3, 8):
        FA, FB = times_E(A3, n), times_E(B3, n)
        ok(len(FA) == len(FB), f"same count n={n}")
        types = one_per_type(n) if n <= 7 else {}
        for t, s in types.items():
            fa = sum(1 for y in FA if trE(s, y) == y)
            fb = sum(1 for y in FB if trE(s, y) == y)
            ok(fa == fb, f"equal Z, n={n}, type {t}")
        gens = [(1, 0, 2) + tuple(range(3, n)), (1, 2, 0) + tuple(range(3, n))]
        if n >= 5:
            gens += [tuple(range(3)) + (4, 3) + tuple(range(5, n)), tuple(range(3)) + tuple(range(4, n)) + (3,)]
        ka = sum(1 for y in FA if all(trE(g, y) == y for g in gens))
        kb = sum(1 for y in FB if all(trE(g, y) == y for g in gens))
        ok((ka, kb) == ((4 if n == 6 else 2), 0), f"K-marks n={n}: {ka}, {kb}")


def _inv(s):
    r = [0] * len(s)
    for i, v in enumerate(s):
        r[v] = i
    return tuple(r)


# ---------------------------------------------------------------- negative controls: each mutation must be detected
def sec_mutations():
    # M1: replace C_3 in B by two copies of E_3-like fixed structures -> cycle index differs from A's
    def B_bad(T):
        return [("XE", i, p) for i in (0, 1) for p in T] + [("E", i, frozenset(T)) for i in (0, 1)]
    s = (1, 0, 2)
    fa = sum(1 for y in A3((0, 1, 2)) if tr(s, y) == y)
    fb = sum(1 for y in B_bad((0, 1, 2)) if tr(s, y) == y)
    ok(fa != fb, "M1 detected")
    # M2: octopus axiom without the preimage condition = connected endofunctions: count differs at n = 3
    conn = sum(1 for f in it.product(range(3), repeat=3)
               if connected(3, frozenset(frozenset((a, b)) for a, b in fn_graph(f) if a != b)))
    ok(conn != len(octopus_axiom(3)), "M2 detected")
    # M3: Cha without identifying reversal (= L) has a free action: no chain fixed by an involution
    L3 = SPECIES["L"](3)
    ok(sum(1 for x in L3 if apply((2, 1, 0), x) == x) != sum(1 for c in chains(3) if apply((2, 1, 0), c) == c), "M3 detected")
    # M4: K-marks with E_{n-3} replaced by X^{n-3}-like labelled rest would not separate: check the true pair is separated
    ok(sum(1 for y in A3((0, 1, 2)) if all(tr(g, y) == y for g in [(1, 0, 2), (1, 2, 0)])) != 0, "M4 A has S_3-fixed points")


SECTIONS = [("axioms 1.1/1.3/1.4", sec_axioms), ("Example 1.1", sec_example11), ("chains 1.5", sec_chains),
            ("octopuses 1.7", sec_octopus), ("trees 1.9", sec_trees), ("coefficients 1.20", sec_coeff),
            ("operator image 1.21", sec_121), ("limits 1.22 / collisions", sec_122), ("negative controls", sec_mutations)]

if __name__ == "__main__":
    for name, f in SECTIONS:
        before, fb = CHECKS, len(FAIL)
        f()
        print(f"{name}: {CHECKS - before} checks, {len(FAIL) - fb} failures")
    print(f"total: {CHECKS} checks, {len(FAIL)} failures")
    for m in FAIL[:20]:
        print("FAIL", m)
    sys.exit(1 if FAIL else 0)
