"""RACG test: direct C2^V supports for S3-actions, clique collections and chi."""
from fractions import Fraction as F
from itertools import combinations
def complete(A):
    return {tuple(sorted(e)) for e in combinations(A, 2)}

def values(n,edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b);adj[b].add(a)
    gamma=F(0);chi=F(1);trans=0
    for mask in range(1,1<<n):
        U={v for v in range(n) if mask>>v&1}
        if all((adj[i]&U)==U-{i} for i in U):
            chi+=F(-1,2)**len(U)
        m=0; weight=F(0); ok=True
        while U:
            v=U.pop()
            comp=[v]
            for x in comp:
                found=adj[x]&U
                comp.extend(found);U-=found
            if not all(set(comp)-{i}<=adj[i] for i in comp):ok=False
            m+=1;weight+=1-F(1,2**len(comp))
        trans+=3**m-3
        if ok:gamma=max(gamma,weight)
    assert trans%2==0
    return -chi,gamma-1,trans//2

if __name__=='__main__':
    for r in range(3,10):
        d,a,e=r-1,r,r+1
        core=complete(range(r+1))-{(d,a)}
        for h,mu,c in ((a,F(1,2)-F(1,2**r),3),(0,F(1,2),9)):
            vals=values(r+2,core|{(h,e)})
            assert vals==(F(1,4),mu,3*2**r+c),(r,vals)
        for f in core:
            assert values(r+2,(core-{f})|{(a,e)})[1]>=F(1,2)
        assert values(r+2,core)[1]>=F(1,2)
    print('Leaf placement and every one-edge deletion, r=3..9: passed.')
    for r in range(2,7):
        A=list(range(2*r));b=2*r;c=b+1
        for u in range(r+1):
            S=A[:r];T=A[r-u:2*r-u]
            graph=complete(A)|complete(S+[b])|complete(T+[c])
            vals=values(2*r+2,graph)
            mf=F(1,2**r)-F(1,2**(2*r))
            mu=(1-F(1,2**u)) if u else (F(1,2)-F(1,2**(r+1)))
            assert vals==(mf,mu,12*2**r+6*2**u-15),(r,u,vals)
        V=set(range(2*r+2))
        U=set(range(r-1));W=set(range(r-1,2*r-1));x,y,z=2*r-1,2*r,2*r+1
        graph=complete(U|W|{x})|complete(U|{x,y})|complete(U|{y,z})
        vals=values(len(V),graph)
        assert vals==(mf,F(3,4)-F(1,2**r),12*2**r-9),(r,vals)
    print('Both three-clique families, r=2..6, all overlap sizes: passed.')
