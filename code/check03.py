"""四个位置的两类构造。逐个生成操作，比较两处的实际结果集合。"""
from itertools import product, combinations

positions = range(4)
pairs = list(combinations(positions,2))

def graph(old, new):
    def view(states, i, j):
        return {(state[i],state[j]) for state in states}
    return frozenset((i,j) for i,j in pairs if view(old,i,j)!=view(new,i,j))

def binary(groups, sides):
    states=[set(), set()]
    for x in product(range(2),repeat=4):
        for s in range(2):
            states[s].add(tuple(x[groups[i]]^(s&sides[i]) for i in positions))
    return graph(states[0],states[0]|states[1])

def unlimited(edges):
    states=[set(), set()]
    for x in product(range(2),repeat=len(edges)):
        for s in range(2):
            states[s].add(tuple(tuple(x[j]^(s if v==i else 0)
                for j,(u,v) in enumerate(edges) if i in (u,v)) for i in positions))
    return graph(states[0],states[0]|states[1])

graphs={binary(g,s) for g in product(positions,repeat=4) for s in product(range(2),repeat=4)}
assert len(graphs)==29
assert frozenset([(0,1),(0,2),(0,3)]) in graphs
assert frozenset([(0,1),(1,2),(2,3)]) not in graphs
for mask in range(64):
    edges=[e for j,e in enumerate(pairs) if mask>>j&1]
    assert unlimited(edges)==frozenset(edges)
print("四个有名字的位置，一比特分类构造得到 29 张图；放宽容量全部 64 张图均已逐一实现。")
