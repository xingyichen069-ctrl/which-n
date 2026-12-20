"""圈图 §2、§4、§6 的局部检查，所有权重乘以 144 后作整数比较。"""
from itertools import product,permutations
from functools import lru_cache

@lru_cache(None)
def path(p):
 if not p:return 0
 ans=max(path(p[1:]),12*p[0]+path(p[2:]))
 if len(p)>1:ans=max(ans,12*(p[0]+p[1])-p[0]*p[1]+path(p[3:]))
 return ans

@lru_cache(None)
def gamma(p):
 return max(path(p[1:]),12*p[0]+path(p[2:-1]),12*(p[0]+p[1])-p[0]*p[1]+path(p[3:-1]),12*(p[0]+p[-1])-p[0]*p[-1]+path(p[2:-2]))

def sols(m):
 for w in product("ABI",repeat=m):
  if any(c=="I" and w[i-1]=="I" or c=="B" and "I" not in [w[i-1],w[(i+1)%m]] for i,c in enumerate(w)):continue
  yield w

def check_words(m):
 n=0
 for w in sols(m):
  g=gamma(tuple(6 if c=="A" else 8 for c in w))
  for s in product([0,1],repeat=m):
   f=sum(72*s[i]-36*s[i]*s[i-1] for i in range(m))
   for i,c in enumerate(w):
    if not s[i]:continue
    if c=="I":f+=24-12*(s[i-1]+s[(i+1)%m])
    if c=="B":f+=24-max((16 if w[j]=="I" or w[j]=="B" and j>i else 12)*s[j] for j in ((i-1)%m,(i+1)%m))
   assert f<=g,(w,s,f,g)
   n+=1
 return n

def check4(m):
 n=0
 for p in product((6,8,9),repeat=m-1):
  g=gamma((9,)+p)
  for t in product(*[(0,x) for x in p]):
   f=108+3*(t[0]+t[-1])+12*sum(t[1:-1])-sum(x*y for x,y in zip(t[1:-1],t[2:-1]))-(t[0]*t[1]+t[-1]*t[-2])//2
   assert f<=g,(p,t,f,g)
   n+=1
 return n

def checkmap(k,m):
 id=tuple(range(k))
 inv=[p for p in permutations(id) if all(p[p[j]]==j for j in id)]
 adj={p:[q for q in inv if all(p[q[j]]==q[p[j]] for j in id)] for p in inv}
 def orbits(gens):
  seen=set()
  for x in id:
   if x in seen:continue
   q=[x];seen.add(x)
   for a in q:
    for p in gens:
     if p[a] not in seen:
      q.append(p[a]);seen.add(p[a])
   yield q
 def tuples(w):
  if len(w)==m:
   if w[0] in adj[w[-1]] and len(next(orbits(w)))==k:yield w
   return
  for p in adj[w[-1]] if w else inv:
   yield from tuples(w+(p,))
 n=0
 for gen in tuples(()):
  E=sum(len(list(orbits((p,)))) for p in gen)
  V=sum(len(list(orbits((p,gen[i-1])))) for i,p in enumerate(gen))
  fixed=[i for i,p in enumerate(gen) if p==id]
  for b in product((0,1),repeat=len(fixed)):
   I={i for i,x in zip(fixed,b) if x}
   if any((i+1)%m in I for i in I):continue
   c=0
   for i in I:
    P=[gen[i-1],gen[(i+1)%m]]
    c+=sum(all(p[x]!=x for p in P for x in Q) for Q in orbits(P))
   r=E-V-k-c+2
   assert r>=0
   if r==0:
    assert all(i in I or all(p[x]!=x for x in id) for i,p in enumerate(gen))
    assert c>=len(I)
   n+=1
 return n

if __name__=='__main__':
 for m in range(5,9):
  print('words',m,check_words(m),'pivot',m,check4(m),flush=True)
 for m in range(5,8):
  for k in range(1,5):print('maps',m,k,checkmap(k,m),flush=True)
