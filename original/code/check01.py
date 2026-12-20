"""枚举二元域上二阶矩阵的全部含幺子代数，并核对非线性对照。
不使用第三方库。所有生成数与链高都由闭包直接计算，不假定待检验的结论。
"""
from collections import Counter, deque
from itertools import combinations

# 二元域的加法是异或。一个二阶矩阵用两列来编码，每一列是两位。
def apply(a, v):
    return ((a & 3) if v & 1 else 0) ^ ((a >> 2) if v & 2 else 0)

def mul(a, b):
    return apply(a, b & 3) | (apply(a, b >> 2) << 2)

def subalgebras():
    # 全部含零和恒等矩阵的子集，再检验加法和复合。
    rest = sorted(set(range(16)) - {0, 9})
    for k in (0, 2, 6, 14):  # 加法子群大小只可能为 2,4,8,16
        for part in combinations(rest, k):
            a = {0, 9, *part}
            if all((x ^ y) in a and mul(x, y) in a for x in a for y in a):
                yield a

def measure(universe, extend):
    # 从底闭集逐次添一个元素。最短路为 g，最长路为 h。
    # 任意严格闭集链都能用这种单步延拓作细化。
    start = frozenset({0})
    edges = {}
    waiting = deque([start])
    while waiting:
        left = waiting.popleft()
        if left in edges:
            continue
        edges[left] = {extend(left, x) for x in universe - left}
        waiting.extend(edges[left] - edges.keys())
    size = {start: (0, 0)}
    for left in sorted(edges, key=len):
        lo, hi = size[left]
        for right in edges[left]:
            a, b = size.get(right, (len(universe), 0))
            size[right] = min(a, lo+1), max(b, hi+1)
    return size[frozenset(universe)]

def linear(algebra, copies):
    def extend(left, v):
        orbit = {sum(apply(a, (v >> (2*i)) & 3) << (2*i)
                     for i in range(copies)) for a in algebra}
        return frozenset(x ^ y for x in left for y in orbit)
    return measure(set(range(4**copies)), extend)

def meet(copies):
    def extend(left, v):
        return left | {v} | {x & v for x in left}
    return measure(set(range(2**copies)), extend)

counts = Counter()
for a in subalgebras():
    division = all(any(mul(x, y) == mul(y, x) == 9 for y in a) for x in a - {0})
    one, two = linear(a, 1), linear(a, 2)
    assert division == (two[0] == two[1])
    counts[len(a), one, two, division] += 1
print("代数大小, 单份(g,h), 双份(g,h), 是否除环, 个数")
for key, count in sorted(counts.items()):
    print(*key, count)
print("共核对", sum(counts.values()), "个含幺子代数")
result = [meet(k) for k in range(1, 4)]
assert result == [(1, 1), (3, 3), (4, 7)]
print("逐位与，1 至 3 份", result)
