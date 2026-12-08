"""Finite checks for library/realisations/fixed-structures.md.
Run: python3 witness.py [--quick]     Exit status 0 iff every check passes.
Standard library only.  The frozen rule (W1-W6) is in log.md.

Oracles are independent of fixrank.py: typegen's definitional enumeration and
transport (F.enum, F.transport), brute force over S_n, and type-generation's
own cycle-index calculus (its witness.py, definitions only, loaded unchanged).
"""
import sys, os, time, random
from math import factorial
from itertools import permutations
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fixrank as R
import typegen as T

QUICK = "--quick" in sys.argv
rng = random.Random(20261208)
fails, checks = [], 0
def check(name, cond, quiet=True):
    global checks
    checks += 1
    if not cond:
        fails.append(name); print("FAIL " + name)
    elif not quiet:
        print("ok   " + name)
    return cond

# type-generation's witness: zoo and cycle-index calculus, definitions only
TGW = os.path.join(HERE, "..", "type-generation", "witness.py")
src = open(TGW).read()
src = src[:src.index("# ------------------------------------------------------------------ run")]
tg = {"__name__": "tgw", "__file__": TGW}
_argv = sys.argv; sys.argv = [TGW]
exec(compile(src, TGW, "exec"), tg)
sys.argv = _argv

LIMIT = {"S(C)": 5, "E(C)'": 5, "S(C)'": 4, "L(C)*": 5, "C'(A)": 5, "C*(A)": 5, "SxS": 5,
         "E(CxC)": 5, "(CxC)'": 5, "A'": 5, "AxA": 4}

def zoo():
    return tg["zoo"]()

def all_perms_dict(n):
    for p in permutations(range(n)):
        yield {i: p[i] for i in range(n)}

def sigmas(n):
    """All of S_n for n <= 4; else one per cycle type and a random conjugate."""
    if n <= 4:
        return list(all_perms_dict(n))
    out = []
    for lam in R.partitions(n):
        s = R.std_perm(lam); out.append(s)
        p = list(range(n)); rng.shuffle(p)
        out.append({p[i]: p[s[i]] for i in range(n)})
    return out

def foreign(n):
    labs = [("v", i * 7 % 11, i) for i in range(n)]
    rng.shuffle(labs)
    return labs

# ------------------------------------------------------------------ W1, W2
def w12(name, F, nmax):
    ok = True
    for n in range(nmax + 1):
        U = tuple(range(n))
        Es = F.enum(U)
        Eset = set(Es)
        for sig in sigmas(n):
            lam = R.ctype(U, sig)
            c = R.fix_count(F, lam)
            brute = {s for s in Es if F.transport(s, sig) == s}
            got = [R.fix_unrank(F, U, sig, r) for r in range(c)]
            ok &= check(f"W1 {name} n={n} sig={lam}: distinct", len(set(got)) == len(got))
            ok &= check(f"W1 {name} n={n} sig={lam}: structures", all(s in Eset for s in got))
            ok &= check(f"W1 {name} n={n} sig={lam}: fixed", all(F.transport(s, sig) == s for s in got))
            ok &= check(f"W1 {name} n={n} sig={lam}: equals brute fixed set ({len(brute)})", set(got) == brute)
            for _ in range(2):
                V = foreign(n)
                tau = {U[i]: V[i] for i in range(n)}
                sig2 = {tau[x]: tau[sig[x]] for x in U}
                nat = all(F.transport(got[r], tau) == R.fix_unrank(F, tuple(V), sig2, r) for r in range(c))
                ok &= check(f"W2 {name} n={n} sig={lam}: natural", nat)
    print(("ok   " if ok else "FAIL ") + f"W1/W2 {name}: bijection onto brute Fix F[sigma], naturality, n <= {nmax}")
    return ok

