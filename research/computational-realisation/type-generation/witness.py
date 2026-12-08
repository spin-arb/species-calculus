"""Finite checks for library/realisations/type-generation.md.
Run: python3 witness.py [--quick]     Exit status 0 iff every check passes.
Standard library only.  The frozen rule is in log.md.
"""
import sys, os, time, random
from fractions import Fraction
from math import factorial, comb, gcd
from itertools import permutations
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import typegen as T

QUICK = "--quick" in sys.argv
fails, checks = [], 0
def check(name, cond, quiet=False):
    global checks
    checks += 1
    if not cond:
        fails.append(name); print("FAIL " + name)
    elif not quiet:
        print("ok   " + name)
    return cond

# ------------------------------------------------------------------ species zoo
def zoo():
    """(name, species, brute-force max order).  Fresh objects each call (memo)."""
    ONE, X, E, L, C, S, E_ = T.One(), T.Xs(), T.Ek(), T.Ls(), T.Cs(), T.Ss(), T.Ek
    A, P, AL = T.rooted_trees(), T.parenthesizations(), T.plane_trees()
    XE = T.Prod(X, E)
    return [
        ("1", ONE, 6), ("X", X, 6), ("E", E, 6), ("E2", E_(2), 6), ("L", L, 6),
        ("C", C, 6), ("S", S, 6),
        ("L+C", T.Sum(L, C), 6), ("E.L", T.Prod(E, L), 6), ("C.C", T.Prod(C, C), 6),
        ("E2.C", T.Prod(E_(2), C), 6), ("X.S", T.Prod(X, S), 6),
        ("E(C)", T.Comp(E, C), 6), ("E(X.E)", T.Comp(E, XE), 6), ("C(X.L)", T.Comp(C, T.Prod(X, L)), 6),
        ("L(C)", T.Comp(L, C), 6), ("C(E2)", T.Comp(C, E_(2)), 6), ("S(E2+X)", T.Comp(S, T.Sum(E_(2), X)), 6),
        ("C(C)", T.Comp(C, C), 6), ("S(C)", T.Comp(S, C), 5), ("E3(X.E)", T.Comp(E_(3), XE), 6),
        ("L(X+X)", T.Comp(L, T.Sum(X, X)), 6), ("C(X+X)", T.Comp(C, T.Sum(X, X)), 6),
        ("C'", T.Der(C), 6), ("S'", T.Der(S), 6), ("E(C)'", T.Der(T.Comp(E, C)), 5),
        ("(C.C)'", T.Der(T.Prod(C, C)), 6), ("C''", T.Der(T.Der(C)), 6), ("S(C)'", T.Der(T.Comp(S, C)), 5),
        ("C*", T.Point(C), 6), ("S*", T.Point(S), 6), ("L(C)*", T.Point(T.Comp(L, C)), 5),
        ("C'(A)", T.Comp(T.Der(C), A), 5), ("C*(A)", T.Comp(T.Point(C), A), 5),
        ("CxC", T.Cart(C, C), 6), ("CxL", T.Cart(C, L), 6), ("SxS", T.Cart(S, S), 5),
        ("Cx(E2.E)", T.Cart(C, T.Prod(E_(2), E)), 6), ("C'xC", T.Cart(T.Der(C), C), 6),
        ("E(CxC)", T.Comp(E, T.Cart(C, C)), 5), ("(CxC)'", T.Der(T.Cart(C, C)), 5),
        ("A", A, 6), ("P", P, 6), ("A_L", AL, 6), ("A'", T.Der(A), 5), ("A*", T.Point(A), 6),
        ("C(A)", T.Comp(C, A), 6), ("S(A)", T.Comp(S, A), 6), ("AxA", T.Cart(A, A), 4),
    ]

# ------------------------------------------------------------------ brute force
def orbit_ids(F, U, Es):
    n = len(U)
    parent = {s: s for s in Es}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    gens = []
    if n >= 2:
        gens.append({U[0]: U[1], U[1]: U[0], **{u: u for u in U[2:]}})
        gens.append({U[i]: U[(i + 1) % n] for i in range(n)})
    for s in Es:
        for g in gens:
            t = F.transport(s, g)
            a, b = find(s), find(t)
            if a != b: parent[a] = b
    return {s: find(s) for s in Es}

