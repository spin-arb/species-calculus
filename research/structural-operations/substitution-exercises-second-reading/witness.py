"""Independent witness for the second reading of library/laws/substitution-exercises.md.

Written without reading or importing research/structural-operations/substitution-exercises/
(witness.py, sp.py). Run from the repository root:
    python3 research/structural-operations/substitution-exercises-second-reading/witness.py

Every structure is a hashable value built from its labels (pairs, frozensets), so transport is
relabelling and naturality is checked by comparing values, never by a chosen canonical form.

Sections
  T  Theorem 2.15 c (Z_{F o G} = Z_F o Z_G) from fixed points: for each composite and each cycle
     type of S_n, fix (F o G)[sigma] counted by brute force equals z_lambda [x^lambda] Z_F o Z_G,
     where Z_F, Z_G are themselves computed by brute force (never from closed forms).
  B  the block-cycle lemma used in the proof of Thm 2.15 c (record §1 d): the number of
     (sigma, gamma) on a k-cycle of m-blocks equals (km)!/k * (1/m!) sum_tau fix_G(tau),
     with the weight moved x_j -> x_{kj}.
  U  Ex. 2.14 b ii: (X o F)[emptyset] = emptyset; Ex. 2.25 a: F(G_n)[emptyset] = F[emptyset].
  R  Ex. 2.28: labelled orders and reduced orders to n = 6 (one further than the first record),
     collapse/blow-up bijection, Z_Red = Z_Ord(x_k/(1+x_k)) to degree 6.
  H  Ex. 2.25 c: chains cut at the middle, iso and naturality n <= 6; Z_Cha closed form.
  O  Ex. 2.24, 2.25 b: odd-tentacled and regular octopuses, counts and Z to degree 6.
  S  Ex. 2.15, 2.16, 2.18, 2.20, 2.21: Stirling identities, types, Moebius inversion (series).
  P  Ex. 2.29: set successor functoriality on frozensets.
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial, gcd, comb
import sys

CHECKS = 0
FAIL = 0
MUT = sys.argv[1] if len(sys.argv) > 1 else None


def ok(cond, msg):
    global CHECKS, FAIL
    CHECKS += 1
    if not cond:
        FAIL += 1
        if FAIL <= 15:
            print("FAIL", msg)


# ---------- combinatorial helpers --------------------------------------------

def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


def int_partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in int_partitions(n - k, k):
            yield (k,) + rest


def perm_of_type(lam):
    """a permutation of 0..n-1 (as dict) with cycle type lam"""
    s, i = {}, 0
    for k in lam:
        cyc = list(range(i, i + k))
        for j in range(k):
            s[cyc[j]] = cyc[(j + 1) % k]
        i += k
    return s


def ctype(lam, N):
    c = [0] * N
    for k in lam:
        c[k - 1] += 1
    return tuple(c)


def z_of(lam):
    r = 1
    from collections import Counter
    for k, m in Counter(lam).items():
        r *= k ** m * factorial(m)
    return r


def relabel(x, s):
    """transport any nested value built from labels (ints) along s"""
    if isinstance(x, int):
        return s[x]
    if isinstance(x, frozenset):
        return frozenset(relabel(y, s) for y in x)
    if isinstance(x, tuple):
        return tuple(relabel(y, s) for y in x)
    if x is None or isinstance(x, str):
        return x
    raise TypeError(x)


# ---------- species as structure generators on a frozenset of labels ---------
# Labels may be ints or frozensets (blocks); relabel handles ints, block maps handled in compose.

def sp_E(U):
    yield ("E",)


def sp_Epos(U):
    if U:
        yield ("E",)


def sp_Ek(k):
    def f(U):
        if len(U) == k:
            yield ("E",)
    return f


def sp_X(U):
    if len(U) == 1:
        yield ("X", next(iter(U)))


def sp_L(U):
    for p in permutations(sorted(U, key=repr)):
        yield ("L", p)


def sp_Lpos(U):
    if U:
        yield from sp_L(U)


def sp_C(U):
    U = sorted(U, key=repr)
    if not U:
        return
    first = U[0]
    for p in permutations(U[1:]):
        seq = (first,) + p
        yield ("C", frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))


def sp_S(U):
    U = sorted(U, key=repr)
    for p in permutations(U):
        yield ("S", frozenset(zip(U, p)))


def sp_Cha(U):
    """non-oriented chains: one on the empty set, one on a singleton, n!/2 for n >= 2"""
    U = sorted(U, key=repr)
    if len(U) == 0:
        yield ("Cha", frozenset())
        return
    if len(U) == 1:
        yield ("Cha", frozenset([frozenset([U[0]])]))
        return
    seen = set()
    for p in permutations(U):
        e = frozenset(frozenset((p[i], p[i + 1])) for i in range(len(p) - 1))
        if e not in seen:
            seen.add(e)
            yield ("Cha", e)


def rooted_trees(U):
    """rooted trees as (root, frozenset of (child, parent))"""
    U = sorted(U, key=repr)
    n = len(U)
    if n == 0:
        return
    # brute force: every map parent on U minus root, acyclic towards root
    for r in U:
        others = [u for u in U if u != r]
        for ps in product(U, repeat=len(others)):
            par = dict(zip(others, ps))
            good = True
            for u in others:
                seen, v = set(), u
                while v != r:
                    if v in seen:
                        good = False
                        break
                    seen.add(v)
                    v = par[v]
                if not good:
                    break
            if good:
                yield ("A", r, frozenset(par.items()))


def sp_G(U):
    """simple graphs"""
    U = sorted(U, key=repr)
    pairs = list(combinations(U, 2))
    for bits in product((0, 1), repeat=len(pairs)):
        yield ("G", frozenset(frozenset(p) for p, b in zip(pairs, bits) if b))


def transport(s, sig):
    """transport a structure of any species above along sig (dict on labels)"""
    tag = s[0]
    if tag == "E":
        return s
    if tag == "comp":
        _, pi_g, phi = s
        bl = {B: frozenset(sig[u] for u in B) for B, _ in pi_g}
        new = frozenset((bl[B], transport(g, sig)) for B, g in pi_g)
        return ("comp", new, transport(phi, bl))
    return (tag,) + tuple(relabel_mixed(x, sig) for x in s[1:])


def relabel_mixed(x, sig):
    if isinstance(x, (int, frozenset)) and x in sig:
        return sig[x]
    if isinstance(x, frozenset):
        return frozenset(relabel_mixed(y, sig) for y in x)
    if isinstance(x, tuple):
        return tuple(relabel_mixed(y, sig) for y in x)
    return x


def compose(F, G):
    def H(U):
        for pi in set_partitions(sorted(U, key=repr)):
            pi = [frozenset(B) for B in pi]
            gs = [list(G(B)) for B in pi]
            if any(not g for g in gs):
                continue
            for phi in F(frozenset(pi)):
                for choice in product(*gs):
                    yield ("comp", frozenset(zip(pi, choice)), phi)
    return H


# ---------- cycle index series as dicts: exponent tuple -> Fraction -----------

N = 6


def zero():
    return {}


def add(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
        if r[k] == 0:
            del r[k]
    return r


def deg(m):
    return sum((i + 1) * e for i, e in enumerate(m))


def mul(a, b, D=N):
    r = {}
    for ka, va in a.items():
        da = deg(ka)
        for kb, vb in b.items():
            if da + deg(kb) > D:
                continue
            k = tuple(x + y for x, y in zip(ka, kb))
            r[k] = r.get(k, 0) + va * vb
    return {k: v for k, v in r.items() if v != 0}


def scale(a, c):
    return {k: v * c for k, v in a.items()} if c else {}


def power(a, e, D=N):
    r = {tuple([0] * N): Fraction(1)}
    for _ in range(e):
        r = mul(r, a, D)
    return r


def adams(a, k, D=N):
    """a_k: x_j -> x_{kj}"""
    r = {}
    for m, v in a.items():
        if deg(m) * k > D:
            continue
        nm = [0] * N
        for i, e in enumerate(m):
            if e:
                nm[(i + 1) * k - 1] += e
        r[tuple(nm)] = r.get(tuple(nm), 0) + v
    return r


def plethysm(f, g, D=N):
    """f(g_1, g_2, ...), g without constant term"""
    gk = [None] + [adams(g, k, D) for k in range(1, D + 1)]
    r = {}
    for m, v in f.items():
        if deg(m) > D:
            continue
        t = {tuple([0] * N): Fraction(v)}
        for i, e in enumerate(m):
            if e:
                t = mul(t, power(gk[i + 1], e, D), D)
        r = add(r, t)
    return r


def Z_brute(F, D, cache={}):
    """cycle index from fixed points of representatives of each cycle type"""
    Z = {}
    for n in range(0, D + 1):
        U = frozenset(range(n))
        structs = list(F(U))
        for lam in int_partitions(n):
            s = perm_of_type(lam)
            fix = sum(1 for t in structs if transport(t, s) == t)
            if fix:
                Z[ctype(lam, N)] = Fraction(fix, z_of(lam))
    return Z


def fix_table(F, D):
    out = {}
    for n in range(0, D + 1):
        U = frozenset(range(n))
        structs = list(F(U))
        for lam in int_partitions(n):
            s = perm_of_type(lam)
            out[lam] = sum(1 for t in structs if transport(t, s) == t)
    return out


def coef_fix(Z, lam):
    return Z.get(ctype(lam, N), 0) * z_of(lam)


# ============================================================ T: Thm 2.15 c

def section_T():
    cases = [
        ("E(E+)", sp_E, sp_Epos, 6),
        ("L(E+)", sp_L, sp_Epos, 5),
        ("E(C)", sp_E, sp_C, 6),
        ("C(L+)", sp_C, sp_Lpos, 5),
        ("S(A)", sp_S, rooted_trees, 5),
        ("Cha(E+)", sp_Cha, sp_Epos, 5),
        ("E2(L+)", sp_Ek(2), sp_Lpos, 6),
        ("L(C)", sp_L, sp_C, 5),
        ("E(G+)", sp_E, lambda U: (g for g in sp_G(U) if U), 4),
    ]
    for name, F, G, D in cases:
        ZF, ZG = Z_brute(F, D), Z_brute(G, D)
        if MUT == "no-adams":  # mutation: ordinary substitution g instead of g_k
            P = {}
            for m, v in ZF.items():
                if deg(m) > D:
                    continue
                t = {tuple([0] * N): Fraction(v)}
                for i, e in enumerate(m):
                    if e:
                        t = mul(t, power(ZG, e, D), D)
                P = add(P, t)
        else:
            P = plethysm(ZF, ZG, D)
        H = compose(F, G)
        ft = fix_table(H, D)
        for lam, fx in ft.items():
            ok(coef_fix(P, lam) == fx, f"T {name} {lam}: {coef_fix(P, lam)} vs {fx}")
        # naturality of the composite: transport is an action
        for n in range(min(D, 4) + 1):
            U = list(range(n))
            structs = list(H(frozenset(U)))
            perms = [dict(zip(U, p)) for p in permutations(U)]
            for t in structs[:60]:
                for a in perms[:8]:
                    for b in perms[:8]:
                        ab = {u: a[b[u]] for u in U}
                        ok(transport(transport(t, b), a) == transport(t, ab), f"T action {name}")


# ============================================================ B: block-cycle lemma

def section_B():
    """For a k-cycle of m-blocks on W = [km]: count triples (cyclic order of k blocks partitioning W,
    sigma on W permuting them along that cycle, gamma = (gamma_p) with G[sigma|p](gamma_p) = gamma_{sigma p})
    by brute force, grouped by the cycle type of sigma, and compare with (km)!/k * fix_G(tau)/m!
    summed over tau with type(sigma) = k * type(tau)."""
    for G, gname in ((sp_L, "L"), (sp_E, "E"), (sp_C, "C"), (rooted_trees, "A")):
        for k, m in ((1, 1), (1, 3), (2, 1), (2, 2), (3, 1), (2, 3), (3, 2), (4, 1)):
            n = k * m
            W = list(range(n))
            # brute force over sigma in S_W with every orbit structure, blocks forming one k-cycle
            from collections import Counter
            brute = Counter()
            for p in permutations(W):
                sig = dict(zip(W, p))
                # all partitions of W into k blocks of size m cyclically permuted by sigma as one k-cycle
                for pi in set_partitions(W):
                    if len(pi) != k or any(len(B) != m for B in pi):
                        continue
                    img = {B: frozenset(sig[u] for u in B) for B in pi}
                    if any(img[B] not in img for B in pi):
                        continue
                    B0 = pi[0]
                    orbit, B = [B0], img[B0]
                    while B != B0:
                        orbit.append(B)
                        B = img[B]
                    if len(orbit) != k:
                        continue
                    # count gamma: gamma_{B0} fixed by sigma^k on B0, rest determined
                    tau = {}
                    for u in B0:
                        v = u
                        for _ in range(k):
                            v = sig[v]
                        tau[u] = v
                    fix = sum(1 for g in G(B0) if transport(g, tau) == g)
                    # cycle type of sigma
                    seen, lam = set(), []
                    for u in W:
                        if u in seen:
                            continue
                        c, v = 0, u
                        while v not in seen:
                            seen.add(v)
                            v = sig[v]
                            c += 1
                        lam.append(c)
                    brute[tuple(sorted(lam, reverse=True))] += fix
            pred = Counter()
            for lam in int_partitions(m):
                s = perm_of_type(lam)
                fx = sum(1 for g in G(frozenset(range(m))) if transport(g, s) == g)
                nperm = factorial(m) // z_of(lam)
                big = tuple(sorted((k * j for j in lam), reverse=True))
                pred[big] += Fraction(factorial(n), k) * fx * nperm / factorial(m)
            for lam in set(brute) | set(pred):
                ok(brute[lam] == pred[lam], f"B {gname} k={k} m={m} {lam}: {brute[lam]} vs {pred[lam]}")


# ============================================================ U: units and constants

def section_U():
    for F in (sp_E, sp_L, sp_S, sp_Cha):
        XF = compose(sp_X, F)
        ok(list(XF(frozenset())) == [], "U (X o F)[empty] = empty")
        ok(len(list(F(frozenset()))) == 1, "U F[empty] nonempty")
        for n in range(1, 5):
            U = frozenset(range(n))
            ok(len(list(XF(U))) == len(list(F(U))), f"U X o F = F at n={n}")
            FX = compose(F, sp_X)
            ok(len(list(FX(U))) == len(list(F(U))), f"U F o X = F at n={n}")
    # Ex. 2.25 a: F(G_n)[empty] = F[empty] for every n >= 1
    for F, f0 in ((sp_E, 1), (sp_L, 1), (sp_C, 0), (sp_Lpos, 0)):
        for nn in range(1, 6):
            Gn = (lambda nn: (lambda U: sp_E(U) if len(U) == nn else iter(())))(nn)
            ok(len(list(compose(F, Gn)(frozenset()))) == f0, "U F(G_n)[empty]")
            # and F(G_n)[U] empty for 0 < |U| < n when F(0) = 0 (and all of them have no structure)
            for u in range(1, nn):
                c = len(list(compose(F, Gn)(frozenset(range(u)))))
                ok(c == 0, "U F(G_n)[U] = 0 for |U| < n")


# ============================================================ R: reduced orders

def orders(n):
    """all strict partial orders on range(n) as frozensets of pairs (a, b) meaning a < b"""
    res = [frozenset()]
    for new in range(1, n + 1):
        nxt = []
        el = list(range(new - 1))
        for P in res:
            below = {a: {x for (x, y) in P if y == a} for a in el}
            above = {a: {y for (x, y) in P if x == a} for a in el}
            # down-sets D and up-sets Up with D < Up pairwise and disjoint
            downs = []
            for r in range(len(el) + 1):
                for D in combinations(el, r):
                    D = set(D)
                    if all(below[a] <= D for a in D):
                        downs.append(D)
            subsets = [set(c) for r in range(len(el) + 1) for c in combinations(el, r)]
            for D in downs:
                for Up in subsets:
                    if D & Up:
                        continue
                    if not all(above[a] <= Up for a in Up):
                        continue
                    if not all((d, u) in P for d in D for u in Up):
                        continue
                    nn = new - 1
                    Q = set(P) | {(d, nn) for d in D} | {(nn, u) for u in Up}
                    nxt.append(frozenset(Q))
        res = nxt
    return res


def series_cover(P, U, x, y):
    if x == y:
        return False
    dx = {z for z in U if (z, x) in P} | {x}
    dy = {z for z in U if (z, y) in P} | {y}
    ux = {z for z in U if (x, z) in P} | {x}
    uy = {z for z in U if (y, z) in P} | {y}
    return (dx | {y}) == dy and ux == (uy | {x})


def is_reduced(P, U):
    return not any(series_cover(P, U, x, y) for x in U for y in U)


def collapse(P, U):
    """blocks = maximal chains of series covers, each linearly ordered; reduced order on blocks"""
    nxt = {}
    for x in U:
        for y in U:
            if series_cover(P, U, x, y):
                nxt[x] = y
    has_prev = set(nxt.values())
    blocks = []
    for x in U:
        if x in has_prev:
            continue
        b = [x]
        while b[-1] in nxt:
            b.append(nxt[b[-1]])
        blocks.append(tuple(b))
    fb = {frozenset(b): b for b in blocks}
    Q = frozenset((frozenset(b1), frozenset(b2)) for b1 in blocks for b2 in blocks
                  if b1 != b2 and (b1[0], b2[0]) in P)
    return fb, Q


def blow_up(fb, Q):
    P = set()
    for B, seq in fb.items():
        for i in range(len(seq)):
            for j in range(i + 1, len(seq)):
                P.add((seq[i], seq[j]))
    for (B1, B2) in Q:
        for a in B1:
            for b in B2:
                P.add((a, b))
    return frozenset(P)


def section_R():
    expect_ord = [1, 1, 3, 19, 219, 4231, 130023]  # recomputed below, not imported
    ord_counts, red_counts = [], []
    Zord, Zred = {}, {}
    for n in range(0, 7):
        U = list(range(n))
        Ps = orders(n)
        ord_counts.append(len(Ps))
        ok(len(set(Ps)) == len(Ps), "R orders distinct")
        reds = [P for P in Ps if is_reduced(P, U)]
        red_counts.append(len(reds))
        # transitivity / antisymmetry sanity
        if n <= 4:
            for P in Ps:
                ok(all((a, c) in P for (a, b) in P for (b2, c) in P if b == b2), "R transitive")
                ok(all((b, a) not in P for (a, b) in P), "R antisym")
        # collapse then blow-up is the identity; collapsed order is reduced
        for P in Ps:
            fb, Q = collapse(P, U)
            ok(blow_up(fb, Q) == P, "R blow-up . collapse = id")
            if n <= 5:
                ok(is_reduced(Q, list(fb)), "R collapsed order reduced")
        # cycle index by fixed points
        Pset = set(Ps)
        for lam in int_partitions(n):
            s = perm_of_type(lam)
            fo = sum(1 for P in Ps if relabel(P, s) == P)
            fr = sum(1 for P in reds if relabel(P, s) == P)
            if fo:
                Zord[ctype(lam, N)] = Fraction(fo, z_of(lam))
            if fr:
                Zred[ctype(lam, N)] = Fraction(fr, z_of(lam))
        if n <= 4:  # collapse is natural
            perms = [dict(zip(U, p)) for p in permutations(U)]
            for P in Ps:
                fb, Q = collapse(P, U)
                for s in perms:
                    fb2, Q2 = collapse(relabel(P, s), U)
                    sb = {B: frozenset(s[u] for u in B) for B in fb}
                    ok(fb2 == {sb[B]: tuple(s[u] for u in seq) for B, seq in fb.items()}
                       and Q2 == frozenset((sb[a], sb[b]) for a, b in Q), "R collapse natural")
    ok(ord_counts == expect_ord, f"R |Ord[n]| {ord_counts}")
    # Red(x) = Ord(x/(1+x)) on coefficients: red_n/n! = sum_k ord_k/k! [x^n](x/(1+x))^k
    for n in range(7):
        rhs = Fraction(0)
        for k in range(n + 1):
            # [x^n] (x/(1+x))^k = (-1)^{n-k} C(n-1, k-1) for k >= 1
            c = (1 if n == 0 else 0) if k == 0 else (-1) ** (n - k) * comb(n - 1, k - 1)
            rhs += Fraction(ord_counts[k], factorial(k)) * c
        ok(Fraction(red_counts[n], factorial(n)) == rhs, f"R Red(x) at {n}")
    # Z_Red = Z_Ord o (x1/(1+x1)) to degree 6
    g = {}
    for j in range(1, N + 1):
        m = [0] * N
        m[0] = j
        g[tuple(m)] = Fraction((-1) ** (j - 1))
    if MUT == "red-sign":
        g = {k: abs(v) for k, v in g.items()}
    P = plethysm(Zord, g, N)
    for lam in (l for n in range(7) for l in int_partitions(n)):
        ok(P.get(ctype(lam, N), 0) == Zred.get(ctype(lam, N), 0), f"R Z_Red {lam}")
    # types of Red: Z_Red(x, x^2, ...)
    types = [sum(v for m, v in Zred.items() if deg(m) == n) for n in range(7)]
    return ord_counts, red_counts, types


# ============================================================ H: chains

def cut_middle(ch, U):
    """Cha -> (1+X)(1 + sum_n E2(X^n)); structure ('pt' or None, None or frozenset{list1, list2})"""
    if len(U) == 0:
        return (None, None)
    if len(U) == 1:
        return (next(iter(U)), None)
    edges = ch[1]
    adj = {u: set() for u in U}
    for e in edges:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    end = min((u for u in U if len(adj[u]) == 1), key=repr)
    path, prev = [end], None
    while len(path) < len(U):
        nx = [v for v in adj[path[-1]] if v != prev][0]
        prev = path[-1]
        path.append(nx)
    m = len(path)
    h = m // 2
    left = tuple(path[:h])
    right = tuple(reversed(path[m - h:]))
    mid = path[h] if m % 2 else None
    return (mid, frozenset([left, right]))


def section_H():
    from collections import Counter
    for n in range(0, 7):
        U = list(range(n))
        chs = list(sp_Cha(frozenset(U)))
        imgs = [cut_middle(c, U) for c in chs]
        ok(len(set(imgs)) == len(imgs), f"H injective n={n}")
        # target count: (1+X)(1+sum E2(X^m)) on n points
        tgt = 0
        for mid in (0, 1):
            r = n - mid
            if r == 0:
                tgt += 1
            elif r % 2 == 0:
                h = r // 2
                tgt += comb(n, mid) * factorial(r) // 2
        ok(len(chs) == tgt, f"H count n={n} {len(chs)} vs {tgt}")
        if n <= 5:
            for p in permutations(U):
                s = dict(zip(U, p))
                for c in chs:
                    a = cut_middle(transport(c, s), U)
                    b = relabel_mixed(cut_middle(c, U), s)
                    ok(a == b, "H natural")
    # Z_Cha closed form (1+x1)(1 + (x1^2/(1-x1^2) + x2/(1-x2))/2)
    Zc = Z_brute(sp_Cha, N)
    one = {tuple([0] * N): Fraction(1)}
    x1 = {tuple([1] + [0] * (N - 1)): Fraction(1)}
    t = {}
    for j in range(1, N // 2 + 1):
        m = [0] * N
        m[0] = 2 * j
        t[tuple(m)] = Fraction(1, 2)
        m = [0] * N
        m[1] = j
        t[tuple(m)] = t.get(tuple(m), 0) + Fraction(1, 2)
    if MUT == "cha-x2":
        t = {k: v for k, v in t.items() if k[1] == 0}
    pred = mul(add(one, x1), add(one, t))
    for lam in (l for n in range(N + 1) for l in int_partitions(n)):
        ok(pred.get(ctype(lam, N), 0) == Zc.get(ctype(lam, N), 0), f"H Z_Cha {lam}")


# ============================================================ O: octopuses

def lucas(n):
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def log_one_minus_inv(poly):
    """log 1/(1 - p) = sum_j p^j / j for p without constant term"""
    r = {}
    for j in range(1, N + 1):
        r = add(r, scale(power(poly, j), Fraction(1, j)))
    return r


def section_O():
    Lodd = lambda U: (s for s in sp_L(U) if len(U) % 2 == 1)
    OctOdd = compose(sp_C, Lodd)
    for n in range(1, N + 1):
        c = len(list(OctOdd(frozenset(range(n)))))
        ok(c == factorial(n - 1) * (lucas(n) + (-1) ** (n + 1) - 1), f"O odd count n={n}: {c}")
    Zbr = Z_brute(OctOdd, N)
    # sum_k phi(k)/k log((1 - x_k^2)/(1 - x_k - x_k^2)) = sum_k phi(k)/k (log 1/(1-x_k-x_k^2) - log 1/(1-x_k^2))
    pred = {}
    for k in range(1, N + 1):
        xk = {tuple(1 if i == k - 1 else 0 for i in range(N)): Fraction(1)}
        a = log_one_minus_inv(add(xk, power(xk, 2)))
        b = log_one_minus_inv(power(xk, 2))
        pred = add(pred, scale(add(a, scale(b, -1)), Fraction(phi(k), k)))
    for lam in (l for n in range(N + 1) for l in int_partitions(n)):
        ok(pred.get(ctype(lam, N), 0) == Zbr.get(ctype(lam, N), 0), f"O Z odd {lam}")
    # regular octopuses: sum_n C(X^n) ; X^n = L restricted to size n
    def OctReg(U):
        for nn in range(1, len(U) + 1):
            Ln = (lambda nn: (lambda V: sp_L(V) if len(V) == nn else iter(())))(nn)
            yield from compose(sp_C, Ln)(U)
    Zr = Z_brute(OctReg, N)
    for n in range(1, N + 1):
        lab = len(list(OctReg(frozenset(range(n)))))
        sig = sum(d for d in range(1, n + 1) if n % d == 0)
        ok(Fraction(lab, factorial(n)) == Fraction(sig, n), f"O reg labelled {n}")
        types = sum(v for m, v in Zr.items() if deg(m) == n)
        ok(types == sum(1 for d in range(1, n + 1) if n % d == 0), f"O reg types {n}")
    pred = {}
    for k in range(1, N + 1):
        for nn in range(1, N + 1):
            if k * nn > N:
                continue
            xkn = {tuple(nn if i == k - 1 else 0 for i in range(N)): Fraction(1)}
            pred = add(pred, scale(log_one_minus_inv(xkn), Fraction(phi(k), k)))
    for lam in (l for n in range(N + 1) for l in int_partitions(n)):
        ok(pred.get(ctype(lam, N), 0) == Zr.get(ctype(lam, N), 0), f"O Z reg {lam}")


# ============================================================ S: series exercises

def mobius(n):
    r, m, p = 1, n, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r


def section_S():
    # Stirling numbers from brute force: cycles of permutations, blocks of partitions
    M = 7
    c = [[0] * (M + 2) for _ in range(M + 2)]
    S = [[0] * (M + 2) for _ in range(M + 2)]
    for n in range(M + 1):
        for p in permutations(range(n)):
            seen, k = set(), 0
            for u in range(n):
                if u not in seen:
                    k += 1
                    v = u
                    while v not in seen:
                        seen.add(v)
                        v = p[v]
            c[n][k] += 1
        for pi in set_partitions(range(n)):
            S[n][len(pi)] += 1
    for n in range(M):
        for k in range(1, M):
            ok(S[n + 1][k] == S[n][k - 1] + k * S[n][k], "S 2.15 c i")
            ok(c[n + 1][k] == c[n][k - 1] + n * c[n][k], "S 2.15 c ii")
    for n in range(M + 1):
        for x in range(-5, 8):
            fall = 1
            for i in range(n):
                fall *= (x - i)
            ok(sum((-1) ** (n - k) * c[n][k] * x ** k for k in range(n + 1)) == fall, "S 2.15 d i")
            ok(sum(S[n][k] * __import__('math').prod(x - i for i in range(k)) for k in range(n + 1)) == x ** n, "S 2.15 d ii")
    # 2.16: types of S versus E~(C~(x))
    ZS = Z_brute(sp_S, N)
    tS = [sum(v for m, v in ZS.items() if deg(m) == n) for n in range(N + 1)]
    ok(tS == [1, 1, 2, 3, 5, 7, 11], f"S types of S {tS}")
    ok([1, 1, 2, 4, 8, 16, 32][3] != tS[3], "S 2.16 differ at 3")
    # 2.21 a: Z_C (brute) = sum phi(k)/k log 1/(1-x_k)
    ZC = Z_brute(sp_C, N)
    pred = {}
    for k in range(1, N + 1):
        xk = {tuple(1 if i == k - 1 else 0 for i in range(N)): Fraction(1)}
        pred = add(pred, scale(log_one_minus_inv(xk), Fraction(phi(k), k)))
    for lam in (l for n in range(N + 1) for l in int_partitions(n)):
        ok(pred.get(ctype(lam, N), 0) == ZC.get(ctype(lam, N), 0), f"S Z_C {lam}")
    # 2.20 Moebius inversion on Z_C and b = log Z_S = sum_k (Z_C)_k / k
    b = {}
    for k in range(1, N + 1):
        b = add(b, scale(adams(ZC, k), Fraction(1, k)))
    a = {}
    for k in range(1, N + 1):
        mu = 1 if MUT == "moebius" else mobius(k)
        a = add(a, scale(adams(b, k), Fraction(mu, k)))
    ok(a == {m: v for m, v in ZC.items() if deg(m) >= 1}, "S 2.20 inversion of Z_C")
    # log Z_S via exp: check exp(b) = Z_S
    e = {tuple([0] * N): Fraction(1)}
    term = {tuple([0] * N): Fraction(1)}
    for j in range(1, N + 1):
        term = scale(mul(term, b), Fraction(1, j))
        e = add(e, term)
    ok(e == ZS, "S (2.19) b: exp sum (Z_C)_k/k = Z_S")
    # 2.22 on graphs: Z_{G^c} = sum mu(k)/k log Z_G(x_k, ...), degree 4
    D = 4
    ZG = Z_brute(sp_G, D)
    Gc = lambda U: (g for g in sp_G(U) if U and connected(g[1], U))
    ZGc = Z_brute(Gc, D)
    lg = {}
    t = add(ZG, {tuple([0] * N): Fraction(-1)})
    for j in range(1, D + 1):
        lg = add(lg, scale(power(t, j, D), Fraction((-1) ** (j - 1), j)))
    pred = {}
    for k in range(1, D + 1):
        pred = add(pred, scale(adams(lg, k, D), Fraction(mobius(k), k)))
    for lam in (l for n in range(D + 1) for l in int_partitions(n)):
        ok(pred.get(ctype(lam, N), 0) == ZGc.get(ctype(lam, N), 0), f"S 2.22 c {lam}")
    # 2.18: End types 1,1,3,7,19,47 from Z_S o Z_A, and Z_End by brute force (n <= 5)
    ZA = Z_brute(rooted_trees, 5)
    tA = [sum(v for m, v in ZA.items() if deg(m) == n) for n in range(6)]
    ok(tA == [0, 1, 1, 2, 4, 9], f"S A types {tA}")
    def End(U):
        U = sorted(U)
        for p in product(U, repeat=len(U)):
            yield ("End", frozenset(zip(U, p)))
    ZE = Z_brute(End, 5)
    P = plethysm(ZS, ZA, 5)
    for lam in (l for n in range(6) for l in int_partitions(n)):
        ok(P.get(ctype(lam, N), 0) == ZE.get(ctype(lam, N), 0), f"S 2.18 Z_End {lam}")
    tE = [sum(v for m, v in ZE.items() if deg(m) == n) for n in range(6)]
    ok(tE == [1, 1, 3, 7, 19, 47], f"S End types {tE}")


def connected(edges, U):
    U = list(U)
    if not U:
        return False
    seen, st = {U[0]}, [U[0]]
    while st:
        u = st.pop()
        for e in edges:
            if u in e:
                for v in e:
                    if v not in seen:
                        seen.add(v)
                        st.append(v)
    return len(seen) == len(U)


# ============================================================ P: set successor

def succ(U):
    return U | frozenset([U])


def section_P():
    def ext(sig, U, V):
        """sigma: U -> V (dict); canonical extension U+ -> V+ sending U to V"""
        e = dict(sig)
        e[U] = U if MUT == "succ" else V
        return e
    atoms = [frozenset([i]) for i in range(9)]  # distinct hereditarily finite sets as labels
    sets = [frozenset(atoms[0:3]), frozenset(atoms[3:6]), frozenset(atoms[6:9])]
    for U in sets:
        ok(U not in U and len(succ(U)) == len(U) + 1, "P |U+| = |U|+1")
    U, V, W = sets
    for p in permutations(sorted(V, key=repr)):
        s = dict(zip(sorted(U, key=repr), p))
        for q in permutations(sorted(W, key=repr)):
            t = dict(zip(sorted(V, key=repr), q))
            ts = {u: t[s[u]] for u in U}
            es, et, ets = ext(s, U, V), ext(t, V, W), ext(ts, U, W)
            ok(sorted(es.values(), key=repr) == sorted(succ(V), key=repr), "P bijection")
            ok({x: et.get(es[x]) for x in succ(U)} == ets, "P (ts)+ = t+ s+")
            # transport of linear orders on U+ along the extension is a functor
            for lo in list(permutations(sorted(succ(U), key=repr)))[:6]:
                a = tuple(et.get(es[x]) for x in lo)
                b = tuple(ets[x] for x in lo)
                ok(a == b, "P F'[ts] = F'[t]F'[s] on L")


if __name__ == "__main__":
    section_T()
    section_B()
    section_U()
    oc, rc, rt = section_R()
    section_H()
    section_O()
    section_S()
    section_P()
    print("orders", oc, "reduced", rc, "reduced types", rt)
    print(f"{CHECKS} checks, {FAIL} failures" + (f" (mutation {MUT})" if MUT else ""))
    sys.exit(1 if FAIL else 0)
