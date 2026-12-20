"""用树上的置换圈型逐项计算同态数与子群数。仅用 Python 标准库。"""
from collections import Counter, defaultdict
from functools import lru_cache
from math import factorial as fac, gcd, prod, comb


@lru_cache(None)
def types(order, n):
    """满足 x^order=1 的 S_n 共轭类。每类给一个 (圈长, 圈数) 表及元素数。"""
    lengths = [i for i in range(1,n+1) if order % i == 0]
    out = []
    def add(i, left, parts, denom):
        if left == 0:
            out.append((tuple(parts), fac(n)//denom))
            return
        if i < 0:
            return
        d = lengths[i]
        for k in range(left//d + 1):
            if k:
                parts.append((d,k))
            add(i-1, left-d*k, parts, denom * d**k * fac(k))
            if k:
                parts.pop()
    add(len(lengths)-1, n, [], 1)
    return tuple(out)


def restrict(cycles, power):
    sizes = Counter()
    for d,k in cycles:
        c = gcd(d, power)
        sizes[d//c] += c*k
    return tuple(sorted(sizes.items(),reverse=True))


def hom(r, q, primes, marked, n):
    """顶点和边按循环群的阶给出。消去一棵子树时只向父节点传递边的圈型。"""
    P = prod(primes)
    def rec(order, edge, children):
        msg = defaultdict(int)
        for cycles, number in types(order,n):
            val = number
            for size, child in children:
                val *= child.get(restrict(cycles,order//size), 0)
            if edge:
                msg[restrict(cycles, order//edge)] += val
            else:
                msg[()] += val
        if not edge:
            return msg[()]
        # 按对称群共轭，每个具体的边置换得到同样多延拓。
        cnt = dict(types(edge,n))
        assert all(v % cnt[c] == 0 for c,v in msg.items())
        return {c:v//cnt[c] for c,v in msg.items()}

    leaf = rec(r*q,r,[])
    star = [(p,rec(r*p,p,[(r,leaf)] if j == marked else []))
            for j,p in enumerate(primes)]
    return rec(P,0,star)


def subgroup_counts(r,q,primes,marked,limit):
    # 只从同态数恢复子群数。按包含点 1 的轨道大小递推传递作用数。
    values = [1]
    transitive = [0]
    out = [0]
    for n in range(1,limit+1):
        value = hom(r,q,primes,marked,n)
        values.append(value)
        count = value - sum(comb(n-1,d-1) * transitive[d]*values[n-d]
                            for d in range(1,n))
        assert count >= 0 and count % fac(n-1) == 0
        transitive.append(count)
        out.append(count // fac(n-1))
    return out


def run(r,q,primes,limit,check=True):
    tables = [subgroup_counts(r,q,primes,i,limit) for i in range(len(primes))]
    print("r,q,p =",r,q,primes,"逐项核至",limit)
    for i,x in enumerate(tables):
        for j,y in enumerate(tables[i+1:],i+1):
            n = next((d for d in range(1,limit+1) if x[d]!=y[d]), None)
            print("组", i+1,j+1, "首异",n,"差值", x[n]-y[n] if n else None)
            if check:
                assert n == primes[i]
                X = 1+fac(n)//(r*fac(n-r))
                Z = 1+fac(n)//(q*fac(n-q))
                assert x[n]-y[n] == X**(len(primes)-2)*(X-1)*(Z-1)
    return tables


if __name__ == "__main__":
    two = run(11,13,(17,19),20)
    print("这两组的第17项",two[0][17],two[1][17])
    run(23,29,(31,37,41,43),44)
    for q in [29,53,83]:
        run(11,q,(13,17),q,False)
