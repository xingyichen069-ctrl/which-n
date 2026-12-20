"""覆盖、测量和渐近的有限核对。Python 3.10+，无第三方依赖。"""
from itertools import combinations, product
from functools import cache
from math import gcd, lcm, comb, exp, log, pi, sqrt, lgamma
import sys


def rank(rows):
    piv = {}
    for r in rows:
        while r:
            k = r.bit_length()
            if k in piv:
                r ^= piv[k]
            else:
                piv[k] = r
                break
    return len(piv)


def spaces(r):
    # 子空间映到其一组基。每个向量用一个整数表示。
    result = {frozenset([0]): ()}
    for a in range(1, 1 << r):
        for h, b in list(result.items()):
            if a not in h:
                result.setdefault(h | {a ^ x for x in h}, b + (a,))
    return result


def good(chars, basis):
    odd = set()
    for c in chars:
        sig = tuple((c & b).bit_count() % 2 for b in basis)
        odd.symmetric_difference_update({sig})
    return not odd


def pairings(chars):
    if not chars:
        yield ()
        return
    for j in range(1, len(chars)):
        for rest in pairings(chars[1:j]+chars[j+1:]):
            yield (chars[0] ^ chars[j],) + rest


def flat():
    sp = spaces(3)
    for name, chars, expected in [("甲", (0,1,2,4,3,5,6,7), 7),
                                   ("乙", (0,1,2,4,3,4,0,0), 3)]:
        assert not good(chars, (1,2,4))
        n = sum(good(chars, b) for b in sp.values() if len(b) == 2)
        assert n == expected
        # Γ→F₂ 靠 3 个提升比特与 5 个剩余平移。后 5 个系数全 0 时才缩小完整群。
        total = 0
        symp = 0
        for vector in range(1, 256):
            total += 1
            if vector < 8:
                H = frozenset(x for x in range(8) if (vector & x).bit_count()%2==0)
                symp += good(chars, sp[H])
        assert symp == expected
        print(name, "二重覆盖总数与辛二重覆盖数", total, symp)
    # 维数不固定时，穷举 r=3 的全部偶重数奇偶向量（缺失维度可用成对符号补足）。
    allowed = set()
    hist = {}
    for mask in range(256):
        chars = tuple(i for i in range(8) if mask >> i & 1)
        if len(chars) % 2:
            continue
        ok = {h for h,b in sp.items() if good(chars,b)}
        allowed.add(frozenset(ok))
        d = 3-max(len(sp[h]) for h in ok)
        assert min(rank(p) for p in pairings(chars)) == d
        if len(ok) == len(sp):
            continue
        k = min(len(b) for h,b in sp.items() if h not in ok)
        assert len(chars) >= 2**k
        if len(chars)==2**k:
            assert rank([c ^ chars[0] for c in chars]) == k
        hist[k] = hist.get(k,0) + 1
        for h,b in sp.items():
            if len(b)==k:
                top = sum(all((c & v).bit_count()%2 for v in b) for c in chars) % 2
                assert bool(top) == (h not in ok)
    print("秩三全部奇偶输入 128；不同的全子群表", len(allowed), "首次失败秩的输入直方图", hist)
    for m in range(2,6):
        r = 2*m-2
        chars = (0,)+tuple(1<<i for i in range(r))+((1<<r)-1,)
        subs = set()
        for p in pairings(chars):
            assert rank(p)==m-1
            D = {0}
            for a in p:
                D |= {x ^ a for x in D}
            subs.add(frozenset(D))
        want = 1
        for j in range(1, 2*m, 2):
            want *= j
        assert len(subs)==want
        print("实维",2*m,"极值时最小次数，最小覆盖数",2**(m-1),len(subs))


def profiles():
    # 4 个有名字的方向，遍历所有极小禁集反链。
    r = 4
    tests = 0
    for mask in range(1 << 15):
        forbidden = [i for i in range(1,16) if mask >> (i-1) & 1]
        if any(a & b in (a,b) for a,b in combinations(forbidden,2)):
            continue
        chars = tuple(x for i in forbidden for x in range(16) if x & i == x)
        for s in range(16):
            basis = [1<<k for k in range(r) if s >> k & 1]
            assert good(chars,basis) == (not any(s & i == i for i in forbidden))
        tests += 1
    print("四坐标向下封闭表（含空面）",tests)


