"""最小格分类的独立上界核验，仅用整数。
P 依降幂存储，首项 p。检验必要条件，输出可能多项式组。
三进一次域单列，因 -2/3 是实根区间端点。存在性见正文构造。
"""
from itertools import product,combinations_with_replacement
from math import comb,isqrt,prod

def xval(P,x,y=1):
 return sum(t*x**(len(P)-1-i)*y**i for i,t in enumerate(P))
def necessary_signs(P,l,r): # 仅作必要条件，含各阶导数在端点的符号和判别式
 while len(P)>1:
  d=len(P)-1
  if xval(P,*l)*(-1)**d<=0 or xval(P,*r)<=0:return False
  if d==2:
   a,b,c=P
   if b*b-4*a*c<=0:return False
  if d==3:
   a,b,c,e=P
   if b*b*c*c-4*a*c**3-4*b**3*e-27*a*a*e*e+18*a*b*c*e<=0:return False
  if d==4:
   a,b,c,e,f=P
   if 4*(12*a*f-3*b*e+c*c)**3-(72*a*c*f+9*b*c*e-27*a*e*e-27*b*b*f-2*c**3)**2<=0:return False
  P=[a*(d-i) for i,a in enumerate(P[:-1])]
 return True
def polys(p,d):
 bound=2 if p==3 else 1
 # 对三进高次先枚举 P(0), P(1)，由此解出一次项，其余由根界限制。
 def possible():
  if p!=3 or d<3:
   yield from product(*(range(-m,m+1) for m in (p*comb(d,j)*bound**j for j in range(1,d+1))))
   return
  for v0 in range(-min(3*2**d,729//4**d),min(3*2**d,729//4**d)+1):
   if not v0:continue
   h=729//(4**d*abs(v0))
   for v1 in range(-h,h+1):
    if not v1:continue
    for start in product(*(range(-m,m+1) for m in (3*comb(d,j)*2**j for j in range(1,d-1)))):
     if start[0]%3==0:continue
     yield start+(v1-3-sum(start)-v0,v0)
 for rest in possible():
  P=(p,)+rest
  if rest[0]%p==0 or rest[-1]==0:continue
  if p==3:
   if not 1<=abs(rest[-1]*xval(P,1))<=3**6//4**d:continue
   D=xval(P,2)*xval(P,-2,3)*(-1)**d
   lo,hi=(-2,3),(2,1)
  else:
   D=xval(P,1)*xval(P,-1)*(-1)**d
   if abs(rest[-1])**2*D*4**d>625:continue
   lo,hi=(-1,1),(1,1)
  if D<=0 or isqrt(D)**2!=D:continue
  if necessary_signs(P,lo,hi):
   if any(xval(P,t,b)==0 for b in (1,p) for t in range(-2*b,2*b+1)) and d>1:continue
   yield P
def unit_residue(P,m=3):
 # 计算负赋值根 x 对应的单位 px 模 p^m。p^(d-1)P(Z/p) 模 p 为 Z^(d-1)(Z+a1)。
 p=P[0]
 def f(z):return sum(t*z**(len(P)-1-i)*p**i for i,t in enumerate(P))//p
 z=(-P[1])%p
 for j in range(1,m):
  z,=[t for t in range(z,p**(j+1),p**j) if f(t)%p**(j+1)==0]
 return z

def run(p,d):
 if p==3 and d==1:
  triples=[t for t in combinations_with_replacement(range(-2,7),3) if sum(t)==6 and sum(x*x for x in t)==36 and all(x%3 for x in t)]
  assert triples==[(-2,4,4)]
  print("3,1 单位坐标",triples)
  return
 L=list(polys(p,d))
 print('p,d',p,d,'单坐标候选数',len(L))
 R=set()
 for P in combinations_with_replacement(L,3 if p==3 else 2):
  if p==3 and sum(x[1] for x in P)!=-2*d*p:continue
  if sum(x[1]**2-(2*p*x[2] if d>1 else 0) for x in P)!=(4 if p==3 else 1)*d*p*p:continue
  if p==3 and abs(prod(x[-1]*xval(x,1) for x in P))*4**d>3**6:continue
  if p==3:
   x,y,z=map(unit_residue,P)
   if (x+y+z-6)%27 or (x*y+y*z+z*x)%27:continue
  else:
   # 在五进情形，两坐标的符号与次序均可调整，使用次高项为负的代表。
   if any(Q[1]>0 for Q in P):continue
   x,y=map(unit_residue,P)
   if (x*x+y*y-25)%125:continue
  R.add(P)
 print('多项式组', sorted(R))
 assert len(R)==int((p,d) in {(3,2),(3,4),(5,1),(5,3)})
if __name__=='__main__':
 for p in (5,3):
  for d in range(1,5):run(p,d)
