"""Python 3.10+. 只用标准库。默认全查 1-5 点有标号图，--six 增加 6 点。"""
from functools import cache
from itertools import combinations, permutations, product
from math import comb, gcd, factorial, lgamma, log
import sys


def bits(mask):
    while mask:
        v = mask & -mask
        yield v
        mask ^= v


@cache
def subspaces(bag):
    # 用带位标的向量表示 F_2^bag，逐次扩展一维。实际枚举所有子群，含对角子群。
    if not bag:
        return (frozenset({0}),)
    top = bag & -bag
    smaller = subspaces(bag ^ top)
    result = set(smaller)
    for h in smaller:
        for u in range(bag + 1):
            if (u & bag) == u and u & top:
                result.add(h | frozenset(u ^ x for x in h))
    return tuple(result)


@cache
def restrict(h, bag):
    return frozenset(x for x in h if (x & bag) == x)


def clique(A, U):
    return all((A[x] & U) == U ^ x for x in bits(U))


def elimination(A, U):
    bags = []
    while U:
        for x in bits(U):
            S = U & A[x]
            if clique(A, S):
                bags.append((x, S))
                U ^= x
                break
        else:
            return None
    return bags


def dp(A, bags):
    # 用 2^n 作公分母。保留被包含的袋不影响计数。
    scale = 1 << len(A)
    children = {v: [] for v in A}
    for pos, (x, S) in enumerate(bags):
        bag = S | x
        tab = {}
        for h in subspaces(bag):
            val = -(scale >> bag.bit_count()) * len(h)
            for cut, child in children[x]:
                val += child[restrict(h, cut)]
            k = restrict(h, S)
            tab[k] = max(tab.get(k, -scale * len(A)), val)
        if pos + 1 == len(A):
            return scale + max(tab.values())
        parent = next((y for y, _ in bags[pos+1:] if y & S), bags[-1][0])
        children[parent].append((S, {k: v + (scale >> S.bit_count()) * len(k)
                                     for k, v in tab.items()}))


def components(A, U):
    while U:
        C = U & -U
        fringe = C
        while fringe:
            v = fringe & -fringe
            fringe ^= v
            new = A[v] & U & ~C
            C |= new
            fringe |= new
        U ^= C
        yield C


def brute(A):
    scale = 1 << len(A)
    best = 0
    for U in range(1, scale):
        val = 0
        for C in components(A, U):
            if not clique(A, C):
                break
            val += scale - (scale >> C.bit_count())
        else:
            best = max(best, val)
    return best


def chordal(limit):
    for n in range(1, limit+1):
        pairs = list(combinations(bits((1 << n)-1), 2))
        count = 0
        for mask in range(1 << len(pairs)):
            A = dict.fromkeys(bits((1 << n)-1), 0)
            for i, (u, v) in enumerate(pairs):
                if mask >> i & 1:
                    A[u] |= v
                    A[v] |= u
            bags = elimination(A, (1 << n)-1)
            if bags:
                assert dp(A, bags) == brute(A), (A, bags)
                count += 1
        print("弦图", n, count)


def compose(p, q):
    return tuple(p[i] for i in q)


def orbits(perms):
    return sum(sum(i == j for i, j in enumerate(p)) for p in perms) // len(perms)


def klein():
    # 每个 V4 直接取两个可交换的对合置换，允许非忠实作用。
    unit = tuple(range(4))
    inv = [p for p in permutations(unit) if compose(p, p) == unit]
    tables = []
    for same in (False, True):
        rows = set()
        for p, q in product(inv, repeat=2):
            if compose(p, q) == compose(q, p):
                rows.add((p, p if same else q, orbits([unit, p, q, compose(p, q)])))
        tables.append(rows)
    for b in range(3, 15):
        spectrum = set()
        for j in range(b-1):
            current = dict.fromkeys(inv, 0)
            for v in range(b):
                nxt = {}
                for p, q, o in tables[1 <= v <= j]:
                    z = current[p] - o + (orbits([unit, q]) if v < b-1 else 0)
                    nxt[q] = max(nxt.get(q, -4*b), z)
                current = nxt
            assert max(current.values()) == b - 2 + j
            spectrum.add(max(current.values()))
        assert len(spectrum) == b-1
    print("V4 路径", sum(range(2, 14)), "个构造")


