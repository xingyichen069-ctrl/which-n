"""Exact checks for the index-two pairing theorem, with no external packages."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, sqrt
from collections import Counter

N = 160
C = tuple(product(range(4), range(2)))


def add(x, y):
    return ((x[0] + y[0]) % 4, (x[1] + y[1]) % 2)


def twist(x, t):
    return ((x[0] + 2*t*x[1]) % 4, x[1])


def subgroups():
    for k in (1, 2, 4, 8):
        for xs in combinations(C, k):
            h = frozenset(xs)
            if all(add(x, y) in h for x in h for y in h):
                yield h


types = list(subgroups())
assert len(types) == 8
sizes = [8//len(h) for h in types]
assert Counter(sizes) == Counter({1: 1, 2: 3, 4: 3, 8: 1})


def table(t):
    a, s = [], []
    for i, h in enumerate(types):
        j = types.index(frozenset(twist(x, t) for x in h))
        a.append(j)
        # Solutions y modulo h of T(y)+y = (1,0) modulo h.
        good = sum(add(add(twist(y, t), y), (3, 0)) in h for y in C)
        if i == j:
            assert good % len(h) == 0
        s.append(good//len(h) if i == j else 0)
    return a, s


def j_table(a, u, m):
    j = [1, a]
    for i in range(2, m+1):
        j.append(a*j[-1] + (i-1)*u*j[-2])
    return j


def times(f, g):
    h = [F(0)]*(N+1)
    for j, v in enumerate(g):
        if v:
            for i in range(N-j+1):
                h[i+j] += f[i]*v
    return h


def series(left, right):
    # Directly count matchings and singleton extensions, before using Mehler.
    rem = set(range(len(types)))
    f = [F(1)] + [F(0)]*N
    while rem:
        block, stack = set(), [min(rem)]
        while stack:
            i = stack.pop()
            if i not in block:
                block.add(i)
                stack.extend(t[0][i] for t in (left, right))
        rem -= block
        width = sum(sizes[i] for i in block)
        u = sizes[min(block)]  # C is abelian
        bound = N//width
        hx = [F(0)]*(N+1)
        counts = [F(1, (factorial(m)*u**m)**len(block)) for m in range(bound+1)]
        for a, s in (left, right):
            for i in sorted(block):
                if a[i] < i:
                    continue
                vals = (j_table(s[i], u, bound) if a[i] == i else
                        [factorial(m)*u**m for m in range(bound+1)])
                for m in range(bound+1):
                    counts[m] *= vals[m]
        for m, v in enumerate(counts):
            hx[width*m] = v
        f = times(f, hx)
    return f


def subgroup_counts(f):
    a = [0]
    for n in range(1, N+1):
        term = n*f[n] - sum(a[j]*f[n-j] for j in range(1, n))
        assert term.denominator == 1 and term >= 0
        a.append(int(term))
    return a


def paired(f, g):
    # Divide the labelled action count of the entire free product by n!.
    return [F(factorial(n)**2)*f[n]*g[n] for n in range(N+1)]


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    u, v = table(0), table(1)
    print("indices", sizes, "U", u, "V", v)
    assert u[1] == v[1] and sorted(u[1]) == [0]*6+[1, 2]
    assert [sizes[i] for i, j in enumerate(v[0]) if i != j] == [4, 4]
    uu, vv, uv = series(u, u), series(v, v), series(u, v)
    assert uu == vv
    diff = [x-y for x, y in zip(subgroup_counts(uu), subgroup_counts(uv))]
    assert diff == [8*int(n % 16 == 8) for n in range(N+1)]
    print("single difference, through", N, [(n, d) for n, d in enumerate(diff) if d])
    a1, a0 = subgroup_counts(paired(uu, vv)), subgroup_counts(paired(uv, uv))
    for n in (16, 32, 64, 128, 160):
        print(n, "actual ratio", a1[n]/a0[n], "leading term", sqrt(n/32))
    # A separate split and nonsplit extension of C2.
    sizes[:] = [1, 2]
    types[:] = [None, None]
    u, v = ([0, 1], [1, 0]), ([0, 1], [1, 2])
    x, y, z = [subgroup_counts(series(a, b)) for a, b in ((u, u), (v, v), (u, v))]
    # At z^(2j), the logarithmic gap is 2 for odd j, zero for even j.
    assert all(x[n]+y[n]-2*z[n] == (2*n if n % 4 == 2 else 0) for n in range(1, N+1))
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