def brute_checks(name, F, nmax):
    ok = True
    for n in range(nmax + 1):
        U = tuple(range(n))
        Es = F.enum(U)
        Eset = set(Es)
        cnt = F.count(n)
        ok &= check(f"{name} n={n}: definitional enumeration has count(n) = {cnt} distinct structures",
                    len(Es) == len(Eset) == cnt, quiet=True)
        # (a) unranking is a bijection onto the enumeration; ranking inverts it
        Us = [F.unrank(U, r) for r in range(cnt)]
        ok &= check(f"{name} n={n}: unrank bijective onto F[n]", set(Us) == Eset and len(set(Us)) == cnt, quiet=True)
        ok &= check(f"{name} n={n}: rank o unrank = id", all(F.rank(U, s) == r for r, s in enumerate(Us)), quiet=True)
        # (b) naturality for order-preserving relabelling onto foreign labels in a scrambled order
        rnd = random.Random(1000 * n + len(name))
        lab2 = [("u", i) for i in range(n)]; rnd.shuffle(lab2); lab2 = tuple(lab2)
        sig = {U[i]: lab2[i] for i in range(n)}
        ok &= check(f"{name} n={n}: sigma.unrank_U(r) = unrank_sigmaU(r)",
                    all(F.transport(s, sig) == F.unrank(lab2, r) for r, s in enumerate(Us)), quiet=True)
        # (c), (d), (e): types
        oid = orbit_ids(F, U, Es)
        TY = F.types(n)
        reps = [t.rep for t in TY]
        ok &= check(f"{name} n={n}: type representatives are structures", all(r in Eset for r in reps), quiet=True)
        ok &= check(f"{name} n={n}: {len(reps)} types, pairwise non-isomorphic, exhaustive",
                    len({oid[r] for r in reps}) == len(reps) == len(set(oid.values())), quiet=True)
        perms = list(permutations(U))
        for t in TY:
            stab = {p for p in perms if F.transport(t.rep, dict(zip(U, p))) == t.rep}
            G = T.closure(t.gens, n) if n else {()}
            ok &= check(f"{name} n={n}: <gens> = brute stabiliser, order {t.order}",
                        G == stab and t.order == len(stab), quiet=True)
        ok &= check(f"{name} n={n}: sum n!/|Aut| = count", sum(Fraction(factorial(n), t.order) for t in TY) == cnt, quiet=True)
    print(("ok   " if ok else "FAIL ") + f"{name}: brute force (a)-(e) for n <= {nmax}")
    return ok

