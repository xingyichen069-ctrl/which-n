"""有限核对。只用 Python 标准库，用 python check04.py 运行。"""
from itertools import combinations, product
from math import gcd, lcm, prod, isqrt


def subsets(X):
    X = tuple(X)
    return [frozenset(c) for k in range(len(X) + 1) for c in combinations(X, k)]


def primes_after(m, n):
    ans = []
    while len(ans) < n:
        m += 1
        if all(m % p for p in range(2, isqrt(m) + 1)):
            ans.append(m)
    return tuple(ans)


def weights(m, B, P):
    # 各项独立约分，保留 P 里素数的全部重数。
    out = set()
    for b in B:
        g = gcd(m, b)
        r, base, d = m // g, b // g, 1
        for p in P:
            while base % p == 0:
                base //= p
                d *= p
        if r <= d:
            out.add((r, d))
    D = lcm(*(d for _, d in out))
    coins = sorted({r * (D // d) for r, d in out})
    # 若一种权重是另一种的整数倍，删除它不影响可达性。
    return D, [a for a in coins if all(a % b for b in coins if b < a)]


def can_pay(D, coins):
    # 非负整数凑数。至多两项时直接解线性同余。三项时枚举最大项。
    if D == 0:
        return True
    if not coins or D % gcd(*coins):
        return False
    if len(coins) == 1:
        return D % coins[0] == 0
    if len(coins) == 2:
        a, b = coins
        g = gcd(a, b)
        x = (D // g) * pow(a // g, -1, b // g) % (b // g)
        return a * x <= D
    c = coins[-1]
    return any(can_pay(rem, coins[:-1]) for rem in range(D, -1, -c))


def forced(m, B, P):
    return can_pay(*weights(m, B, P))


def trial_examples():
    for B, minimal in [
        ([10, 15], [{5}]), ([10, 15, 14, 21], [{5}, {7}]), ([14, 15, 35], [{5, 7}])
    ]:
        for P in subsets((5, 7)):
            assert forced(6, B, P) == any(F <= P for F in minimal)
    assert not forced(10, (22, 65, 143), {11, 13})
    expected = [{1, 2, 3, 5, 10, 15}, {1, 2, 3, 5, 6, 10, 15}]
    for P, S in zip((set(), {2, 3, 5}), expected):
        assert {m for m in range(1, 31) if forced(m, [10, 15], P)} == S
    print("10、15 和规则 5、7 的例子通过。小素数反例通过。")


def monotone_trials():
    U = (2, 3, 5)
    X = subsets(U)
    pairs = {}
    for F in X[1:]:
        d = prod(F) ** 3
        u = (d - 1) // 2 if d % 2 else d // 2 - 1
        pairs[F] = (d, u, d - u)
    m = lcm(*(lcm(u, v) for d, u, v in pairs.values()))
    count = 0
    for T in subsets(X):
        if any(not (A in T) and any(F <= A for F in T) for A in X):
            continue
        minimal = {F for F in T if not any(G < F for G in T)}
        if not T:
            B = {2 * m + 1}
        elif frozenset() in T:
            B = {2 * m}
        else:
            B = {m * d // z for F in minimal for d, u, v in [pairs[F]] for z in (u, v)}
        assert {P for P in X if forced(m, B, P)} == T
        count += 1
    assert count == 20
    print("同一目标", m, "的 20 个向上封闭族 × 8 个输入全部通过。")


def graph_trials():
    for colors, expected in [((2,), 1), ((2, 3), 41), ((2, 3, 5), 63), ((2, 3, 5, 7), 64)]:
        m = prod(colors)
        U = primes_after(max(m, (m - 2) * len(colors) + 3 * m), 4)
        E = list(combinations(U, 2))
        count = 0
        for H in subsets(E):
            for color in product(colors, repeat=4):
                c = dict(zip(U, color))
                if any(c[p] == c[q] for p, q in H):
                    continue
                B = {m // c[p] * p for p in U} | {p * q for p, q in H}
                assert not forced(m, B, ())
                assert all(not forced(m, B, (p,)) for p in U)
                assert {e for e in E if forced(m, B, e)} == H
                count += 1
                break
        assert count == expected
        print("目标", m, "规则", U, "可着色且已用权重确认的四点图", count, "/ 64")


def threshold_trials():
    # 穷举原图，不使用极值图猜测。按最小连通顶点数筛选，统计连通 r 元集。
    from math import comb
    for n in range(2, 7):
        U = range(n)
        edges = list(combinations(U, 2))
        masks = [sum(1 << i for i in S) for S in subsets(U) if S]
        best = [2 ** n] * n
        for bits in range(1 << len(edges)):
            neighbors = [0] * n
            for j, (u, v) in enumerate(edges):
                if (bits >> j) & 1:
                    neighbors[u] |= 1 << v
                    neighbors[v] |= 1 << u
            max_disconnected = 0
            counts = [0] * (n + 1)
            for mask in masks:
                front = mask & -mask
                seen = front
                while front and seen != mask:
                    bit = front & -front
                    new = neighbors[bit.bit_length() - 1] & mask & ~seen
                    seen |= new
                    front = (front ^ bit) | new
                s = mask.bit_count()
                if seen == mask:
                    counts[s] += 1
                else:
                    max_disconnected = max(max_disconnected, s)
            for r in range(max(1, max_disconnected), n):
                best[r] = min(best[r], counts[r])
        assert best[1] == n and best[-1] == 2
        if n >= 3:
            assert best[2] == comb(n, 2) - n // 2
        if n >= 5:
            assert best[3] == comb(n, 3) - n
        for r, c in enumerate(best[1:], 1):
            L = 2 ** (r - 1) - 1
            assert n // (2 * r) * 2 * L <= comb(n, r) - c <= (n * L) // r
        print("位置数", n, "按门槛从 2 到 N 排列的最少颜色数", best[1:])


def four_threshold():
    # 四圈实例直接用原始整数权重验证。三点连通时清分母很大，用边线性同余消去。
    U = (1471, 1481, 1483, 1487)
    B = {210 // r * p for p, r in zip(U, (14, 6, 15, 35))}
    B |= {p * q for p, q in zip(U, U[1:] + U[:1])}
    for P in subsets(U):
        if len(P) <= 2:
            assert not forced(210, B, P)
        elif len(P) == 3:
            # 三点路径 p,q,t 具体构造。先解模 210，再用两条边依次整除叶子。
            R = dict(zip(U, (14, 6, 15, 35)))
            q = next(q for q in P if all(q * v in B for v in P - {q}))
            p, t = sorted(P - {q})
            D, coins = weights(210, B, P)
            assert D == p * q * t
            generators = [R[v] * (D // v) for v in (p, q, t)]
            assert set(generators + [210 * t, 210 * p]) <= set(coins)
            a = next(a for a in product(*(range(210 // R[v]) for v in (p, q, t)))
                     if (D - sum(x * y for x, y in zip(a, generators))) % 210 == 0)
            rem = D - sum(x * y for x, y in zip(a, generators))
            for prime, unit in [(p, 210 * t), (t, 210 * p)]:
                rem -= (rem * pow(unit, -1, prime) % prime) * unit
            assert rem >= 0 and rem % generators[1] == 0
    # 全集成功由含有三元组直接推出。
    print("四位置三条规则门槛的八个输入", sorted(B), "核对通过。")


def matrix_trials():
    # 在不读取权重的情况下按矩阵块维数枚举一份分量的所有重数。
    def partitions(total, dims):
        if len(dims) == 1:
            if total % dims[0] == 0:
                yield (total // dims[0],)
            return
        for a in range(total // dims[0] + 1):
            for rest in partitions(total - a * dims[0], dims[1:]):
                yield (a,) + rest

    tests = 0
    for k in (1, 2, 3):
        for B in combinations(range(1, 13), k):
            D = lcm(*B)
            if D > 120:
                continue
            dims = tuple(D // b for b in B)
            for P in subsets(p for p in (2, 3, 5, 7, 11) if D % p == 0):
                exponents = []
                for b in B:
                    power, rem = 1, b
                    for p in P:
                        while rem % p == 0:
                            rem //= p
                            power *= p
                    exponents.append(power)
                for m in range(1, D + 1):
                    if D % m != 0:
                        continue
                    ok = any(all((m * t * a * e) % D == 0
                                 for a, t, e in zip(mult, dims, exponents))
                             for mult in partitions(D // m, dims))
                    assert ok == forced(m, B, P), (D, B, P, m)
                    tests += 1
    print("按矩阵重数和行列式指数独立枚举并核对", tests, "项。")


if __name__ == "__main__":
    trial_examples()
    monotone_trials()
    graph_trials()
    four_threshold()
    threshold_trials()
    matrix_trials()
