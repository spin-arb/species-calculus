"""Witness for multisort-type-ranking (frozen rules in log.md, Q1-Q7).
Run: python3 witness.py   (standard library only)."""
import sys, os, time, random
from itertools import product
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mstypes as MS, polyoracle as PO, zoo as Z
T, P, RK = MS.T, MS.P, MS.RK

FAIL = []
CHECKS = [0]
def ok(cond, msg):
    CHECKS[0] += 1
    if not cond: FAIL.append(msg)
    return cond

def contents(S, n):
    return [a for a in product(range(n + 1), repeat=S) if sum(a) <= n]

def q1_q2(name, b, S, W, nmax, R, report=True, limit=2000):
    """Counts against brute force (Q1) and the bijection (Q2)."""
    nq1 = nq2 = 0
    for a in contents(S, nmax):
        if sum(a) == 0: continue
        F, orc = MS.oracle_types(b, S, W, a)
        for w in product(range(sum(a) + 2), repeat=W):
            v = tuple(a) + tuple(w)
            want = orc.get(tuple(w), set())
            try:
                got = R.count(v)
            except Exception as e:
                ok(False, "%s Q1 %r raised %r" % (name, v, e)); continue
            nq1 += 1
            if not ok(got == len(want), "%s Q1 %r: %d vs oracle %d" % (name, v, got, len(want))): continue
            if 0 < got <= limit:
                nq2 += 1
                keys = []
                for r in range(got):
                    try:
                        m = R.unrank(v, r)
                        k, aa, ww = R.key(m)
                    except Exception as e:
                        ok(False, "%s Q2 %r r=%d raised %r" % (name, v, r, e)); break
                    ok(R.rank(m) == r, "%s Q2 rank(unrank(%r, %d))" % (name, v, r))
                    ok(tuple(aa) + tuple(ww) == v, "%s Q2 grade of %r r=%d is %r" % (name, v, r, (aa, ww)))
                    keys.append(k)
                ok(len(set(keys)) == len(keys), "%s Q2 %r: repeated type" % (name, v))
                ok(set(keys) == want, "%s Q2 %r: types differ from oracle" % (name, v))
    return nq1, nq2

def q3(name, b, S, W, R, nmax=4):
    n3 = 0
    for tot in range(1, nmax + 1):
        for v in MS.grades(tot, S + W):
            c = R.count(v)
            if not c: continue
            M0 = R.M_for(v)
            for r in range(min(c, 300)):
                keys = set()
                for M in (M0, 2 * M0, 4 * M0):
                    Rm, _ = R.at(M)
                    t = Rm.unrank(MS.enc(v, M), r)
                    keys.add(R.key((M, t))[0])
                n3 += 1
                ok(len(keys) == 1, "%s Q3 %r r=%d: rank depends on M" % (name, v, r))
    return n3

def q4(name, b, S, W, R, D):
    ev = PO.evaluate(b, S, W, D)
    n4 = 0
    for tot in range(1, D + 1):
        for v in MS.grades(tot, S + W):
            n4 += 1
            ok(R.count(v) == ev.get(v, 0), "%s Q4 %r: %d vs series %d" % (name, v, R.count(v), ev.get(v, 0)))
    return n4

