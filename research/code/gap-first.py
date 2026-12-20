"""Direct finite test. Eliminate no separators; compute chi by the clique sum."""
from itertools import product, combinations
from math import prod
from collections import Counter
def run(n,vals):
    graph_edges=list(combinations(range(n),2))
    sets=range(1<<n)
    members={m:tuple(i for i in range(n) if (m>>i)&1) for m in sets}
    sign={m:(-1)**(m.bit_count()+1) for m in range(1,1<<n)}
    tables=[]
    for q in product(vals,repeat=n):
        D=prod(q)
        w=[D-D//prod(q[i] for i in members[m]) for m in sets]
        c=[0]+[sign[m]*(D//prod(q[i] for i in members[m]))*prod(q[i]-1 for i in members[m]) for m in range(1,1<<n)]
        tables.append((D,w,c,q))
    num=0;small=Counter(); example={}; large=0
    full=(1<<n)-1
    for graph in range(1<<len(graph_edges)):
        nbr=[1<<i for i in range(n)]
        for j,(x,y) in enumerate(graph_edges):
            if graph & (1<<j):
                nbr[x]|=1<<y;nbr[y]|=1<<x
        m=full
        while m:
            x=next((i for i in members[m] if all((nbr[j]&(nbr[i]&m))==(nbr[i]&m) for j in members[nbr[i]&m])),None)
            if x is None:break
            m ^= 1<<x
        if m or graph==(1<<len(graph_edges))-1:continue
        num+=1
        cliques=[m for m in range(1,1<<n) if all((nbr[j]&m)==m for j in members[m])]
        clusters=[]
        for m0 in range(1,1<<n):
            m=m0;comps=[]
            while m:
                u=nbr[members[m][0]]&m
                if any(nbr[j]&m!=u for j in members[u]):break
                comps.append(u);m^=u
            if not m:clusters.append(tuple(comps))
        for D,w,c,q in tables:
            F=sum(c[j] for j in cliques)
            g=0
            for comp in clusters:
                cur=0
                for j in comp:cur+=w[j]
                if cur>g:g=cur
            t=g-F
            assert t>=0
            if 0<=6*t<D:
                k,r=divmod(D,D-6*t)
                assert r==0,(n,graph,q,t,D)
                small[k]+=1
                example.setdefault(k,(graph,q))
            else:large+=1
    print('n',n,'q',vals,'noncomplete chordal',num,'cases',num*len(tables),'small',sorted(small.items()),'large',large,flush=True)
if __name__=='__main__':
    for n in range(2,6):run(n,(2,3,4,5))
    run(6,(2,3))