def gram(dims, k):
    choices = [(1,)+p for p in product([-1,1],repeat=k-1)]
    rows = [tuple(s[i]*s[j] for i,j in combinations(range(k),2)) for s in choices]
    return {tuple(sum(d*r[z] for d,r in zip(dims,tup)) for z in range(k*(k-1)//2))
            for tup in product(rows, repeat=len(dims))}


def compare_gram():
    for k in (2,3,4):
        a,b=gram([1,1,1,1],k),gram([2,1,1],k)
        assert b <= a and ((a==b) == (k==2))
        assert ((0,)*(k*(k-1)//2) in a-b) == (k>2)
        print("夹角矩阵（去掉共同归一化）阶，甲乙个数",k,len(a),len(b))

def words(r, limit):
    if r == 0:
        yield ()
    for a in range(1,min(r,limit)+1):
        for w in words(r-a,a//2):
            yield (a,)+w


def targets(r, low=2):
    if r == 0:
        yield ()
    while low-1 <= r:
        for t in targets(r-(low-1),low):
            yield (low,)+t
        low *= 2


@cache
def cartan(seq, tgt):
    # 在射影空间 smash 积上算实际的复合平方。
    # 一次类出发，中间每个指数为 2 的幂，平方运算只能保持该指数或把它翻倍。
    # 从顶类倒推，把相同指数的选择数按二项式奇偶合并。
    if not seq:
        return int(all(t==1 for t in tgt))
    a = seq[0]
    groups = sorted(set(tgt)-{1})
    counts = [tgt.count(t) for t in groups]
    ans = 0
    for picks in product(*(range(c+1) for c in counts)):
        if sum(p*(t//2) for p,t in zip(picks,groups))!=a:
            continue
        if any(comb(c,p)%2==0 for c,p in zip(counts,picks)):
            continue
        nxt = [1]*tgt.count(1)
        for t,c,p in zip(groups,counts,picks):
            nxt += [t]*(c-p)+[t//2]*p
        ans ^= cartan(seq[1:],tuple(sorted(nxt)))
    return ans


def steenrod():
    sizes = []
    for r in range(3,31):
        w = list(words(r,r))
        t = list(targets(r))
        mat = [sum(cartan(u,v) << i for i,v in enumerate(t)) for u in w]
        assert len(w)==len(t)==rank(mat)
        d = r//2
        assert any(cartan((d,r-d),v) for v in t)
        sizes.append(len(t))
    print("次数 3..30，反演矩阵均满秩，阶数",sizes)
    assert [[cartan(w,t) for t in [(4,),(2,2,2)]] for w in [(2,1),(3,)]]==[[1,1],[0,1]]


def lse(logs):
    m = max(logs)
    return m+log(sum(exp(x-m) for x in logs))


def amalgam(n):
    # 对 S3 的换位限制，exp(x+xy+y/2+y^3/6) 的各项按正项卷积。
    # 非符号步骤使用浮点对数，用于观察误差，不能给出无限渐近的证明。
    logfac=[lgamma(i+1) for i in range(n+1)]
    b=[0.0]
    for t in range(1,n//2+1):
        b.append(lse([b[t-1]]+([b[t-3]] if t>=3 else []))-log(2*t))
    h, c2, s3 = [], [], []
    for t in range(n//2+1):
        f=n-2*t
        z=logfac[f]+t*log(2)+logfac[t]
        coeff=lse([b[t-i]-logfac[f-i]-logfac[i] for i in range(min(t,f)+1)])
        h.append(z+2*coeff)
        s3.append(coeff)
        c2.append(-z)
    main=(n*log(n)-n)/6+sqrt(n)+n**(1/3)+2*n**(1/6)-5/4-log(36*pi*n)/2
    print("S3 *C2 S3，n、对数误差、与局部乘除公式之比",n,
          round(lse(h)-main,9), round(exp(lse(h)+lse(c2)-2*lse(s3)),9))



def divisors(m):
    return [i for i in range(1,m+1) if m%i==0]


def antichains(divs, start=()):
    if start:
        yield start
    for i,d in enumerate(divs):
        rest=[x for x in divs[i+1:] if x%d]
        yield from antichains(rest,start+(d,))


def dihedral():
    # 直接把本原复特征值的指数乘以 t，再以逆元配成平面。
    # 这个步骤不使用 φ(q)/φ(q') 的奇偶判据。
    total = tests = 0
    for M in (3,5,9,15,27,45,63,75,105,135,225,315,625,729,945):
        ds = divisors(M)
        primes=[p for p in ds if len(divisors(p))==2]
        for gens in antichains(ds[1:]):
            if lcm(*gens)!=M:
                continue
            total += 1
            bad={t for t in ds if not any(t%d==0 for d in gens)}
            maxbad=[t for t in bad if not any(x!=t and x%t==0 for x in bad)]
            labels=[]
            for b in maxbad:
                q=1
                for p in primes:
                    if M%(b*p)==0:
                        h=p
                        while b%h==0:
                            h*=p
                        q*=h
                labels.append(q)
            assert lcm(*labels)==M
            planes=[a*(M//q) for q in labels for a in range(1,(q+1)//2) if gcd(a,q)==1]
            c=1 if len(planes)%2 else 2
            for t in ds:
                odds = set()
                lines=c
                for a in planes:
                    x=a*t%M
                    if x==0:
                        lines+=1
                    else:
                        odds.symmetric_difference_update({min(x,M-x)})
                assert (not odds and lines%2==0)==(t not in bad), (M,gens,t)
                tests+=1
            if gens==(9,15):
                print("9 和 15，极大坏约数、旋转块、实维", sorted(maxbad),sorted(labels),2*len(planes)+2*c)
    print("二面体极小次数表与奇指标检查",total,tests)


if __name__ == "__main__":
    flat()
    profiles()
    dihedral()
    compare_gram()
    steenrod()
    for n in ([100, 1000, 10000] if "--large" in sys.argv else [100,1000]):
        amalgam(n)
