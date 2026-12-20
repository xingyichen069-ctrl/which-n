from fractions import Fraction as R
from math import exp, sqrt, log, pi, lgamma
N=24
class Series:
    def __init__(self,values):
        a=list(values) if isinstance(values,(tuple,list)) else [values]
        self.v=[R(x) for x in a[:N+1]]+[R(0)]*(N+1-len(a))
    def __add__(self,b):
        if not isinstance(b,Series): b=Series(b)
        return Series([x+y for x,y in zip(self.v,b.v)])
    __radd__=__add__
    def __neg__(self): return Series([-x for x in self.v])
    def __sub__(self,b): return -(-self+b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        if not isinstance(b,Series): b=Series(b)
        z=[R(0)]*(N+1)
        for j,x in enumerate(self.v):
            if x:
                for k,y in enumerate(b.v[:N+1-j]):
                    if y: z[j+k]+=x*y
        return Series(z)
    __rmul__=__mul__
    def __pow__(self,b):
        if type(b)==int and b>=0:
            z=Series(1)
            for i in range(b): z=z*self
            return z
        assert self.v[0]==1
        z=[R(1)]
        for i in range(1,N+1):
            z.append(sum( ((1+b)*k-i)*self.v[k]*z[i-k] for k in range(1,i+1))/i)
        return Series(z)
    def __repr__(self):
        return ' '.join(f'{j}:{x}' for j,x in enumerate(self.v) if x)
t=Series([0,1])
q=Series(1);s=Series(0)
for it in range(8):
    w=t**8*(q+t**3)*q**R(2,3)*(1-s)**R(-1,3)
    s=w*(q+t**3)
    q=(1-3*t**6*q**2-t**9*q-w*(4*q+t**3))**R(1,4)
b=R(1,2)*t**6*q**2
c=w*q
d=R(1,3)*t**9*q
e=w*t**3
L=R(1,6)-b-R(2,3)*c-R(3,2)*d-R(7,6)*e
ng={j-12:-v*12/j for j,v in enumerate(L.v) if j and v}
assert [ng[k] for k in [0,2,3,4,5,6,7]] == [R(-3,4),-1,R(-1,2),R(-7,6),R(-19,6),R(7,24),R(-8,3)]
assert ng[6]+R(3,2)==R(43,24)
print('q',q,'s',s,'\nb',b,'\nc',c,'\nd',d,'\ne',e,'\nL',L)
print('ng',' '.join(f'{j}:{x}' for j,x in ng.items()))
for n,R0 in [(100,.34174),(251,.40897),(500,.46935),(1000,.52574),(2001,.57914),(4000,.62948),(10**5,None),(10**6,None)]:
    t=n**(-1/12)
    q=1;s=0
    for it in range(20):
        w=t**8*(q+t**3)*q**(2/3)*(1-s)**(-1/3)
        s=w*(q+t**3)
        q=(1-3*t**6*q**2-t**9*q-w*(4*q+t**3))**.25
    y=q/t**3; f=s*n; m=(n-f)/3; Q=y/3+y*y/2+y**4/12
    B=f*(log(f)-1)+m*(log(3*m)-1)+2*(Q+f-f*log(f/(1+y))-m*log(y))
    E=n*(log(n)-1)/6+n**.5+n**(1/3)+2*n**.25/3+2*n**(1/12)-.75
    a=y/(1+y);V=y/3+2*y**2+4*y**4/3+f*a*(1-a)
    lam=1/f-1/(9*m)+2*(a+1/3)**2/V
    exactSaddle=exp(B-E)*sqrt(96*pi*n)*sqrt(m)/(3*sqrt(2*pi*f*lam)*V)
    approx=[exp(sum(float(z)*t**k for k,z in ng.items() if 0<k<=j)+(1.5*t**6 if j>=6 else 0)) for j in [2,3,4,5,6,7]]
    print(n,'observed',R0 if R0 is not None else 'not measured','exact sd',round(exactSaddle,8),'series',[round(r,8) for r in approx], 'F',f)
