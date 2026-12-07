"""Right-hand sides of the record's seven mark formulas, built from derived
groups constructed explicitly. K is a full list of dict permutations of V."""
from species import mark, wmark, powersum, pmul, padd, psi, set_partitions, subsets, img, ONE


def restrict(K, U):
    """Image of K in Sym(U) for K-invariant U, as a deduplicated list."""
    out = {}
    for k in K:
        r = {x: k[x] for x in U}
        out[tuple(sorted(r.items(), key=repr))] = r
    return list(out.values())


def invariant(K, U):
    U = frozenset(U)
    return all(img(k, U) == U for k in K)


def common_fixed(K, V):
    return [v for v in V if all(k[v] == v for k in K)]


def rhs_product(F, G, V, K, weighted=False):
    m = wmark if weighted else mark
    tot = {} if weighted else 0
    for U in subsets(V):
        if not invariant(K, U):
            continue
        W = tuple(x for x in V if x not in U)
        a = m(F, tuple(U), restrict(K, U))
        b = m(G, W, restrict(K, W))
        tot = padd(tot, pmul(a, b)) if weighted else tot + a * b
    return tot


def rhs_deriv(F, V, K, star=('*', 'rhs')):
    Kp = []
    for k in K:
        q = dict(k)
        q[star] = star
        Kp.append(q)
    return mark(F, tuple(V) + (star,), Kp)


def rhs_point(F, V, K):
    return len(common_fixed(K, V)) * mark(F, V, K)


def rhs_times(F, G, V, K):
    return mark(F, V, K) * mark(G, V, K)


def rhs_sum(F, G, V, K):
    return mark(F, V, K) + mark(G, V, K)


def rhs_subst(F, G, V, K, weighted=False, adams=True):
    """sum over K-invariant partitions pi of phi_{Kbar}(F) * prod over K-bar-orbits O
    of phi_{K_B|B}(G), B one block of O; weighted: the orbit factor is the power sum
    p_|O| (adams=True uses psi_|O| of the weighted mark, adams=False the bare mark)."""
    tot = {} if weighted else 0
    for q in set_partitions(V):
        blocks = [frozenset(b) for b in q]
        bs = set(blocks)
        if not all(img(k, B) in bs for k in K for B in blocks):
            continue
        Kbar = []
        seen = set()
        for k in K:
            bp = {B: img(k, B) for B in blocks}
            key = tuple(sorted(((tuple(sorted(B, key=repr)), tuple(sorted(bp[B], key=repr))) for B in blocks)))
            if key not in seen:
                seen.add(key)
                Kbar.append(bp)
        fpart = (wmark if weighted else mark)(F, tuple(blocks), Kbar)
        # orbits of Kbar on blocks
        rem = set(blocks)
        prod = ONE if weighted else 1
        while rem:
            B = next(iter(rem))
            orbit = {bp[B] for bp in Kbar}
            rem -= orbit
            KB = [k for k in K if img(k, B) == B]
            Bt = tuple(B)
            KBr = restrict(KB, Bt)
            if weighted:
                if adams is None:
                    g = powersum(G, Bt, KBr, len(orbit))
                elif adams:
                    g = psi(wmark(G, Bt, KBr), len(orbit))
                else:
                    g = wmark(G, Bt, KBr)
                prod = pmul(prod, g)
            else:
                prod *= mark(G, Bt, KBr)
        tot = padd(tot, pmul(fpart, prod)) if weighted else tot + fpart * prod
    return tot


def rhs_func(F, G, V, K):
    labels = tuple(G.structs(V))
    rho = []
    seen = set()
    for k in K:
        q = {g: G.act(g, k) for g in labels}
        key = tuple(labels.index(q[g]) for g in labels)
        if key not in seen:
            seen.add(key)
            rho.append(q)
    return mark(F, labels, rho)
