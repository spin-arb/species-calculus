"""Full orbit-type check, at n = 6, of the prime-order twists of graph-equation-uniqueness §9.

Uses the orbit-type calculus of graph-equation-n5 (orbit_types.py, twist.py), which writes
(E_k) directly in orbit-type counts over all 56 subgroup classes of S_6 and uses neither
Proposition 8 nor the Burnside computation of Proposition 11.  Each change is tested at the
one level it touches, with F = Gamma elsewhere: residuals of (E_{k-1}) and (E_k), and
positivity of Gamma_k + D.  Standard library only; about four minutes.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "graph-equation-n5"))
import orbit_types as ot  # noqa: E402
import twist as tw  # noqa: E402


def main():
    t0 = time.time()
    n = 6
    G = tw.P2(n)
    C = ot.Calculus(G)
    print(f"n = {n}: group and subgroups built ({time.time()-t0:.0f}s); {len(G.reps)} subgroup classes", flush=True)
    e = tw.triv(G)
    one = e  # the trivial subgroup, as a bitmask

    def free(k):
        return tw.make_type(G, one, [e] * k)

    c3 = tw.subgroup(G, ["(123)(456)"])        # fixes no vertex, so no edge
    c5 = tw.subgroup(G, ["(12345)"])           # fixes vertex 6 only, so no edge
    c3v = tw.subgroup(G, ["(123)"])            # fixes 4, 5, 6: visible (edges 45, 46, 56)
    print("f_L: <(123)(456)> =", G.fixQ(c3), "; <(12345)> =", G.fixQ(c5), "; <(123)> =", G.fixQ(c3v))
    ok = {}
    # Proposition 11 / Theorem 12, n = 6, p = 3: one free orbit traded for 3 x (<c>, regular labels)
    for k in (3, 6, 9, 12, 15):
        ok[("p3", k)] = tw.report(f"p=3 k={k}: -free + 3 x <(123)(456)> semiregular", G, C, k,
                                  [(free(k), -1), (tw.make_type(G, c3, [e] * (k // 3)), 3)])
    # p = 5 (n = 6 = 1 mod 5): admissible symmetry but no asymmetric graph with 5 or 10 edges
    for k in (5, 10):
        ok[("p5", k)] = tw.report(f"p=5 k={k}: -free + 5 x <(12345)> semiregular", G, C, k,
                                  [(free(k), -1), (tw.make_type(G, c5, [e] * (k // 5)), 5)])
    # the k = 6 and k = 9 twists twice (m = 2): only one free orbit, so not an actual set
    for k in (6, 9):
        ok[("m2", k)] = tw.report(f"control m=2 k={k}: -2 free + 6 x <(123)(456)>", G, C, k,
                                  [(free(k), -2), (tw.make_type(G, c3, [e] * (k // 3)), 6)])
    # controls: wrong multiplicity, and a visible symmetry
    ok[("mult2", 6)] = tw.report("control k=6: -free + 2 x <(123)(456)> (wrong multiplicity)", G, C, 6,
                                 [(free(6), -1), (tw.make_type(G, c3, [e, e]), 2)])
    ok[("visible", 6)] = tw.report("control k=6: -free + 3 x <(123)> semiregular (fixes edges 45, 46, 56)", G, C, 6,
                                   [(free(6), -1), (tw.make_type(G, c3v, [e, e]), 3)])
    g6, g9 = C.gamma(6), C.gamma(9)
    print("free orbits in Gamma_6, Gamma_9 (asymmetric graphs on 6 vertices with 6, 9 edges):",
          g6.get(free(6), 0), g9.get(free(9), 0))
    expect = {("p3", 6): True, ("p3", 9): True}
    for key in ok:
        want = expect.get(key, False)
        print(key, "PASS" if ok[key] == want else "FAIL", "(solution expected)" if want else "(no solution expected)")
    print("overall", "PASS" if all(ok[k] == expect.get(k, False) for k in ok) else "FAIL",
          f"({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
