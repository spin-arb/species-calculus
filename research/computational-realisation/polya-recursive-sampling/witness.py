"""Finite checks for library/realisations/polya-sampling.md.
Run: python3 witness.py [--quick]     Exit status 0 iff every check passes.
Standard library only.  The frozen rule (W1-W6) is in log.md.

Oracles independent of polya.py: type-generation's definitional enumeration,
transport, brute-force orbits and cycle-index calculus (its witness.py,
definitions only, loaded unchanged); fixed-structures' Burnside totals
(fixrank.type_total); an Otter-style recurrence for rooted trees written here.
"""
import sys, os, time, threading
from fractions import Fraction
from math import factorial
from itertools import permutations
HERE = os.path.dirname(os.path.abspath(__file__))
TGD = os.path.join(HERE, "..", "type-generation")
FRD = os.path.join(HERE, "..", "fixed-structure-ranking")
sys.path[:0] = [HERE, TGD, FRD]
import typegen as T
import fixrank as R
import polya as P

QUICK = "--quick" in sys.argv
fails, checks = [], 0
def check(name, cond, quiet=True):
    global checks
    checks += 1
    if not cond:
        fails.append(name)
        print(("  (mutant caught) " if name.startswith("[mut]") else "FAIL ") + name)
    elif not quiet:
        print("ok   " + name)
    return cond

TGW = os.path.join(TGD, "witness.py")
src = open(TGW).read()
src = src[:src.index("# ------------------------------------------------------------------ run")]
tg = {"__name__": "tgw", "__file__": TGW}
_argv = sys.argv; sys.argv = [TGW]
exec(compile(src, TGW, "exec"), tg)
sys.argv = _argv

LIMIT = {"S(C)": 5, "E(C)'": 5, "S(C)'": 4, "L(C)*": 5, "C'(A)": 5, "C*(A)": 5,
         "A'": 5, "S(E2+X)": 5, "C(C)": 5}
SERIES = {"S(C)": 8, "S(C)'": 7, "E(C)'": 8, "C'(A)": 8, "C*(A)": 8, "L(C)*": 8, "A'": 8}

def zoo():
    out = []
    for name, F, _ in tg["zoo"]():
        out.append((name, F))
    return out

# ------------------------------------------------------------------ exact explorer
class Branch(Exception):
    def __init__(self, ws): self.ws = ws

def explore(S, n):
    """Run the sampler's own code on every choice path; exact probabilities."""
    out = {}
    stack = [((), Fraction(1))]
    while stack:
        prefix, p = stack.pop()
        pos = [0]
        def pick(ws, prefix=prefix, pos=pos):
            if pos[0] < len(prefix):
                i = prefix[pos[0]]; pos[0] += 1; return i
            raise Branch(list(ws))
        try:
            t = S.sample(n, pick)
        except Branch as b:
            W = sum(b.ws)
            for i, w in enumerate(b.ws):
                if w: stack.append((prefix + (i,), p * Fraction(w, W)))
            continue
        out[t] = out.get(t, 0) + p
    return out

def brute_classes(F, n):
    U = tuple(range(n))
    Es = F.enum(U)
    ids = tg["orbit_ids"](F, U, Es)
    return Es, ids

def exact_check(name, F, n, tag=""):
    """W2 at order n; returns True iff uniform over the brute-force orbits."""
    S = P.Sampler(F, T)
    tn = S.count(n)
    Es, ids = brute_classes(F, n)
    orbits = set(ids[s] for s in Es) if isinstance(ids, dict) else set(ids)
    if not check(f"{tag}{name} n={n}: t_n = number of brute-force orbits ({tn} vs {len(orbits)})", tn == len(orbits)):
        return False
    if tn == 0: return True
    dist = explore(S, n)
    ok = check(f"{tag}{name} n={n}: total probability 1", sum(dist.values()) == 1)
    Eset = set(Es)
    per = {}
    for t, p in dist.items():
        s = S.build(t)
        if not check(f"{tag}{name} n={n}: built structure valid for {t!r}", s in Eset):
            return False
        o = ids[s]
        per[o] = per.get(o, 0) + p
    ok &= check(f"{tag}{name} n={n}: canonical terms biject with orbits ({len(dist)} terms, {len(per)} orbits hit, {tn} types)",
                len(dist) == tn and len(per) == tn)
    ok &= check(f"{tag}{name} n={n}: every orbit has probability exactly 1/{tn}",
                all(v == Fraction(1, tn) for v in per.values()))
    return ok

# ------------------------------------------------------------------ W5: the cartesian obstruction
def set_partitions(U):
    U = list(U)
    if not U: yield []; return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)): yield p[:i] + [[first] + p[i]] + p[i + 1:]

def fix_par(lam):
    n = sum(lam); sig = R.std_perm(lam)
    c = 0
    for p in set_partitions(range(n)):
        key = frozenset(frozenset(b) for b in p)
        if frozenset(frozenset(sig[x] for x in b) for b in p) == key: c += 1
    return c