# ------------------------------------------------------------------ independent cycle-index calculus
def parts_of(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in parts_of(n - k, k): yield (k,) + p

def zee(lam):
    z = 1
    for i, m in Counter(lam).items(): z *= i ** m * factorial(m)
    return z

def phi(n): return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

def zadd(a, b):
    r = Counter(a)
    for k, v in b.items(): r[k] += v
    return {k: v for k, v in r.items() if v}

def zmul(a, b, N):
    r = Counter()
    for k1, v1 in a.items():
        d1 = sum(k1)
        for k2, v2 in b.items():
            if d1 + sum(k2) <= N:
                r[tuple(sorted(k1 + k2, reverse=True))] += v1 * v2
    return {k: v for k, v in r.items() if v}

def zscale(a, i, N):
    return {tuple(i * p for p in k): v for k, v in a.items() if i * sum(k) <= N}

def zpleth(f, g, N):
    gi = {i: zscale(g, i, N) for i in range(1, N + 1)}
    out, cache = {}, {}
    def mono(lam):
        if lam not in cache:
            r = {(): Fraction(1)}
            for p in lam: r = zmul(r, gi[p], N)
            cache[lam] = r
        return cache[lam]
    for lam, c in f.items():
        out = zadd(out, {k: c * v for k, v in mono(lam).items()})
    return out

def zder(a):
    r = Counter()
    for k, v in a.items():
        m1 = k.count(1)
        if m1:
            l = list(k); l.remove(1); r[tuple(l)] += v * m1
    return dict(r)

def zpoint(a):
    return {k: v * k.count(1) for k, v in a.items() if k.count(1)}

def zcart(a, b):
    return {k: a[k] * b[k] * zee(k) for k in a if k in b and a[k] * b[k]}

def Z(F, N, memo):
    key = id(F)
    if key in memo:
        if memo[key] is None: raise RecursionError
        return memo[key]
    if isinstance(F, T.Rec):
        memo[key] = {}
        for _ in range(N + 1):
            memo[key] = {k: v for k, v in Z(F.body, N, {**memo_base(memo, F)}).items()}
        return memo[key]
    memo[key] = None
    if isinstance(F, T.One): r = {(): Fraction(1)}
    elif isinstance(F, T.Xs): r = {(1,): Fraction(1)}
    elif isinstance(F, T.Ek): r = {lam: Fraction(1, zee(lam)) for n in range(N + 1) if F.ok(n) for lam in parts_of(n)}
    elif isinstance(F, T.Ls): r = {(1,) * n: Fraction(1) for n in range(N + 1)}
    elif isinstance(F, T.Ss): r = {lam: Fraction(1) for n in range(N + 1) for lam in parts_of(n)}
    elif isinstance(F, T.Cs):
        r = Counter()
        for n in range(1, N + 1):
            for d in range(1, n + 1):
                if n % d == 0: r[(d,) * (n // d)] += Fraction(phi(d), n)
        r = dict(r)
    elif isinstance(F, T.Sum): r = zadd(Z(F.F, N, memo), Z(F.G, N, memo))
    elif isinstance(F, T.Prod): r = zmul(Z(F.F, N, memo), Z(F.G, N, memo), N)
    elif isinstance(F, T.Comp): r = zpleth(Z(F.F, N, memo), Z(F.G, N, memo), N)
    elif isinstance(F, T.Der): r = zder(Z(F.F, N + 1, {}))
    elif isinstance(F, T.Point): r = zpoint(Z(F.F, N, memo))
    elif isinstance(F, T.Cart): r = zcart(Z(F.F, N, memo), Z(F.G, N, memo))
    else: raise TypeError(F)
    r = {k: v for k, v in r.items() if sum(k) <= N}
    memo[key] = r
    return r

def memo_base(memo, F):
    """Memo for one Picard step of a recursive species: keep the current
    approximation of F itself, forget everything that depends on it."""
    return {id(F): memo[id(F)]}

def type_counts(z, N):
    return [sum((v for k, v in z.items() if sum(k) == n), Fraction(0)) for n in range(N + 1)]

def series_checks(name, F, N):
    z = Z(F, N, {})
    tc = type_counts(z, N)
    lab = [factorial(n) * z.get((1,) * n, 0) for n in range(N + 1)]
    got_t = [len(F.types(n)) for n in range(N + 1)]
    got_l = [F.count(n) for n in range(N + 1)]
    ok = check(f"{name}: type counts = Z_F(x,x^2,...) to degree {N}: {got_t}", got_t == tc)
    ok &= check(f"{name}: labelled counts = n! [p1^n] Z_F to degree {N}", got_l == lab, quiet=True)
    return ok

# ------------------------------------------------------------------ run
t0 = time.time()
print("§1 brute force: unranking, naturality, types and automorphism groups")
for name, F, nb in zoo():
    brute_checks(name, F, min(nb, 5) if QUICK else nb)
print(f"   ({time.time() - t0:.0f} s)")

print("§2 type counts against the cycle-index calculus (Thm 1.13 b with Prop. 2.3, 2.10, Thm 2.15, Prop. 2.25, 2.33, 2.38)")
NS = 8 if QUICK else 10
heavy = {"SxS": 6, "AxA": 6, "CxC": 7, "CxL": 7, "Cx(E2.E)": 7, "C'xC": 7, "E(CxC)": 7, "(CxC)'": 7, "S(C)'": 9, "E(C)'": 9}
for name, F, nb in zoo():
    series_checks(name, F, min(NS, heavy.get(name, NS)))
print(f"   ({time.time() - t0:.0f} s)")

print("§3 the two substitution paths agree (Young shortcut vs generic Schreier orbits)")
for name in ["E(C)", "E(X.E)", "E3(X.E)", "A", "S(A)"]:
    F1 = dict((n, f) for n, f, _ in zoo())[name]
    a = [[(t.rep, t.order) for t in F1.types(n)] for n in range(8)]
    T.MUT.add("comp-no-young")
    F2 = dict((n, f) for n, f, _ in zoo())[name]
    b = [[(t.rep, t.order) for t in F2.types(n)] for n in range(8)]
    T.MUT.discard("comp-no-young")
    check(f"{name}: identical representatives and orders through n = 7 on both paths", a == b)

print("§4 molecular cross-check against molecular-algebra (shared: its conjugacy classifier only)")
sys.path.insert(0, os.path.join(HERE, "..", "molecular-newton"))
import molalg as M
NM = 6 if QUICK else 7
def picard(H):
    Y = M.zero(NM)
    for _ in range(NM + 1): Y = H(Y)
    return Y
mol = {"A": picard(lambda Y: M.X(NM) * M.E(Y)),
       "P": picard(lambda Y: M.X(NM) + M.Ek(Y, 2)),
       "A_L": picard(lambda Y: M.X(NM) * M.L(Y))}
for name, F in [("A", T.rooted_trees()), ("P", T.parenthesizations()), ("A_L", T.plane_trees())]:
    for n in range(1, NM + 1):
        ours = Counter(M.R.classify(n, t.gens) for t in F.types(n))
        theirs = Counter({k: v for k, v in mol[name].deg(n).d.items()})
        check(f"{name} n={n}: stabiliser classes of generated types = molecular decomposition ({sum(ours.values())} types)",
              ours == theirs, quiet=n < NM)
print(f"   ({time.time() - t0:.0f} s)")

print("§5 mutations: each deliberately wrong rule must be detected")
def detects(mut, name, n):
    T.MUT.add(mut)
    try:
        F = dict((k, f) for k, f, _ in zoo())[name]
        before = len(fails)
        global checks
        saved = checks
        # run silently, then restore the failure list
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            try:
                brute_checks(name, F, n); series_checks(name, F, n)
            except Exception:
                fails.append("exception")
        caught = len(fails) > before
        del fails[before:]
        checks = saved
    finally:
        T.MUT.discard(mut)
    check(f"mutation {mut} on {name} detected", caught)
for mut, name, n in [("prod-aut-sum", "C.C", 4), ("comp-no-orbits", "C(C)", 4), ("der-no-orbits", "S'", 4),
                     ("cart-one-coset", "CxC", 4), ("asm-anchor-last", "E(C)", 4), ("S-no-swap", "S", 4)]:
    detects(mut, name, n)

print("§6 beyond brute force: rooted trees, plane trees, parenthesizations")
NB = 10 if QUICK else 13
for name, F, lab in [("A", T.rooted_trees(), lambda n: n ** (n - 1) if n else 0),
                     ("P", T.parenthesizations(), lambda n: (factorial(2 * n - 2) // (2 ** (n - 1) * factorial(n - 1))) if n else 0),
                     ("A_L", T.plane_trees(), lambda n: factorial(2 * n - 2) // factorial(n - 1) if n else 0)]:
    t1 = time.time()
    tys = [F.types(n) for n in range(NB + 1)]
    check(f"{name}: sum n!/|Aut| = closed form for n <= {NB}",
          all(sum(Fraction(factorial(n), t.order) for t in tys[n]) == lab(n) for n in range(NB + 1)))
    z = Z(F, NB, {})
    check(f"{name}: type counts = cycle index for n <= {NB}: {[len(t) for t in tys]}", [len(t) for t in tys] == type_counts(z, NB))
    asym = [sum(1 for t in tys[n] if t.order == 1) for n in range(NB + 1)]
    prof = {n: sorted(Counter(t.order for t in tys[n]).items()) for n in range(NB + 1)}
    print(f"   {name} asymmetric types: {asym}")
    print(f"   {name} largest |Aut| by n: {[max((t.order for t in tys[n]), default=0) for n in range(NB + 1)]}  ({time.time() - t1:.1f} s)")

print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
sys.exit(1 if fails else 0)
