"""Independent finite checks of the restricted-rank encoding for graph products.

Run: python decode.py [random_test_count] [seed]
No external packages. Permutations are image tuples, indexed from 0.  The encoder
sees pi, while each decoder gets only the two given actions and the certificate.
The second decoder also discards the single bit specifying the chosen block order.
"""
from itertools import permutations
from random import Random
from collections import Counter, namedtuple
import sys


def compose(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    q = [None] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def finite_group(*gens):
    ident = tuple(range(len(gens[0])))
    out = [ident]
    known = {ident}
    for p in out:
        for g in gens:
            h = compose(g, p)
            if h not in known:
                known.add(h)
                out.append(h)
    return tuple(out)


class Union:
    def __init__(self, n):
        self.par = list(range(n))

    def root(self, i):
        while self.par[i] != i:
            self.par[i] = self.par[self.par[i]]
            i = self.par[i]
        return i

    def add(self, i, j):
        x, y = self.root(i), self.root(j)
        if x == y:
            return False
        self.par[max(x, y)] = min(x, y)
        return True

    def blocks(self):
        parts = {}
        for i in range(len(self.par)):
            parts.setdefault(self.root(i), []).append(i)
        return list(parts.values())


def links(A, L, n):
    # Only the fixed target action and the binary flags are used here.
    ds = Union(n)
    graph = [[] for _ in range(n)]
    for i, g in enumerate(A):
        for x in range(n):
            if L[i][x]:
                for j, alpha in enumerate(g):
                    y = alpha[x]
                    assert L[i][y]
                    if x < y:
                        ds.add(x, y)
                        graph[x].append((x, y, (i, j)))
    return ds.blocks(), graph


# Inside a block the alpha label is None; outside, y = alpha(x) is redundant.
# Edge endpoints are local indices within their own block, represented here by
# their target-set names. No endpoint in a different block is ever transmitted.
Edge = namedtuple('Edge', 'x y alpha beta')
Code = namedtuple('Code', 'flags edges seeds reverse')


def encode(A, H, cross, pi, stats):
    n = len(pi)
    tau = inverse(pi)
    # B lists the H group elements as transported to the target.
    B = [tuple(compose(pi, compose(b, tau)) for b in g) for g in H]
    for i, j in cross:
        assert all(compose(a, b) == compose(b, a) for a in A[i] for b in B[j])
    L = tuple(tuple(any(b[x] != x for ii, j in cross if ii == i for b in B[j])
                    for x in range(n)) for i in range(len(A)))
    blocks, restricted = links(A, L, n)
    owner = {x: k for k, Q in enumerate(blocks) for x in Q}
    rank = n - len(blocks)
    inside = []
    outside = [[], []]  # two possible orders, never stored together
    for k, Q in enumerate(blocks):
        forest = Union(n)
        Y = set()
        for x in Q:
            for i, g in enumerate(B):
                for j, beta in enumerate(g):
                    y = beta[x]
                    if x != y and owner[y] == k:
                        Y.update((x, y))
                        if forest.add(x, y):
                            inside.append(Edge(x, y, None, (i, j)))
        stats['blocks'] += 1
        stats['mixed_Y'] += int(0 < len(Y) < len(Q))
        stats['full_Y'] += int(len(Y) == len(Q))
        if Y:
            for x in Y:
                forest.add(x, min(Y))
        count = 0
        for x in Q:
            for _, y, (i, j) in restricted[x]:
                if not forest.add(x, y):
                    continue
                assert x not in Y or y not in Y
                h, l = next((h, l) for ii, h in cross if ii == i
                            for l, b in enumerate(B[h]) if b[x] != x)
                z, w = B[h][l][x], B[h][l][y]
                assert w == A[i][j][z] and w != z
                assert owner[z] == owner[w] != k
                outside[int(owner[z] > k)].append(Edge(x, y, (i, j), (h, l)))
                count += 1
        assert count == len(Q) - max(1, len(Y))
    reverse = len(outside[1]) > len(outside[0])
    edges = tuple(sorted(inside + outside[reverse], key=lambda e: (e.x, e.y)))
    # Only one tau-value per retained forest component.
    forest = Union(n)
    for e in edges:
        assert forest.add(e.x, e.y), 'cycle in the recovery plan'
    seeds = {C[-1]: tau[C[-1]] for C in forest.blocks()}
    assert len(seeds) + len(edges) == n
    assert 2 * len(edges) >= rank
    stats.update(cases=1, rank=rank, saved=len(edges), internal=len(inside),
                 external=len(outside[reverse]), reverse=int(reverse),
                 tight=int(0 < rank == 2 * len(edges)))
    return Code(L, edges, seeds, reverse)


def decode(A, H, n, code, use_order):
    """No access to the original bijection, transported H, Y or witness block."""
    tau = dict(code.seeds)
    pi = {d: x for x, d in tau.items()}

    def scan(edges):
        changed = False
        for x, y, label, (i, j) in edges:
            if (x in tau) == (y in tau):
                continue
            beta = H[i][j]
            backwards = y in tau
            if backwards:
                x, y = y, x
            if label is None:
                d = (inverse(beta) if backwards else beta)[tau[x]]
            else:
                a, l = label
                alpha = A[a][l]
                if backwards:
                    alpha = inverse(alpha)
                assert alpha[x] == y
                z = pi.get(beta[tau[x]])
                if z is None or alpha[z] not in tau:
                    continue
                d = inverse(beta)[tau[alpha[z]]]
            assert d not in pi
            tau[y] = d
            pi[d] = y
            changed = True
        return changed

    if use_order:
        blocks, _ = links(A, code.flags, n)
        if code.reverse:
            blocks.reverse()
        for Q in blocks:
            local = [e for e in code.edges if e.x in Q]
            while scan(local):
                pass
            assert all(x in tau for x in Q)
    else:
        while scan(code.edges):
            pass
    assert len(tau) == n
    return tuple(pi[i] for i in range(n))


def check(A, B, cross, rng, stats):
    n = len((A or B)[0][0])
    pi = tuple(rng.sample(range(n), n))
    tau = inverse(pi)
    H = [tuple(compose(tau, compose(b, pi)) for b in g) for g in B]
    code = encode(A, H, cross, pi, stats)
    assert decode(A, H, n, code, True) == pi
    no_order = Code(None, code.edges, code.seeds, None)
    assert decode(A, H, n, no_order, False) == pi


def random_group(n, rng, cells=None):
    # A direct sum of copies of a small action, with independent scrambling.
    # Images include cyclic groups of orders 2..5, V4, and nonabelian S3.
    r, refl = rng.choice([(2, 0), (3, 0), (4, 0), (5, 0), (4, 2), (3, 1)])
    a = list(range(n))
    b = list(range(n))
    for cell in cells or [range(n)]:
        order = rng.sample(list(cell), len(cell))
        for off in range(0, len(order) - r + 1, r):
            if rng.random() < 0.15:
                continue
            C = order[off:off + r]
            for i, x in enumerate(C):
                a[x] = C[i ^ 1] if refl == 2 else C[(i + 1) % r]
                if refl:
                    b[x] = C[i ^ 2] if refl == 2 else C[-i % r]
    return finite_group(tuple(a), tuple(b))


def random_example(rng, stats):
    # Independent finite groups on a small base, replicated in several fibres.
    # H may permute fibres, act within one fibre, or do both. Every selected
    # cross pair is checked on every group element, rather than on generators.
    m, r = rng.randint(2, 8), rng.randint(1, 5)
    n = m * r

    def lift(g, vertical):
        if vertical:
            return tuple(tuple(p[x // m] * m + x % m for x in range(n)) for p in g)
        return tuple(tuple(x // m * m + p[x % m] for x in range(n)) for p in g)

    A = [lift(random_group(m, rng), False) for _ in range(rng.randint(1, 3))]
    B = [lift(random_group(r, rng), True), rng.choice(A)]
    if rng.random() < 0.7:
        cells = [range(i * m, (i + 1) * m) for i in range(r)]
        B.append(random_group(n, rng, cells))
    if rng.random() < 0.4:
        B.append(random_group(n, rng))
    if rng.random() < 0.3:
        A.append(lift(random_group(r, rng), True))
    cross = [(i, j) for i, g in enumerate(A) for j, h in enumerate(B)
             if rng.random() < 0.8 and all(compose(a, b) == compose(b, a)
                                           for a in g for b in h)]
    stats['nonabelian_image'] += int(any(len(g) == 6 for g in A + B))
    check(A, B, cross, rng, stats)


def main(count, seed):
    if not __debug__:
        raise RuntimeError('Assertions required. Run without -O.')
    rng = Random(seed)
    exhaustive = Counter()
    for n in range(1, 7):
        ident = tuple(range(n))
        invs = [p for p in permutations(ident) if compose(p, p) == ident]
        for a in invs:
            for b in invs:
                if compose(a, b) == compose(b, a):
                    check([finite_group(a)], [finite_group(b)], [(0, 0)], rng, exhaustive)
    print('All ordered commuting involution pairs (identities allowed), n <= 6:')
    print(dict(exhaustive))
    stats = Counter()
    for _ in range(count):
        random_example(rng, stats)
    print('Random compatible actions, seed', seed)
    print(dict(stats))
    print('OK: both decoders recover every permutation. Saved >= ceil(R0/2) in every test.')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 5000,
         int(sys.argv[2]) if len(sys.argv) > 2 else 460019)
