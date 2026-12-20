"""Independent checks, Python 3.10+, standard library. No supplied code is imported or executed.
Optional: python3 check_finite.py Math_AI_Review.zip FULL_TEXT.txt
"""
from collections import Counter
from itertools import combinations,product
from math import comb,gcd,lcm,prod,factorial as fac
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import sys

def files(zipname,textname):
    z=ZipFile(zipname); root='Math_AI_Review/'
    sums=z.read(root+'SHA256SUMS.txt').decode().splitlines(); text=Path(textname).read_bytes()
    assert {root+line.split()[-1] for line in sums}==set(z.namelist())-{root+'SHA256SUMS.txt'}
    for line in sums:
        digest,name=line.split(); assert sha256(z.read(root+name)).hexdigest()==digest
    docs=[p for p in z.namelist() if p.startswith(root+'papers/')]
    assert all(z.read(p) in text for p in docs)
    print(f'Input: {len(sums)} manifest entries checked, {len(docs)} papers in text.')

def roots35():
    # Phi_35=(1-x^35)(1-x)/((1-x^5)(1-x^7)), ascending coefficients.
    c=[int(i==0)-int(i==1) for i in range(25)]
    for d in (5,7):
        for i in range(d,25): c[i]+=c[i-d]
    assert c[-1]==1
    v=[1]+[0]*23; rows=[]
    for _ in range(35):
        rows.append(v); v=[a-v[-1]*b for a,b in zip([0]+v[:-1],c[:-1])]
    # Integer packing cannot equate two different remainder vectors in this range.
    base=1+max(sum(map(abs,col)) for col in zip(*rows))
    weights=[sum(x*base**i for i,x in enumerate(row)) for row in rows]
    def enumerate_sums(ws):
        a=[0]
        for w in ws:a.extend([i+w for i in a])
        return a
    left={}
    for mask,x in enumerate(enumerate_sums(weights[:17])):
        left.setdefault(x,[]).append(mask.bit_count())
    n=Counter()
    for mask,x in enumerate(enumerate_sums(weights[17:])):
        for k in left.get(-x,()):n[k+mask.bit_count()]+=1
    pred=Counter({5*j:comb(7,j) for j in range(8)})
    pred.update({7*j:comb(5,j) for j in range(1,5)})
    assert pred==n
    print('U09: all 2^35 subsets, zero sums incl. empty/full:',sum(n.values()), sorted(n.items()))