# ------------------------------------------------------------------ W3
def w3(name, F, N):
    z = tg["Z"](F, N, {})
    ok = True
    for n in range(N + 1):
        tot = 0
        for lam in R.partitions(n):
            lam_d = tuple(sorted(lam, reverse=True))
            want = z.get(lam_d, 0) * tg["zee"](lam_d)
            got = R.fix_count(F, lam)
            ok &= check(f"W3 {name} lam={lam}: fix = z_lam [p_lam] Z_F", want == got)
            tot += got * (factorial(n) // R.zee(lam))
        tc = tg["type_counts"](z, N)[n]
        ok &= check(f"W3 {name} n={n}: sum fix/z = type count {tc}", tot == tc * factorial(n))
    print(("ok   " if ok else "FAIL ") + f"W3 {name}: fix counts = cycle-index coefficients to degree {N}")
    return ok

# ------------------------------------------------------------------ W4
def w4(name, F, nmax):
    ok = True
    for n in range(nmax + 1):
        U = tuple(range(n))
        Es = F.enum(U)
        orb = tg["orbit_ids"](F, U, Es)          # union-find under a transposition and an n-cycle
        types = set(orb.values())
        weight = defaultdict(int)
        ws = R.type_weights(F, n)
        tot = sum((f if "sampler-no-zee" in R.MUT else c * f) for _, c, f in ws)
        for lam, c, f in ws:
            sig = R.std_perm(lam)
            w = 1 if "sampler-no-zee" in R.MUT else c
            for r in range(f):
                weight[orb[R.fix_unrank(F, U, sig, r)]] += w
        ok &= check(f"W4 {name} n={n}: total = n! x {len(types)} types", tot == factorial(n) * len(types))
        ok &= check(f"W4 {name} n={n}: every type reached", set(weight) == types)
        ok &= check(f"W4 {name} n={n}: every type has weight exactly n!", all(v == factorial(n) for v in weight.values()))
    print(("ok   " if ok else "FAIL ") + f"W4 {name}: exact uniformity of type_unrank, n <= {nmax}")
    return ok

# ------------------------------------------------------------------ run
t0 = time.time()
NB = 5 if QUICK else 6
print("W1/W2: bijection onto the brute-force fixed set, and naturality")
for name, F, nb in zoo():
    w12(name, F, min(nb, NB, LIMIT.get(name, NB)))
print(f"   ({time.time() - t0:.0f} s)")

print("W3: fix counts against type-generation's cycle-index calculus")
NS = 7 if QUICK else 9
heavyZ = {"SxS": 6, "AxA": 6, "CxC": 7, "CxL": 7, "Cx(E2.E)": 7, "C'xC": 7, "E(CxC)": 7, "(CxC)'": 7, "S(C)'": 8, "E(C)'": 8}
for name, F, nb in zoo():
    w3(name, F, min(NS, heavyZ.get(name, NS)))
print(f"   ({time.time() - t0:.0f} s)")

print("W4: exact uniformity over isomorphism types")
N4 = 4 if QUICK else 5
cheap6 = {"A", "P", "A_L", "E(C)", "C(X.L)", "S", "C", "C.C", "E(X.E)", "C(E2)", "L(C)", "C(C)"}
for name, F, nb in zoo():
    w4(name, F, min(LIMIT.get(name, 6), 6 if (name in cheap6 and not QUICK) else N4))
print(f"   ({time.time() - t0:.0f} s)")

print("W5: mutations, each must be detected")
def fresh(name):
    return dict((n, f) for n, f, _ in zoo())[name]
def detects(mut, runs):
    R.MUT.add(mut)
    before = len(fails)
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for kind, name, n in runs:
            try:
                {"w12": w12, "w3": w3, "w4": w4}[kind](name, fresh(name), n)
            except Exception as e:
                fails.append(f"{mut}: exception {type(e).__name__}")
    R.MUT.discard(mut)
    caught = len(fails) > before
    del fails[before:]
    check(f"W5 mutation {mut} detected", caught, quiet=False)
detects("C-one-unit", [("w12", "C", 6), ("w3", "C", 7)])
detects("comp-no-residues", [("w12", "C(C)", 6), ("w3", "A", 8)])
detects("cycles-by-label", [("w12", "C", 5), ("w12", "S", 5), ("w12", "E(C)", 5)])
detects("sampler-no-zee", [("w4", "A", 5), ("w4", "C", 4)])
print(f"   ({time.time() - t0:.0f} s)")

print("W6: scale (observation, not a gate)")
def otter(N):
    """Unlabelled rooted trees by the classical recurrence (independent of species code)."""
    a = [0, 1]
    for n in range(1, N):
        s = sum(sum(d * a[d] for d in range(1, k + 1) if k % d == 0) * a[n - k + 1] for k in range(1, n + 1))
        a.append(s // n)
    return a
OT = otter(25)
for name, F, ns in [("A", T.rooted_trees(), [10, 15, 20, 25]), ("P", T.parenthesizations(), [10, 15, 20, 25]),
                    ("S(A)", T.Comp(T.Ss(), T.rooted_trees()), [8, 12, 16]),
                    ("C(X.L)", T.Comp(T.Cs(), T.Prod(T.Xs(), T.Ls())), [8, 12, 16])]:
    if QUICK: ns = ns[:2]
    for n in ns:
        t1 = time.time()
        ws = R.type_weights(F, n)
        t2 = time.time()
        for _ in range(20): s = R.random_type(F, n, rng, ws)
        t3 = time.time()
        sup = F.support(s) if hasattr(F, "support") else None
        check(f"W6 {name} n={n}: sample has support [n]", sup == frozenset(range(n)))
        if name == "A":
            check(f"W6 A n={n}: type total / n! = Otter recurrence {OT[n]}", R.type_total(F, n) == OT[n] * factorial(n), quiet=False)
        print(f"     {name} n={n}: types {R.type_total(F, n) // factorial(n)}, {len(ws)} cycle types with fix > 0; "
              f"weights {t2 - t1:.2f} s, 20 samples {t3 - t2:.2f} s")

print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
sys.exit(1 if fails else 0)
