"""Rational primal and dual certificates for all t in [0,1] on two graphs."""
from fractions import Fraction as F

vertices = range(1, 5)


def columns(diagonal):
    edges = {(1, 2), (2, 3), (3, 4), (1, 4)}
    if diagonal:
        edges.add((2, 4))
    def adj(i, j):
        return (min(i, j), max(i, j)) in edges
    result = {}
    for mask in range(16):
        u = [i for i in vertices if mask & (1 << (i-1))]
        if any(i != k and adj(i, j) and adj(j, k) and not adj(i, k)
               for i in u for j in u for k in u):
            continue
        components = {tuple(j for j in u if j == i or adj(i, j)) for i in u}
        result[''.join(map(str, u))] = sum(1-F(1, 2**len(c)) for c in components)
    return result


def check(diagonal, low, high, primal, a, y):
    w = columns(diagonal)
    for u, value in w.items():
        assert value <= a + sum(y[int(v)-1] for v in u)
    for t in (low, high):
        z = primal(t)
        assert all(u in w and mass >= 0 for u, mass in z.items())
        assert sum(z.values()) <= 1
        for v in vertices:
            assert sum(mass for u, mass in z.items() if str(v) in u) <= t
        p = sum(w[u]*mass for u, mass in z.items())
        assert p == a + t*sum(y)
    print("diagonal", diagonal, "columns", len(w), "interval", low, high,
          "intercept", a, "slope", sum(y))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required.")
    q, h, b = F(1, 4), F(1, 2), F(1, 3)
    check(False, 0, h, lambda t: {'13': t, '24': t}, 0, [h]*4)
    check(False, h, 1, lambda t: {'13': h, '24': h}, 1, [0]*4)
    check(True, 0, b, lambda t: {'13': t, '2': t, '4': t}, 0, [h]*4)
    check(True, b, h, lambda t: {'13': t, '24': 3*t-1, '2': 1-2*t, '4': 1-2*t},
          q, [F(3, 8), q]*2)
    check(True, h, 1, lambda t: {'13': t, '24': 1-t}, 3*q, [F(1, 8), 0]*2)