def w5(N):
    for n in range(N + 1):
        lams = list(R.partitions(n))
        par = [fix_par(l) for l in lams]
        perm = [R.zee(R.norm(l)) for l in lams]           # fix S[lam] = |centraliser| = z_lam
        t_par = sum(Fraction(f, R.zee(R.norm(l))) for f, l in zip(par, lams))
        t_s = sum(Fraction(f, R.zee(R.norm(l))) for f, l in zip(perm, lams))
        t_pp = sum(Fraction(f * f, R.zee(R.norm(l))) for f, l in zip(par, lams))
        t_ss = sum(Fraction(f * f, R.zee(R.norm(l))) for f, l in zip(perm, lams))
        check(f"W5 n={n}: Par~ = S~ ({t_par} = {t_s})", t_par == t_s)
        print(f"     n={n}: types Par = S = {t_s};  Par x Par: {t_pp};  S x S: {t_ss}")
        yield n, t_pp, t_ss

# ------------------------------------------------------------------ independent rooted-tree recurrence
def otter_rooted(N):
    a = [0, 1]
    for n in range(1, N):
        s = 0
        for k in range(1, n + 1):
            s += sum(d * a[d] for d in range(1, k + 1) if k % d == 0) * a[n - k + 1]
        a.append(s // n)
    return a

# ------------------------------------------------------------------ run
def main():
    t0 = time.time()
    Z = zoo()
    realised = []
    print("W1  counts against type-generation's cycle-index calculus and typegen types")
    for name, F in Z:
        try:
            S = P.Sampler(F, T)
        except P.NotRealised as e:
            check(f"{name}: refused only because it contains a cartesian product", "x" in name and "cartesian" in str(e))
            continue
        realised.append((name, F))
        N = SERIES.get(name, 10 if not QUICK else 7)
        tc = tg["type_counts"](tg["Z"](F, N, {}), N)
        got = [S.count(n) for n in range(N + 1)]
        check(f"W1 {name}: t_n = Z_F(x,x^2,...) to degree {N}: {got}", got == tc, quiet=False)
        lim = LIMIT.get(name, 6)
        check(f"W1 {name}: t_n = len(typegen types) to n={lim}",
              all(S.count(n) == len(F.types(n)) for n in range(lim + 1)))
    check(f"W1: {len(realised)} of {len(Z)} species realised; the {len(Z) - len(realised)} refused are exactly those containing x",
          len(Z) - len(realised) == sum(1 for nm, _ in Z if "x" in nm), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

    print("W2  exact output distribution of the sampler's own code, against brute-force orbits")
    for name, F in realised:
        lim = LIMIT.get(name, 6)
        if QUICK: lim = min(lim, 4)
        good = all(exact_check(name, F, n) for n in range(lim + 1))
        check(f"W2 {name}: exactly uniform over isomorphism types, n <= {lim}", good, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

    print("W3  beyond brute force")
    byname = dict(Z)
    W3 = ["E", "C", "S", "E(C)", "C(C)", "L(C)", "S(C)", "C(X+X)", "A", "P", "A_L", "C(A)", "S(A)", "S'", "C*", "A'"]
    NN = 12 if not QUICK else 9
    for name in W3:
        S = P.Sampler(byname[name], T)
        Fr = byname[name]
        try:
            ref = [R.type_total(Fr, n) // factorial(n) for n in range(NN + 1)]
        except Exception as e:
            check(f"W3 {name}: fixed-structures Burnside total computable ({e})", False); continue
        got = [S.count(n) for n in range(NN + 1)]
        check(f"W3 {name}: t_n = fixed-structures Burnside total / n! to n={NN}", got == ref, quiet=False)
    NA = 200 if not QUICK else 60
    A = P.Sampler(byname["A"], T)
    ot = otter_rooted(NA + 1)
    check(f"W3 A: t_n = Otter recurrence to n={NA}", all(A.count(n) == ot[n] for n in range(1, NA + 1)), quiet=False)
    check("W3 A: t_30 = 354426847597 (fixed-structures W6)", A.count(30) == 354426847597, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

    print("W4  mutations (each must be detected by W2)")
    MUTS = [("set-no-m", "E(C)", 4), ("setk-l1", "E2.C", 3), ("cyc-no-phi", "C(X+X)", 4),
            ("cyc-no-point", "C(A)", 4), ("cyc-no-canon", "C(X+X)", 3), ("L-der-end", "L(C)*", 3),
            ("sum-swap", "L+C", 3), ("cyc-sample-no-point", "C(A)", 5), ("set-sample-no-m", "A", 5), ("leibniz-left-only", "(C.C)'", 3)]
    for mut, name, n in MUTS:
        P.MUT.clear(); P.MUT.add(mut)
        F = {a: b for a, b, _ in tg["zoo"]()}[name]   # fresh objects
        bad = False
        old = fails[:], checks
        try:
            for k in range(n + 1):
                if not exact_check(name, F, k, tag="[mut] "):
                    bad = True; break
        except Exception as e:
            bad = True
        del fails[len(old[0]):]
        P.MUT.clear()
        check(f"W4 mutation {mut} on {name} detected", bad, quiet=False)

    print("W5  the cartesian obstruction: equal type series, different cartesian squares")
    rows = list(w5(5 if not QUICK else 4))
    check("W5: some n has Par x Par and S x S with different type counts", any(a != b for _, a, b in rows), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0

if __name__ == "__main__":
    threading.stack_size(512 * 1024 * 1024)
    rc = [1]
    th = threading.Thread(target=lambda: rc.__setitem__(0, main()))
    th.start(); th.join()
    sys.exit(rc[0])
