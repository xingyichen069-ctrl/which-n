"""直接按定义做小规模核对。Python 3 标准库，无需网络，约数秒。"""
from itertools import combinations, permutations, product
from math import gcd, comb

def check_projection():
    # H^2=16I；3G=4I-H，应满足 (3G)^2=8(3G)
    def entry(x, y):
        bits = (x & 5) << 1 | (x & 10) >> 1
        return (-1) ** ((bits & y).bit_count() % 2)

    g = [[4 * int(x == y) - entry(x, y) for y in range(16)] for x in range(16)]
    for i, j in product(range(16), repeat=2):
        assert g[i][j] == g[j][i]
        assert abs(g[i][j]) == (3 if i == j else 1)
        assert sum(g[i][k]*g[k][j] for k in range(16)) == 8*g[i][j]
    print("A1   16 条线的 256 个 Gram 矩阵元均通过精确整数核对")

def check_polygons():
    # Phi_15 = x^8-x^7+x^5-x^4+x^3-x+1。按多项式整除判断零和，
    # 不用行列判据，枚举小一档的 3x5 版本。
    phi = [1,-1,0,1,-1,1,0,-1,1]
    accepted = []
    for mask in range(1 << 15):
        f = [(mask >> i) & 1 for i in range(15)]
        v = f[:]
        for i in range(14,7,-1):
            for j in range(9):
                v[i-8+j] -= v[i]*phi[j]
        if not any(v):
            accepted.append(mask)
            assert any(all(f[i] == f[(i+step)%15] for i in range(15)) for step in (3,5))
    assert len(accepted) == 2**3 + 2**5 - 2
    print("A2   15 次单位根的 32768 个子集，零和的有",len(accepted),"个，含空集")

def divisors(n):
    return [p for p in range(2,n+1) if n%p==0 and all(p%j for j in range(2,p))]

def check_tracks():
    # t=0 在 T 时，初位是一个排列。整体平移后令 x_0=0。
    # 非空 T 可以先平移时间，让某个被检查时刻成为 t=0。
    total = 0
    for n in range(1,10):
        good = set()
        for tail in permutations(range(1,n)):
            x = (0,)+tail
            mask = 1
            for t in range(1,n):
                if len({(x[j]+t*j)%n for j in range(n)})==n:
                    mask |= 1 << t
            good.add(mask)
        for mask in range(1,1<<n,2):
            ts = [t for t in range(n) if mask>>t&1]
            actual = any(y&mask == mask for y in good)
            predicted = all(len({t%p for t in ts})<p for p in divisors(n))
            assert actual == predicted, (ts,n)
            total += 1
    def count(t):
        return sum(len({(x[j]+t*j)%4 for j in range(4)})==4 for x in permutations(range(4)))
    assert (count(2), count(4))==(8,24)
    for n in range(1,301):
        def valid(t):
            return {i for i in range(n) if gcd(i,n)==gcd(i+t,n)==1}
        even = n & -n
        odd = n//even
        u = next(v for v in range(n) if (v-1)%even==0 and (v-2)%odd==0)
        assert {b*u%n for b in valid(2)}==valid(4)
    print("B1   1≤n≤9 共",total,"组含 0 的时刻集合。模 4 的完整解数为 8、24。1 至 300 的斜率双射通过")

def check_cards():
    hits = {}
    for n in range(2,11):
        # 枚举所有减 1 后含 0，且最大指数不超过 2n-2 的无重复甲牌。
        # 由常数项 1 逐项解出乙，不使用分圆分解。
        length = 2*n-1
        target = [min(k+1,length-k) for k in range(length)]
        hits[n]=0
        for tail in combinations(range(1,length),n-1):
            b=[]
            for k in range(length):
                c=target[k]-sum(b[k-a] for a in tail if a<=k)
                if c<0 or (c and k+tail[-1]>=length):
                    break
                b.append(c)
            if len(b)==length and sum(b)==n and max(b)>1:
                hits[n]+=1
        assert bool(hits[n]) == (len(divisors(n))>=2)
    print("B2   无序甲牌的合法选择数（逐项除法）",hits)

def gf_product(a,b,dim):
    mod={2:0b111,3:0b1011}[dim]
    z=0
    while b:
        if b & 1: z ^= a
        b >>= 1
        a <<= 1
        if a & (1<<dim): a ^= mod
    return z

def check_orbits():
    # 每个位置是一个映射的值表。原来的共同平移不会改变两处差值，
    # 所以不同差值的个数等于两处联合轨道的扩大倍数。
    for a in (2,3):
        alphabet=range(1<<a)
        for b in range(1,a+1):
            maps=[]
            for c in product(alphabet,repeat=a-b+1):
                row=[]
                for s in alphabet:
                    v, t=0,s
                    for coef in c:
                        v ^= gf_product(coef,t,a)
                        t=gf_product(t,t,a)
                    row.append(v)
                maps.append(row)
            minimum = min(len({s^t for s,t in zip(x,y)}) for x,y in combinations(maps,2))
            assert minimum==2**b
            print("轨道  a=k=%d，b=%d，位置 %d，对数 %d，最小扩大倍数 %d" %
                  (a,b,len(maps),comb(len(maps),2),minimum))
    rows=[[gf_product(c,x,3)&3 for x in range(8)] for c in range(8)]
    assert all(len({u^v for u,v in zip(i,j)})==4 for i,j in combinations(rows,2))
    # 读数域 2、4、4 的前缀构造，穷举小群和大群。
    narrow={(x>>1,x,x) for x in range(4)}
    wide=narrow|{(x>>1,x^2,x^3) for x in range(4)}
    for k in (1,2):
        for indices in combinations(range(3),k):
            def size(A): return len({tuple(t[j] for j in indices) for t in A})
            assert size(wide)==k*size(narrow)
    print("轨道  a=3，b=k=2 的 8 处构造及不等长 2、4、4 构造通过")

if __name__=="__main__":
    check_projection()
    check_polygons()
    check_tracks()
    check_cards()
    check_orbits()
