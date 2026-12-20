"""(3) 的整数递推。C[f,m] 为与给定边作用相容的单侧作用数。"""
from math import factorial, log, exp, pi

def row0(p, m):
    # f=0, 对 Y 求导。每项为 (Y 次数, 轨道自同构阶)。
    k = 3 if p == 3 else 2
    terms = [(1,3),(2,2),(4,12)] if p == 3 else [(2,1),(6,12)]
    C = [1]
    for j in range(1,m+1):
        z = 0
        for a,u in terms:
            if j >= a:
                t = k**a * a
                for l in range(1,a):
                    t *= j-l
                assert t%u == 0
                z += (t//u)*C[j-a]
        C.append(z)
    return C

def values(p, indices):
    # 对 X 求导，乘 f! k^m m!。沿 f+km=n 累加有理数 H_n 的分子 n! H_n。
    k = 3 if p == 3 else 2
    N = max(indices)
    C = [row0(p,N//k), [], []]
    tot = dict.fromkeys(indices,0)
    fact = [factorial(j) for j in range(N+1)]
    scale = [fact[m]*k**m for m in range(N//k+1)]
    for f in range(N+1):
        if f:
            prev = C[(f-1)%3]
            new = prev[:(N-f)//k+1]
            if p == 3:
                for m in range(1,len(new)):
                    new[m] += 3*m*prev[m-1]
            else:
                if f >= 2:
                    a = C[(f-2)%3]
                    for m in range(2,len(new),2):
                        new[m] += 4*(f-1)*m*(m-1)*a[m-2]
                if f >= 3:
                    a = C[f%3]
                    for m in range(0,len(new),2):
                        new[m] += (f-1)*(f-2)*a[m]
            C[f%3] = new
        for n in indices:
            if f <= n and (n-f)%k == 0:
                m = (n-f)//k
                mult, r = divmod(fact[n], fact[f]*scale[m])
                assert not r
                tot[n] += mult*C[f%3][m]**2
    return tot

def predicted(p,n):
    t = n*(log(n)-1)
    if p == 3:
        return (t/6+n**.5+n**(1/3)+2*n**.25/3+2*n**(1/12)-.75
                -log(96*pi*n)/2)
    return t/3+n*log(81/49)/6+6*(n/21)**(1/3)+log(3/8)-log(pi*n)/2

if __name__ == "__main__":
    for p in (3,5):
        totals = values(p, [1,2,3,4,5,6,100,251,500,1000,2001,4000])
        assert totals[1] == totals[2] == 1
        print("p =",p, "h_1,...,h_6 =",[totals[n] for n in range(1,7)])
        for n,h in totals.items():
            if n >= 100:
                ratio = exp(log(h)-log(factorial(n))-predicted(p,n))
                print(n, round(ratio,9), flush=True)
