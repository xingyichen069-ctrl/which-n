"""只输入整除极大元。默认运行全部试验，或传入一组极大元，例如 6 10 14 22 15。"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, lcm, factorial, prod
from random import Random
import sys


def validate(M):
    if not M or min(M) < 1 or any(x % y == 0 or y % x == 0 for x,y in combinations(M, 2)):
        raise ValueError("需输入非空、两两无整除关系的正整数集（单点可用）。")


def count(M):
    """降序合并。只记录过去各层的边数和归属，无须枚举约数、树、群。"""
    validate(M)
    L = lcm(*M)
    cost = 1 - sum(L // x for x in M)
    classes = trees = 1
    blocks = [{x} for x in M]
    events = []
    for g in sorted({gcd(a, b) for a,b in combinations(M, 2)}, reverse=True):
        hits = [B for B in blocks if any(a % g == 0 for a in B)]
        k = len(hits)
        if k < 2:
            continue
        sizes = [sum(a % g == 0 for a in B) for B in hits]
        # 既有森林中，g 的倍数之间的已选边数可从历史读出。
        s = [size - sum(e["k"] - 1 for e in events if e["g"] % g == 0
                        and e["anchor"] in B) for B, size in zip(hits, sizes)]
        r = sum(s) - k + 1
        ways = r**(k-2) * prod(s)
        assert min(s) > 0
        costsave = (k-1) * (L // g)
        cost += costsave
        classes *= ways
        trees *= sum(sizes)**(k-2) * prod(sizes)
        events.append(dict(g=g, k=k, s=tuple(s), r=r, ways=ways, anchor=min(hits[0])))
        blocks = [B for B in blocks if B not in hits] + [set.union(*hits)]
    assert len(blocks) == 1
    return cost, classes, trees, events


def prufer_trees(n):
    if n == 1:
        yield ()
        return
    for word in product(range(n), repeat=n-2):
        deg = [1]*n
        for a in word:
            deg[a] += 1
        edges = []
        for a in word:
            b = deg.index(1)
            edges.append((a,b))
            deg[a] -= 1
            deg[b] -= 1
        edges.append(tuple(i for i,d in enumerate(deg) if d == 1))
        yield edges


def path_signature(M, edges):
    # 从每个源沿树走，把整条路径上的最大公因数作为两端共用的最大次数。
    adj = [[] for a in M]
    for a,b in edges:
        adj[a].append(b)
        adj[b].append(a)
    out = []
    for start, label in enumerate(M):
        values = [0]*len(M)
        todo = [(start, -1, label)]
        while todo:
            v,parent,d = todo.pop()
            values[v] = d
            for w in adj[v]:
                if w != parent:
                    todo.append((w, v, gcd(d, M[w])))
        out.extend(values[start+1:])
    return tuple(out)


def brute(M):
    L = lcm(*M)
    base = 1 - sum(L // x for x in M)
    W = [[L // gcd(x,y) for y in M] for x in M]
    best = None
    signatures = Counter()
    total = 0
    for E in prufer_trees(len(M)):
        total += 1
        val = base + sum(W[a][b] for a,b in E)
        if best is None or val < best:
            best = val
            signatures.clear()
        if best == val:
            signatures[path_signature(M,E)] += 1
    return (best, len(signatures), sum(signatures.values())), signatures, total


def limit(n):
    return factorial(n//2)*factorial((n-1)//2)


def sharp(n):
    # 用互素的素数幂代替超递增素数。每个点另有一个私有素数。
    primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]
    M = primes[n:2*n]
    bound = 1
    for j in range(n-1, 0, -1):
        p = primes[j]
        weight = p
        while weight <= bound:
            weight *= weight
        for i in range(j):
            if (i-j) % 2:
                M[i] *= weight
        M[j] *= weight
        bound *= weight
    return tuple(M)


def verify():
    samples = set()
    for n in range(1,6):
        for M in combinations(range(1,19), n):
            if all(y % x for x,y in combinations(M,2)):
                samples.add(M)
    rng = Random(517)
    for n, amount in [(6, 150), (7, 12)]:
        for _ in range(amount):
            samples.add(tuple(sorted(rng.sample(range(50,100), n))))
    samples.update([(6,10,14,22,15), (6,10,14,22,15,77,26), (6,10,15)])
    for n in range(1,10):
        M = sharp(n)
        assert count(M)[1] == limit(n)
        if n <= 8:
            samples.add(M)
    seen, nonsingle, peak = 0, 0, defaultdict(int)
    for M in sorted(samples, key=lambda x:(len(x),x)):
        (cost, number, trees), sigs, total = brute(M)
        ans = count(M)
        assert ans[:3] == (cost, number, trees), (M,ans,(cost,number,trees))
        assert number <= limit(len(M))
        peak[len(M)] = max(peak[len(M)], number)
        nonsingle += number > 1
        seen += total
    print("样本",len(samples),"非唯一",nonsingle,"枚举编号树",seen)
    print("分规模最大值",dict(peak))
    for M in [(6,10,15), (6,10,14,15), (6,10,14,22,15), (6,10,14,22,15,77,26)]:
        res, sigs, _ = brute(M)
        print(M,"(代价, 类型, 树)",res,"各类含树",sorted(sigs.values()))


if __name__ == "__main__":
    if len(sys.argv)>1:
        M = tuple(map(int, sys.argv[1:]))
        c, N, t, steps = count(M)
        print("最低自由秩", c, "同构类", N, "最小树", t)
        for row in steps:
            print(row)
    else:
        verify()