def main():
    t0 = time.time()
    print("multisort-type-ranking witness")
    print("== Q1-Q4 on the frozen zoo (%d builders)" % len(Z.ZOO))
    for name, b, S, W, nmax in Z.ZOO:
        t = time.time()
        R = MS.MSRanker(b, S, W)
        n1, n2 = q1_q2(name, b, S, W, nmax, R)
        n3 = q3(name, b, S, W, R)
        D = 10 if S + W <= 2 else 8
        n4 = q4(name, b, S, W, R, D)
        print("  %-24s S=%d W=%d  Q1 %4d grades  Q2 %4d bijections  Q3 %4d ranks  Q4 %4d grades (|v|<=%d)  %.1fs"
              % (name, S, W, n1, n2, n3, n4, D, time.time() - t))

    print("== Q5 wrong rules (each must be detected)")
    small = [z for z in Z.ZOO if z[0] in ("E(t.C(X))", "A=X+Y.E(A)", "C(X+Y)", "E(X).L(Y)", "S(X+tY)")]
    for mut in ("base-digits", "M-equal", "swap-decode", "reach-drop"):
        MS.MUT.clear(); MS.MUT.add(mut)
        before = len(FAIL)
        for name, b, S, W, nmax in small:
            R = MS.MSRanker(b, S, W)
            try:
                q1_q2(name, b, S, W, 3, R, limit=200)
            except Exception as e:
                FAIL.append("raised %r" % e)
        caught = len(FAIL) - before
        del FAIL[before:]
        MS.MUT.clear()
        ok(caught > 0, "Q5 %s not detected" % mut)
        print("  %-12s detected by %d failing checks" % (mut, caught))

    print("== Q9 sparse counting = dense code")
    for name, b, S, W, nmax in Z.ZOO:
        t = time.time(); n9 = q9(name, b, S, W)
        print("  %-24s %5d grades/ranks compared  %.1fs" % (name, n9, time.time() - t))

    print("== Q6 pointwise-collective Cor. 2 (c): type series of F o (X + X^M + ... + X^(M^(n-1))) at sum alpha_i M^(i-1)")
    q6()

    print("== Q7 refusals")
    X = T.X
    cases = [
        ("derivative at base", lambda A, B: T.Der(A * B)),
        ("pointing at base", lambda A, B: T.Point(A * B)),
        ("cartesian at base", lambda A, B: T.Cart(T.E(A), T.E(B))),
        ("univariate X at base", lambda A, B: A * X),
        ("E applied to nothing at base", lambda A, B: A * T.E),
        ("sort atom in an outer operand", lambda A, B: T.Comp(A * T.X, B)),
    ]
    for label, bld in cases:
        try:
            R = MS.MSRanker(bld, 2)
            R.count((1, 1))
            refused = False
        except (MS.Refused, P.NotRealised):
            refused = True
        except Exception as e:
            refused = False; print("    (raised %r)" % e)
        ok(refused, "Q7 %s not refused" % label)
        print("  %-32s refused=%s" % (label, refused))

    print("checks %d, failures %d, %.0f s" % (CHECKS[0], len(FAIL), time.time() - t0))
    for f in FAIL[:40]: print("  FAIL", f)

def q9(name, b, S, W):
    K = S + W
    top = 6 if K <= 2 else 5
    n9 = 0
    MS.SPARSE = False
    Rd = MS.MSRanker(b, S, W)
    dense = {}
    for tot in range(1, top + 1):
        for v in MS.grades(tot, K):
            c = Rd.count(v)
            dense[v] = (c, [Rd.unrank(v, r)[1] for r in range(min(c, 300))])
    MS.SPARSE = True
    Rs = MS.MSRanker(b, S, W)
    for v, (c, terms) in dense.items():
        n9 += 1
        ok(Rs.count(v) == c, "%s Q9 %r count %d vs dense %d" % (name, v, Rs.count(v), c))
        for r, t in enumerate(terms):
            m = Rs.unrank(v, r)
            ok(m[1] == t, "%s Q9 %r r=%d: sparse term differs" % (name, v, r))
            ok(Rs.rank(m) == r, "%s Q9 %r r=%d: sparse rank" % (name, v, r))
            n9 += 1
    return n9

def q6():
    """Univariate type series of F o (X + X^M + ...), against o_F(sorted alpha) from the oracle."""
    cases = [("E", T.E, (2, 3)), ("C", T.C, (2, 3)), ("S", T.S, (2, 3)), ("L", T.L, (2, 3)),
             ("E2 (degree 2 only)", T.E_(2), (2,)), ("E3 (degree 3 only)", T.E_(3), (3,))]
    for label, F, ns in cases:
        for n in ns:
            k = n
            M = n + 1
            G = T.X
            for i in range(1, k):
                G = G + T.E_(M ** i)            # a block of M^i labels: one type of order M^i
            Rk = RK.Ranker(T.Comp(F, G), T)
            # o_F(sorted alpha): types of F o (X_1 + ... + X_k) of content alpha, by brute force
            def colour(*Xs):
                s = Xs[0]
                for x in Xs[1:]: s = s + x
                return T.Comp(F, s)
            bad = []
            for alpha in product(range(n + 1), repeat=k):
                if sum(alpha) != n: continue
                N = sum(ai * M ** i for i, ai in enumerate(alpha))
                _, orc = MS.oracle_types(colour, k, 0, alpha)
                want = len(orc.get((), set()))
                got = Rk.count(N)
                if got != want: bad.append((alpha, N, got, want))
            if label.startswith("E%d" % n):
                ok(not bad, "Q6 %s n=%d (concentrated in degree n): %r" % (label, n, bad[:3]))
            print("  F=%-20s n=%d M=%d: %d of %d contents disagree%s" % (label, n, M, len(bad),
                  sum(1 for al in product(range(n + 1), repeat=k) if sum(al) == n),
                  ("; e.g. alpha=%r at order %d: series %d, o_F %d" % bad[0]) if bad else ""))

if __name__ == "__main__":
    main()
