"""Witness for library/laws/observational-evaluation.md.

Finite checks of the frozen rule in log.md: for species F, H and degree n,
brute-force counts of natural maps F[n] -> H[n] and of those that factor
through f -> Aut(f) are compared with the formulas of the record; the
criteria (C) and (D) are compared with brute-force verdicts; three mutated
formulas must be detected.

Brute force here means direct equivariance checking along the generators
(0 1) and (0 1 ... n-1) of S_n, orbit by orbit; it does not use Aut, Fix or
normalisers. The formulas use only Aut, Fix and normalisers.
"""
import itertools
import sys
from math import prod

# ---------------------------------------------------------------- permutations

def perms(n):
    return list(itertools.permutations(range(n)))

def compose(p, q):  # (p q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(q)))

def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)

def generators(n):
    if n <= 1:
        return [tuple(range(n))]
    s = tuple([1, 0] + list(range(2, n)))
    c = tuple(list(range(1, n)) + [0])
    return [s, c]

# ---------------------------------------------------------------- species
# Each species: (name, structs(n) -> list, act(p, s) -> s)

def conj_map(p, f):
    # transport of a map f : [n] -> [n] along p: p f p^-1
    r = [0] * len(f)
    for i, x in enumerate(f):
        r[p[i]] = p[x]
    return tuple(r)

def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield frozenset()
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        blocks = list(p)
        for i, b in enumerate(blocks):
            yield frozenset(blocks[:i] + [b | {first}] + blocks[i + 1:])
        yield frozenset(blocks + [frozenset([first])])

def is_single_cycle(f):
    n = len(f)
    if n == 0:
        return False
    x, k = 0, 0
    while True:
        x = f[x]
        k += 1
        if x == 0:
            return k == n

