"""小规模穷举树与全部单类表的公式，对比两种最低代价。"""
from itertools import combinations, product
from math import gcd, lcm
from check04 import forced, subsets


def components(nodes, edges):
    labels = {a: a for a in nodes}
    for a, b in edges:
        if a not in labels or b not in labels:
            continue
        x, y = labels[a], labels[b]
        if x != y:
            labels = {v: x if t == y else t for v, t in labels.items()}
    return len(set(labels.values()))


def trial(M):
    D = {n for a in M for n in range(1, a+1) if a % n == 0}
    L = lcm(*M)
    vals = []
    for E in combinations(combinations(M, 2), len(M)-1):
        if components(M, E) != 1:
            continue
        cost = 1 - sum(L//v for v in M) + sum(L//gcd(a,b) for a,b in E)
        connected = all(components([a for a in M if a % n == 0], E) == 1 for n in D)
        vals.append((cost, connected))
    opt = min(c for c, _ in vals)
    ok = any(b for c, b in vals)
    assert all(b == ok for c, b in vals if c == opt)
    rank = 1
    for n in D:
        upper = [v for v in D if v != n and v % n == 0]
        c = components(upper, [(v,w) for v,w in product(upper, repeat=2) if v % w == 0])
        rank += (c-1) * (L//n)
    assert rank >= opt and (rank == opt) == ok, (M, rank, opt)
    return opt, rank


if __name__ == "__main__":
    assert trial((6,10,15)) == (7,22)
    print("约数集由 6、10、14、15 生成时的两个最小值", trial((6,10,14,15)))
    count = 0
    for k in range(1, 6):
        for M in combinations(range(1,13),k):
            if all(b % a for a,b in combinations(M,2)):
                trial(M)
                count += 1
    print("以 1 至 12 中至多 5 个数作整除极大元，逐树核对", count, "张表。")
    for P in subsets([11,13,17]):
        assert forced(36, [99,44,234,204,1287,748,1326], P) == (len(P) >= 2)
    print("36 的三角形反例全部 8 项通过。")
