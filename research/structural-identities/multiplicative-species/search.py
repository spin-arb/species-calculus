"""W2: exhaustive search for multiplicative truncations F_0, ..., F_N over all
finite S_n-sets (all subgroup classes), by marks.

Criterion used (library/laws/cartesian-product.md Theorem 5.1 with Burnside's
theorem; proved as Lemma 1 of library/laws/multiplicative-species.md): F is
multiplicative through degree N iff for every n <= N and every subgroup L of
S_n, phi_L(F_n) = prod over L-orbits O of f(L|_O), where f(T) = phi_T(F_|O|)
for transitive T.  So in degree n the marks at intransitive classes are forced
by lower degrees; only the multiplicities of transitive classes are free.
"""
from fractions import Fraction
from math import factorial, prod
from groups import sym, restrict


def setup(n):
    s = sym(n)
    k = len(s.reps)
    # transitive restriction classes of each orbit of each class representative
    s.orbit_types = []
    for h in range(k):
        types = []
        for O in s.orbits[h]:
            types.append((len(O), restrict(s, s.gens[h], O, sym(len(O)))))
        s.orbit_types.append(types)
    s.order_desc = sorted(range(k), key=lambda h: -s.order[h])
    return s


def marks_of(s, mult):
    k = len(s.reps)
    return [sum(c * s.M[K][h] for h, c in mult.items()) for K in range(k)]


def solve_from_marks(s, phi):
    """Multiplicities from marks, top-down; None if not a genuine S_n-set."""
    c = {}
    for h in s.order_desc:
        v = phi[h] - sum(ck * s.M[h][K] for K, ck in c.items())
        d = s.M[h][h]
        if v % d:
            return None
        q = v // d
        if q < 0:
            return None
        if q:
            c[h] = q
    return c


def search(a, N, verbose=False):
    """All multiplicative truncations with |F_1| = a through degree N.
    Returns list of lists [F_0, ..., F_N] (each a dict class -> multiplicity)."""
    tabs = [setup(n) for n in range(0, N + 1)] if N >= 0 else []
    # degree 0: F_0 = 1 (one point); degree 1: a points
    partial = [[{0: 1}, {0: a}]] if a > 0 else [[{0: 1}, {}]]
    counts = [1, 1]
    for n in range(2, N + 1):
        s = tabs[n]
        k = len(s.reps)
        trans = [h for h in range(k) if s.transitive[h]]
        intr = [h for h in range(k) if not s.transitive[h]]
        new = []
        for F in partial:
            # f on transitive classes of lower degree
            f = {}
            for d in range(1, n):
                sd = tabs[d]
                ph = marks_of(sd, F[d])
                for h in range(len(sd.reps)):
                    if sd.transitive[h]:
                        f[(d, h)] = ph[h]
            forced = {h: prod(f[t] for t in s.orbit_types[h]) for h in intr}
            # c_H for every class as an affine function of the transitive
            # multiplicities t (top-down solve, symbolic), then integer search
            size = a ** n
            idx = {h: factorial(n) // s.order[h] for h in trans}
            pos = {h: i for i, h in enumerate(trans)}
            T = len(trans)
            aff = {}   # h -> (const, [coeffs])
            for h in s.order_desc:
                if s.transitive[h]:
                    v = [Fraction(0)] * T
                    v[pos[h]] = Fraction(1)
                    aff[h] = (Fraction(0), v)
                    continue
                # phi_h - sum_{K above} c_K M[h][K], divided by M[h][h]
                const = Fraction(forced[h])
                co = [Fraction(0)] * T
                for K, (c0, cv) in aff.items():
                    m = s.M[h][K]
                    if m:
                        const -= m * c0
                        co = [x - m * y for x, y in zip(co, cv)]
                d = s.M[h][h]
                aff[h] = (const / d, [x / d for x in co])
            cons = [aff[h] for h in intr]
            bounds = [size // idx[h] for h in trans]
            order = sorted(range(T), key=lambda i: bounds[i])

            def feasible_partial(assign, rest):
                for c0, cv in cons:
                    best = c0 + sum(cv[i] * assign[i] for i in assign)
                    best += sum(cv[i] * bounds[i] for i in rest if cv[i] > 0)
                    if best < 0:
                        return False
                return True

            def rec(j, assign):
                rest = order[j:]
                if not feasible_partial(assign, rest):
                    return
                if j == T - 1:
                    i = order[j]
                    lo, hi = 0, bounds[i]
                    for c0, cv in cons:
                        b = c0 + sum(cv[x] * assign[x] for x in assign)
                        if cv[i] > 0:
                            lo = max(lo, -(-(-b) // cv[i]) if b < 0 else lo)
                        elif cv[i] < 0:
                            # b + cv*x >= 0  ->  x <= b / -cv
                            hi = min(hi, int(b // (-cv[i])))
                    for x in range(int(lo), hi + 1):
                        full = dict(assign)
                        full[i] = x
                        c = {}
                        ok = True
                        for h in range(k):
                            c0, cv = aff[h]
                            val = c0 + sum(cv[q] * full[q] for q in range(T))
                            if val.denominator != 1 or val < 0:
                                ok = False
                                break
                            if val:
                                c[h] = int(val)
                        if ok:
                            new.append(F + [c])
                    return
                i = order[j]
                for x in range(bounds[i] + 1):
                    assign[i] = x
                    rec(j + 1, assign)
                del assign[i]
            rec(0, {})
        partial = new
        counts.append(len(partial))
        if verbose:
            print(f"a={a} degree {n}: {len(partial)} truncations", flush=True)
    return partial, counts


if __name__ == "__main__":
    import sys, time
    a, N = int(sys.argv[1]), int(sys.argv[2])
    t = time.time()
    res, counts = search(a, N, verbose=True)
    print(counts, f"{time.time() - t:.1f}s")