def trees(M):
    # Enumerate all spanning edge sets, no Kruskal, and group by path gcds.
    n=len(M); vs=range(n); E=list(combinations(vs,2)); L=lcm(*M)
    cost={(i,j):L//gcd(M[i],M[j]) for i,j in E}
    best=None; cnt=Counter(); ntree=0
    for es in combinations(E,n-1):
        adj=[[] for _ in vs];
        for i,j in es:adj[i].append(j);adj[j].append(i)
        seen={0}; stack=[0]
        while stack:
            for w in adj[stack.pop()]:
                if w not in seen:stack.append(w);seen.add(w)
        if len(seen)!=n:continue
        ntree+=1; value=sum(cost[e] for e in es)
        if best is None or value<best:best=value;cnt.clear()
        if value>best:continue
        data=[]
        for i in vs:
            a=[0]*n; a[i]=M[i];st=[i]
            while st:
                j=st.pop()
                for k in adj[j]:
                    if not a[k]:a[k]=gcd(a[j],M[k]);st.append(k)
            data+=a[i+1:]
        cnt[tuple(data)]+=1
    assert ntree==n**(n-2)
    return ntree,sum(cnt.values()),len(cnt),sorted(cnt.values())

def mst():
    a=trees((6,10,14,15,22));assert a==(125,8,4,[1,1,3,3]);print('T12: trees, min trees, types, multiplicities:',a)
    # Coprime layer markers and private labels; primality not needed.
    m=7; M=[1]*m; marker=2
    for j in range(m,1,-1):
        for i in range(1,j+1):
            if i==j or (i-j)%2:M[i-1]*=marker
        marker=lcm(*M)+1
    step=lcm(*M)*fac(m)
    for i in range(m):M[i]*=step*(i+1)+1
    a=trees(M); assert a[2]==36
    print('T13: 7-element example, trees, min trees, types:',a[:3])

def first():
    # n<=17: no disjoint nontrivial prime cycles of distinct allowed lengths.
    h=[[1],[1]]; a=[[0],[0]]
    for n in range(1,18):
        def cycles(k):return comb(n,k)*fac(k-1) if n>=k else 0
        R,Q,Y=map(cycles,(11,13,17)); x,z=1+R,1+Q
        for j,extra in enumerate((x*z,1+R+Q)):
            h[j].append(x*(1+R+Q)+Y*extra)
            trans=h[j][n]-sum(comb(n-1,k-1)*fac(k-1)*a[j][k]*h[j][n-k] for k in range(1,n))
            result,rem=divmod(trans,fac(n-1));assert rem==0;a[j].append(result)
    assert a[0][:17]==a[1][:17] and a[0][17]-a[1][17]==R*Q
    print('T14: first differing index 17; counts and difference:',a[0][-1],a[1][-1],R*Q)

def spaces(r):
    result={frozenset({0})}
    for v in range(1,1<<r):
        result|={s|{a^v for a in s} for s in result if v not in s}
    return sorted(result,key=len)

def graphs():
    # All 1362 subgroups of S3 x (C2)^4. Each is a graph of a map
    # B<=S3 -> (F2^4)/K, lifted to the product; a nontrivial map factors
    # through sign. Include all point stabilizers, even the non-product ones.
    VS=range(5); subsets=range(32); order=[(6 if s&1 else 1)*(1<<(s>>1).bit_count()) for s in subsets]
    tables=Counter(); total=mixed=0
    for K in spaces(4):
        reps=sorted({min(x^k for k in K) for x in range(16)})
        for B in (1,2,2,2,3,6):
            for w in reps if B in (2,6) else [0]:
                total+=1;mixed+=int(w!=0); values=[]
                for S in subsets:
                    def hit(y):return sum(1 for k in K if not ((k^y)&~(S>>1)))
                    c=hit(0)
                    if S&1:c=(B//2)*(c+hit(w)) if w else B*c
                    values.append(c*(96//order[S]))
                tables[tuple(values)]+=1
    def vertices(S):return [i for i in VS if (S>>i)&1]
    E=list(combinations(VS,2)); num=0
    for bits in range(1<<len(E)):
        nb=[1<<v for v in VS]
        for j,(u,v) in enumerate(E):
            if (bits>>j)&1:nb[u]|=1<<v;nb[v]|=1<<u
        def clique(U):return all((nb[i]&U)==U for i in vertices(U))
        W=31; terms=[]
        while W:
            v=next((i for i in vertices(W) if clique(nb[i]&W)),None)
            if v is None:break
            bag=nb[v]&W;W^=1<<v;terms.append((bag& W,bag))
        if W:continue
        num+=1
        def weight(S):
            val=0
            while S:
                U=nb[vertices(S)[0]]&S
                if any(nb[i]&S!=U for i in vertices(U)):return -1
                val+=96-96//order[U];S^=U
            return val
        best=max(map(weight,subsets))
        maximum=max(sum(lam[s]-lam[b] for s,b in terms) for lam in tables)
        assert maximum==best
    assert num==822 and total==1362
    print('T19: chordal graphs, subgroups, non-product (S3 vs (C2)^4), distinct orbit tables, cases:',num,total,mixed,len(tables),num*total)

def parity():
    r=4; planes=spaces(r); full=range(1<<r)
    moments=sorted(((x.bit_count(),sum(1<<a for a in full if a&x==x)) for x in full if x))
    tests=[]
    for H in planes:
        z={}
        for a in full:
            sig=tuple((a&h).bit_count()%2 for h in sorted(H)); z[sig]=z.get(sig,0)|(1<<a)
        tests.append((len(H).bit_length()-1, list(z.values())))
    out=Counter()
    for half in range(1<<15):
        pattern=2*half+half.bit_count()%2
        first=next((k for k,mask in moments if (pattern&mask).bit_count()%2),0)
        rank=next((k for k,masks in tests if any((m&pattern).bit_count()%2 for m in masks)),0)
        assert first==rank and (not first or pattern.bit_count()>=2**first)
        out[rank]+=1
    print('T29: rank-4 parity patterns (0=all pass):', sorted(out.items()))

def dihedral():
    cases=0;div=lambda m:[d for d in range(1,m+1) if m%d==0]
    for M in range(3,106,2):
        ds=div(M)
        for mask in range(1,1<<(len(ds)-1)):
            D=[d for j,d in enumerate(ds[1:]) if mask>>j&1]
            if lcm(*D)!=M or any(a%b==0 or b%a==0 for a,b in combinations(D,2)):continue
            bad=[b for b in ds if all(b%d for d in D)]
            maxbad=[b for b in bad if not any(c!=b and c%b==0 for c in bad)]
            Q=[prod(p**(1+sum(1 for k in range(1,M.bit_length()+1) if b%p**k==0)) for p in div(M//b) if p>1 and len(div(p))==2) for b in maxbad]
            assert lcm(*Q)==M
            for t in ds:
                # Use actual primitive exponent sets and count restricted characters.
                chars=Counter((a*t*(M//q))%M for q in Q for a in range(q) if gcd(a,q)==1)
                obstruction=any(v%2 for a,v in chars.items() if a)
                assert obstruction==(t in bad);cases+=1
    print('T35-36: odd rotation order 3..105, antichain-index pairs:',cases)

def holonomy_bound():
    # Independent finite tests of the group-order inequality in report §5.1.
    # Here k < p^2, so disjoint p-cycles generate a Sylow p-subgroup of S_k.
    # For each C not containing the all-ones vector, it suffices to check the
    # full stabilizer of C in this Sylow group; any permissible Q lies in it.
    def M(p,k):
        n=k
        while k:
            k//=p
            n+=k
        return n
    for p,k in ((3,6),(5,5)):
        coords=range(k)
        perms=[tuple((i//p)*p+(i+s[i//p])%p for i in coords)
               for s in product(range(p), repeat=k//p)]
        assert k%p==0 and len(perms)==p**(M(p,k)-k)
        n=eligible=best=0
        for d in range(k+1):
            for pivots in combinations(coords,d):
                free=[j for j in coords if j not in pivots]
                entries=[(i,j) for i,q in enumerate(pivots) for j in free if j>q]
                rows=[[int(q==j) for j in coords] for q in pivots]
                def contains(x):
                    return all((sum(x[q]*r[j] for q,r in zip(pivots,rows))-x[j])%p==0 for j in free)
                for coeffs in product(range(p),repeat=len(entries)):
                    n+=1
                    for (i,j),v in zip(entries,coeffs): rows[i][j]=v
                    if contains([1]*k): continue
                    eligible+=1
                    stab=sum(all(contains([r[j] for j in perm]) for r in rows) for perm in perms)
                    best=max(best,stab*p**d)
        # Cross-check the number of subspaces using Gaussian binomial coefficients.
        def subspaces(k,d):
            return prod(p**k-p**i for i in range(d))//prod(p**d-p**i for i in range(d))
        assert n==sum(subspaces(k,d) for d in range(k+1))
        assert n-eligible==sum(subspaces(k-1,d) for d in range(k))
        assert best==p**M(p,k-1)
        print(f'T37 lemma: p={p}, k={k}; subspaces={n}, no all-ones={eligible}, max |C||Stab(C)|={best}')
    for p,e in ((3,3),(5,2),(3,6),(5,4)):
        k=next(k for k in range(1,e+1) if M(p,k)>=e)
        delta=((p-1)//2)%2
        def parity_up(t):return t+(delta-t)%2
        upper=e*(p-1)+2*delta*(e-1)+parity_up((e-1).bit_length()+1)+parity_up(e)
        lower=k*(p-1)+2
        assert lower<=upper
        print(f'T37: {lower} <= D({p},{e}) <= {upper} (k0={k})')

if __name__=='__main__':
    if len(sys.argv)==3:files(*sys.argv[1:])
    for job in (roots35,mst,first,graphs,parity,dihedral,holonomy_bound):job()
