"""穷举带方向的盘周部分匹配，独立检验无弦圈证明 §4 的配对编码。

用 Python 3.10 或更高版本直接运行，默认检查周长 1 至 10。
输入 x[i] = (j, sign)，位置从 0 开始。j = i 表示自由边。
若 j != i，sign = 0 表示两次经过这条边同向，1 表示反向。

解码只读以下四项，连原盘周长也不提供。
  1. 按有根树广度顺序记录各顶点的树角槽数表
  2. 各槽中的余半边如何配对
  3. 各边两端的入侧是否相异
  4. 主面起始半边及起侧
检查范围是树展开之后的盘周。程序不替代一般计数上界的证明。
"""

from collections import Counter, deque


def inputs(rem, x):
    """最小未处理位置可以自由，或与后面任一位置以任一方向配对。"""
    if not rem:
        yield tuple(x)
        return
    a = rem[0]
    x[a] = (a, 0)
    yield from inputs(rem[1:], x)
    for i, b in enumerate(rem[1:], 1):
        for sign in (0, 1):
            x[a] = (b, sign)
            x[b] = (a, sign)
            yield from inputs(rem[1:i] + rem[i + 1:], x)


def flip(h):
    """同一条边的另一端，环边也区分两端。"""
    return h[0], 1 - h[1]


def encode(x):
    # 每条像边以首次出现的位置作临时名字。端与侧分别用一位表示。
    # path 每项是盘周一次经过的起端与所用侧。自由边的侧 1 为虚侧。
    edges = [i for i, (j, _) in enumerate(x) if i <= j]
    path = [((min(i, j), sign if i > j else 0), int(i > j))
            for i, (j, sign) in enumerate(x)]
    adj = {}
    for k, (h, s) in enumerate(path):
        t, r = path[k - 1]
        adj[h, s] = flip(t), r
        adj[flip(t), r] = h, s

    # 交替经过同端的另一侧和一个原盘角。每个分量就是一个商顶点。
    # 先从自由边虚侧出发，把链按首尾相接的循环序记录，余下均为圈。
    verts = []
    loc = {}
    incoming = {}
    for f in sorted(edges, key=lambda e: x[e][0] != e):
        for end in range(2):
            h = (f, end)
            if h in loc:
                continue
            start = h
            v = len(verts)
            row = []
            s = 1
            while h not in loc:
                loc[h] = v
                incoming[h] = s
                row.append(h)
                if (h, 1 - s) not in adj:
                    assert (start, 1) not in adj
                    break
                h, s = adj[h, 1 - s]
            else:
                assert h == start and s == 1
            verts.append(row)

    # 选一棵树。根从任一树边开始，其余顶点从指向父亲的半边开始。
    vertices = len(verts)
    seen = {0}
    queue = deque([0])
    tree = set()
    parent = {}
    while queue:
        i = queue.popleft()
        for h in verts[i]:
            nxt = loc[flip(h)]
            if nxt not in seen:
                seen.add(nxt)
                parent[nxt] = flip(h)
                tree.add(h[0])
                queue.append(nxt)
    assert len(tree) == vertices - 1
    if vertices > 1:
        for v, row in enumerate(verts):
            h = parent[v] if v else next(h for h in row if h[0] in tree)
            j = row.index(h)
            verts[v] = row[j:] + row[:j]

    # 从新顺序构造有根树广度遍历。每条树半边后留一个插槽。
    # 单顶点树只有一个槽。树的形状可由各顶点槽数和顺序复原。
    order = [0]
    for v in order:
        order.extend(loc[flip(h)] for h in verts[v]
                     if h[0] in tree and h != parent.get(v))
    slots = []
    mapid = {}
    for i, v in enumerate(order):
        counts = [] if vertices > 1 else [0]
        for j, h in enumerate(verts[v]):
            mapid[h] = (i, j)
            if h[0] in tree:
                counts.append(0)
            else:
                counts[-1] += 1
        slots.append(tuple(counts))

    # 新半边名字只用顶点序号及局部循环位置。每条边按较小半边排序。
    residual = []
    twists = []
    for e in edges:
        p, q = (e, 0), (e, 1)
        a, b = sorted((mapid[p], mapid[q]))
        if e not in tree:
            residual.append((a, b))
        twists.append((a, incoming[p] ^ incoming[q]))
    h, s = path[0]
    return (tuple(slots), tuple(sorted(residual)),
            tuple(t for a, t in sorted(twists)), (mapid[h], incoming[h] ^ s))


def decode(data):
    slots, residual, twists, root = data
    edges = list(residual)
    deg = []
    child = 1
    for v, row in enumerate(slots):
        j = 0
        for k, a in enumerate(row):
            if len(slots) > 1:
                # 根的所有树半边都指向孩子，其余顶点的位置 0 指向父亲。
                if not v or k:
                    edges.append(((v, j), (child, 0)))
                    child += 1
                j += 1
            j += a
        deg.append(j)
    assert child == len(slots)
    jump = {}
    for (a, b), t in zip(sorted(edges), twists, strict=True):
        jump[a] = (b, t)
        jump[b] = (a, t)

    # 沿主面行走。到达入侧则沿前一个半边的出侧离开，反之亦然。
    h, s = root
    path = []
    while True:
        p, t = jump[h]
        path.append((min(h, p), int(h > p)))
        v, j = p
        s ^= t
        h = (v, (j + (1 if s else -1)) % deg[v])
        s = 1 - s
        if (h, s) == root:
            break
        assert len(path) <= 2 * len(edges)
    pos = {}
    out = [(i, 0) for i in range(len(path))]
    for i, (e, d) in enumerate(path):
        if e in pos:
            j, r = pos[e]
            out[i] = (j, r ^ d)
            out[j] = (i, r ^ d)
        else:
            pos[e] = (i, d)
    assert len(pos) == len(edges)
    return tuple(out)


def main(max_length=10):
    if not __debug__:
        raise RuntimeError("请勿关闭断言检查。")
    # 数量另由递推得出，独立检查没有遗漏输入。
    older, previous = 0, 1
    grand = Counter()
    for n in range(1, max_length + 1):
        older, previous = previous, previous + 2 * (n - 1) * older
        stats = Counter()
        for x in inputs(list(range(n)), [None] * n):
            data = encode(x)
            y = decode(data)
            assert x == y, (x, y, data)
            v, r = len(data[0]), len(data[1])
            assert r == len(data[2]) - v + 1
            free = sum(i == j for i, (j, s) in enumerate(x))
            assert r or not free
            stats["all"] += 1
            if r == 0:
                stats["tree"] += 1
            if free:
                stats["boundary"] += 1
            if v == 1:
                stats["singleton"] += 1
            if any(i != j and s == 0 for i, (j, s) in enumerate(x)):
                stats["same_direction"] += 1
        assert stats["all"] == previous
        grand += stats
        print(n, dict(stats), flush=True)
    print("TOTAL", dict(grand))


if __name__ == "__main__":
    main()