SPECIES = {
    "E": (lambda n: [()], lambda p, s: s),
    "L": (lambda n: list(itertools.permutations(range(n))),
          lambda p, s: tuple(p[x] for x in s)),
    "C": (lambda n: [f for f in itertools.permutations(range(n)) if is_single_cycle(f)],
          conj_map),
    "S": (lambda n: list(itertools.permutations(range(n))), conj_map),
    "Inv": (lambda n: [f for f in itertools.permutations(range(n))
                       if all(f[f[i]] == i for i in range(n))], conj_map),
    "End": (lambda n: list(itertools.product(range(n), repeat=n)), conj_map),
    "Par": (lambda n: list(set_partitions(range(n))),
            lambda p, s: frozenset(frozenset(p[x] for x in b) for b in s)),
    "Pow": (lambda n: [frozenset(c) for k in range(n + 1)
                       for c in itertools.combinations(range(n), k)],
            lambda p, s: frozenset(p[x] for x in s)),
    "Ept": (lambda n: list(range(n)), lambda p, s: p[s]),
    "Gr": (lambda n: [frozenset(frozenset(e) for e in es)
                      for k in range(n * (n - 1) // 2 + 1)
                      for es in itertools.combinations(itertools.combinations(range(n), 2), k)],
           lambda p, s: frozenset(frozenset(p[x] for x in e) for e in s)),
    "2E": (lambda n: [0, 1], lambda p, s: s),
}

def coset_species(n, K):
    """S_n/K + E: left cosets gK transported by p.gK = (pg)K, plus a fixed point."""
    seen, cos = set(), []
    for g in perms(n):
        c = frozenset(compose(g, k) for k in K)
        if c not in seen:
            seen.add(c)
            cos.append(c)
    def act(p, s):
        if s == "*":
            return s
        return frozenset(compose(p, x) for x in s)
    return cos + ["*"], act

# ---------------------------------------------------------------- group data (formula side)

def aut(n, act, s):
    return frozenset(p for p in perms(n) if act(p, s) == s)

def normaliser(n, K):
    return frozenset(g for g in perms(n)
                     if frozenset(compose(compose(g, k), inverse(g)) for k in K) == K)

def conjugate(n, K, L):
    if len(K) != len(L):
        return False
    return any(frozenset(compose(compose(g, k), inverse(g)) for k in K) == L for g in perms(n))

def fix(Hs, Hact, K):
    return [h for h in Hs if all(Hact(k, h) == h for k in K)]

def orbits(n, Fs, Fact):
    gens = generators(n)
    left, out = set(Fs), []
    for f in Fs:
        if f not in left:
            continue
        orb, stack = [f], [f]
        left.discard(f)
        while stack:
            x = stack.pop()
            for g in gens:
                y = Fact(g, x)
                if y in left:
                    left.discard(y)
                    orb.append(y)
                    stack.append(y)
        out.append(orb)
    return out

def classes(n, Fs, Fact):
    """Aut-classes of types: list of (K, m_K) with K = Aut of a representative."""
    reps = [aut(n, Fact, o[0]) for o in orbits(n, Fs, Fact)]
    cls = []
    for K in reps:
        for c in cls:
            if conjugate(n, c[0], K):
                c[1] += 1
                break
        else:
            cls.append([K, 1])
    return cls

def formula_counts(n, Fs, Fact, Hs, Hact, mutate=None):
    cls = classes(n, Fs, Fact)
    nat, obs, crit = 1, 1, True
    for K, m in cls:
        N = normaliser(n, K)
        fk = fix(Hs, Hact, K)
        fn = fix(Hs, Hact, K if mutate == "M1" else N)
        nat *= len(fk) ** (1 if mutate == "M2" else m)
        obs *= len(fn)
        if mutate == "M3":
            ok = set(fk) == set(fn)
        else:
            ok = len(fk) <= 1 if m >= 2 else set(fk) == set(fn)
        crit = crit and ok
    crit = crit or nat == 0
    return nat, obs, crit

# ---------------------------------------------------------------- brute force (no Aut/Fix/N)

def orbit_solutions(n, orb, Fact, Hs, Hact):
    """All equivariant maps on one orbit, as dicts, by trying each root value."""
    gens = generators(n)
    root = orb[0]
    # spanning tree by BFS, recording transports from root
    tr = {root: tuple(range(n))}
    queue = [root]
    for x in queue:
        for g in gens:
            y = Fact(g, x)
            if y not in tr:
                tr[y] = compose(g, tr[x])
                queue.append(y)
    sols = []
    for h in Hs:
        a = {x: Hact(t, h) for x, t in tr.items()}
        if all(a[Fact(g, x)] == Hact(g, a[x]) for x in orb for g in gens):
            sols.append(a)
    return sols

def brute_counts(n, Fs, Fact, Hs, Hact, cap=200000):
    orbs = orbits(n, Fs, Fact)
    per = [orbit_solutions(n, o, Fact, Hs, Hact) for o in orbs]
    nat = prod(len(s) for s in per)
    # Aut-fibres, computed by direct stabiliser test (independent of class grouping)
    key = {f: aut(n, Fact, f) for f in Fs}
    # couple orbits that share some Aut subgroup
    owner = {}
    for i, o in enumerate(orbs):
        for f in o:
            owner.setdefault(key[f], set()).add(i)
    parent = list(range(len(orbs)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for s in owner.values():
        s = sorted(s)
        for j in s[1:]:
            parent[find(j)] = find(s[0])
    groups = {}
    for i in range(len(orbs)):
        groups.setdefault(find(i), []).append(i)
    obs = 1
    for idx in groups.values():
        size = prod(len(per[i]) for i in idx)
        if size > cap:
            return nat, None
        c = 0
        for choice in itertools.product(*[per[i] for i in idx]):
            a = {}
            for d in choice:
                a.update(d)
            val = {}
            good = True
            for f, h in a.items():
                k = key[f]
                if val.setdefault(k, h) != h:
                    good = False
                    break
            c += good
        obs *= c
    return nat, obs

def aut_injective(n, Fs, Fact):
    ks = [aut(n, Fact, f) for f in Fs]
    return len(set(ks)) == len(ks)

# ---------------------------------------------------------------- run

def main():
    checks = fails = 0
    def check(ok, msg):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL", msg)

    degrees = {n: [k for k, (st, _) in SPECIES.items() if k != "2E"
                   and (n <= 4 or len(st(n)) <= 2000)] for n in range(0, 6)}
    targets = ["E", "2E", "L", "C", "S", "Inv", "Par", "Pow", "Ept", "Gr", "End"]
    mut_hits = {"M1": 0, "M2": 0, "M3": 0}
    w3 = []
    print("W1/W2: F H n | Nat brute formula | Aut-evaluable brute formula | all-evaluable brute criterion")
    for n in range(0, 6):
        for Fn in degrees[n]:
            Fs, Fact = SPECIES[Fn][0](n), SPECIES[Fn][1]
            if not Fs:
                continue
            all_universal = True
            for Hn in targets:
                if n == 5 and len(SPECIES[Hn][0](n)) > 200:
                    continue
                if n == 5 and len(Fs) > 200:
                    continue
                Hs, Hact = SPECIES[Hn][0](n), SPECIES[Hn][1]
                bn, bo = brute_counts(n, Fs, Fact, Hs, Hact)
                fn, fo, crit = formula_counts(n, Fs, Fact, Hs, Hact)
                check(bn == fn, f"Nat count {Fn}->{Hn} n={n}: {bn} vs {fn}")
                if bo is None:
                    print(f"  {Fn}->{Hn} n={n}: Aut count over cap, not compared")
                    continue
                check(bo == fo, f"Aut count {Fn}->{Hn} n={n}: {bo} vs {fo}")
                ball = (bo == bn)
                check(ball == crit, f"criterion C {Fn}->{Hn} n={n}: brute {ball} vs {crit}")
                all_universal = all_universal and ball
                for m in mut_hits:
                    mn, mo, mc = formula_counts(n, Fs, Fact, Hs, Hact, mutate=m)
                    if (mn, mo, mc) != (bn, bo, ball):
                        mut_hits[m] += 1
                if (fn, fo) != (1, 1) and n >= 2:
                    print(f"  {Fn:>3} {Hn:>3} {n} | {bn} {fn} | {bo} {fo} | {ball} {crit}")
            # W3: the proof's two witnesses for criterion D
            for K, m in classes(n, Fs, Fact):
                Hs, Hact = coset_species(n, K)
                bn, bo = brute_counts(n, Fs, Fact, Hs, Hact)
                fn, fo, crit = formula_counts(n, Fs, Fact, Hs, Hact)
                check(bn == fn, f"coset target Nat {Fn} n={n} |K|={len(K)}")
                if bo is not None:  # None: brute force over the cap, not compared
                    check(bo == fo, f"coset target Aut {Fn} n={n} |K|={len(K)}")
                    all_universal = all_universal and (bo == bn)
                else:
                    print(f"  coset target {Fn} n={n} |K|={len(K)}: Aut count over cap, not compared")
            Hs, Hact = SPECIES["2E"]
            bn, bo = brute_counts(n, Fs, Fact, Hs(n), Hact)
            all_universal = all_universal and (bo == bn)
            inj = aut_injective(n, Fs, Fact)
            check(inj == all_universal, f"criterion D {Fn} n={n}: injective {inj} vs {all_universal}")
            w3.append((Fn, n, inj))
    print("W3: Aut injective on F[n] (= every natural map out of F_n is Aut-evaluable):")
    for Fn, n, inj in w3:
        if n >= 2:
            print(f"  {Fn:>3} n={n}: {inj}")
    for m, h in mut_hits.items():
        check(h > 0, f"mutation {m} not detected")
        print(f"control {m}: detected in {h} cases")

    # W4 named examples, checked directly on fibres
    print("W4: named maps")
    for n in (2, 3, 4):
        # successor C -> S is the identity on underlying data
        Fs, Fact = SPECIES["C"][0](n), SPECIES["C"][1]
        fib = {}
        for f in Fs:
            fib.setdefault(aut(n, Fact, f), set()).add(f)
        succ_obs = all(len(v) == 1 for v in fib.values())
        print(f"  C->S successor, n={n}: Aut-evaluable {succ_obs}")
        check(succ_obs == (n <= 2), f"successor n={n}")
        # identity L -> L
        Fs, Fact = SPECIES["L"][0](n), SPECIES["L"][1]
        ks = {aut(n, Fact, f) for f in Fs}
        print(f"  L->L identity, n={n}: Aut-evaluable {len(ks) == len(Fs)}")
        check((len(ks) == len(Fs)) == (n <= 1), f"L identity n={n}")
        # Gr -> 2E 'has an edge' and Gr -> Par 'orbit partition of Aut'
        Fs, Fact = SPECIES["Gr"][0](n), SPECIES["Gr"][1]
        val, ok_edge = {}, True
        for f in Fs:
            K = aut(n, Fact, f)
            if val.setdefault(K, bool(f)) != bool(f):
                ok_edge = False
        print(f"  Gr->2E 'has an edge', n={n}: Aut-evaluable {ok_edge}")
        check(ok_edge == (n <= 1), f"has-edge n={n}")
        nat_ok = True
        for f in Fs:
            K = aut(n, Fact, f)
            orbp = frozenset(frozenset(k[x] for k in K) for x in range(n))
            for g in generators(n):
                K2 = aut(n, Fact, Fact(g, f))
                orb2 = frozenset(frozenset(k[x] for k in K2) for x in range(n))
                if orb2 != SPECIES["Par"][1](g, orbp):
                    nat_ok = False
        print(f"  Gr->Par orbit partition of Aut, n={n}: natural {nat_ok}")
        check(nat_ok, f"orbit partition natural n={n}")

    print(f"checks {checks}, failures {fails}")
    return fails

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