def amalgams():
    # 实际枚举 S3 × C2 的所有子群。对双侧相同的合并，单一局部轨道即可取最大。
    A = list(product(permutations(range(3)), range(2)))
    one = A[0]
    def mul(a, b):
        return compose(a[0], b[0]), a[1] ^ b[1]
    def closure(items):
        U = set(items)
        while True:
            V = U | {mul(a, b) for a in U for b in U}
            if U == V:
                return frozenset(U)
            U = V
    groups = {frozenset({one})}
    while True:
        extra = {closure(H | {x}) for H in groups for x in A if x not in H}
        if extra <= groups:
            break
        groups |= extra
    for c, target in [(((1, 0, 2), 0), 4), ((one[0], 1), 8)]:
        candidates = []
        for H in groups:
            cosets = {frozenset(mul(a, h) for h in H) for a in A}
            fixed = sum(frozenset(mul(c, x) for x in s) == s for s in cosets)
            edge_orbits = (len(cosets) + fixed) // 2
            candidates.append((edge_orbits - 2) * len(H))
        assert max(candidates) == target
        print("双侧合并", c, "子群", len(groups), "12μ", max(candidates))

def cyclic_actions(n, p):
    seq = [1]
    for m in range(1, n+1):
        x = seq[-1]
        if m >= p:
            x += comb(m-1, p-1)*factorial(p-1)*seq[m-p]
        seq.append(x)
    return seq


def modular(n):
    # 按 1 所在轨道拆分全部标号作用，递推精确的传递数
    h = [x*y for x, y in zip(cyclic_actions(n, 2), cyclic_actions(n, 3))]
    t = [0]
    for m in range(1, n+1):
        x = h[m] - sum(comb(m-1, j-1)*t[j]*h[m-j] for j in range(1, m))
        a, rem = divmod(x, factorial(m-1))
        assert a > 0 and rem == 0
        t.append(x)
        if m in (16, 64, 256, 512, 1024):
            err = log(a) - lgamma(m+1)/6 - m**0.5 - m**(1/3)
            print("C2*C3, n, 传递比例, 扣去三项后的对数余量", m,
                  round(x/h[m], 6), round(err, 6))



def cyclic_trees():
    # 用相容核直接枚举，对照不相交子树递推。公分母 12。
    div = {x: [d for d in range(1, x+1) if x % d == 0] for x in range(1, 13)}
    total = 0
    for edges in [[(0,1), (1,2), (2,3)], [(0,1), (0,2), (0,3)]]:
        for a in product((2,3,4,6,12), repeat=4):
            for c in product(*(div[gcd(a[u], a[v])] for u,v in edges)):
                total += 1
                best = -12
                for h in product(*(div[x] for x in a)):
                    if any(gcd(d, h[u]) != gcd(d, h[v]) for (u,v), d in zip(edges,c)):
                        continue
                    val = sum(12//d * gcd(d, h[u]) for (u,v),d in zip(edges,c))
                    best = max(best, val - sum(12//x*k for x,k in zip(a,h)))
                dp = {0: 0}
                for root in range(4):
                    for b in div[a[root]][1:]:
                        B = {root:b}
                        stack = [root]
                        valid = True
                        while stack:
                            u = stack.pop()
                            for (v,w), d in zip(edges, c):
                                if u not in (v,w) or v+w-u in B:
                                    continue
                                k = v+w-u
                                B[k] = d//gcd(d, a[u]//B[u])
                                valid &= gcd(B[k], a[k]//d) == 1
                                stack.append(k)
                        if valid:
                            mask = sum(1 << i for i in B if B[i]>1)
                            for prev, val in list(dp.items()):
                                if prev & mask == 0:
                                    dp[prev|mask] = max(dp.get(prev|mask,0), val+12-12//b)
                assert best == max(dp.values())-12, (a,c,edges,best,dp)
    print("四顶点循环群树", total)



def five_vertex_counts():
    # 直接数 5 个 V4 在 1、2、3 个点上的置换作用，再按有根轨道反演
    for j in range(4):
        h = [1]
        for n in range(1, 4):
            unit = tuple(range(n))
            inv = [p for p in permutations(unit) if compose(p, p) == unit]
            prev = dict.fromkeys(inv, 1)
            for v in range(5):
                nxt = dict.fromkeys(inv, 0)
                for p, q in product(inv, repeat=2):
                    if compose(p,q) == compose(q,p):
                        nxt[p if 1 <= v <= j else q] += prev[p]
                prev = nxt
            h.append(sum(prev.values()))
        assert h[2] == 64
        a3, remainder = divmod(h[3]-1-3*(h[2]-1), 2)
        assert remainder == 0
        print("五顶点 j, h3, a2, a3", j, h[3], h[2]-1, a3)


if __name__ == "__main__":
    amalgams()
    klein()
    five_vertex_counts()
    modular(512)
    cyclic_trees()
    chordal(6 if "--six" in sys.argv else 5)
