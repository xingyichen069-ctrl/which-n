"""Independent large-n test for S3 *_{C2} S3, natural logarithms.
Python 3.10+, standard library.  No input; floating point, not interval arithmetic.
The Cauchy bounds control truncation, not machine roundoff.
"""
from math import exp,log,lgamma,sqrt,fsum,ceil,pi
from fractions import Fraction
from math import factorial

def lse(vals):
    top=max(vals)
    return top+log(fsum(exp(v-top) for v in vals))

def ratio(n):
    # e^{y/2+y^3/6} = sum C_j y^j.  Positive coefficient recurrence.
    # Scale by z^j to keep the recurrence well-conditioned near n/2.
    logz=log(n)/3; z=exp(logz); L2=log(2)
    cap=ceil(4*sqrt(n)); cap += (cap-n)%2; cap=n if n<=100 else min(cap,n)
    logfac=[lgamma(i+1) for i in range(cap+2)]
    C=[0.0]
    for j in range(1,n//2+1):
        a=C[-1]+logz
        if j>=3:
            b=C[-3]+3*logz
            a=max(a,b)+log(1+exp(-abs(a-b)))
        C.append(a-log(2*j))
    def stabilizer(f):
        t=(n-f)//2
        return lgamma(f+1)+t*L2+lgamma(t+1)
    logs=[[],[],[]]
    for f in range(n%2,cap+1,2):
        t=(n-f)//2
        # k is the number of 3-point S3 orbits; f-k is the number of fixed points.
        c=lse([C[t-k]+(k-t)*logz-logfac[k]-logfac[f-k] for k in range(min(t,f)+1)])
        a=stabilizer(f)
        for row,val in zip(logs,(2*c+a,c,-a)): row.append(val)
    hg,hs,hc=map(lse,logs)
    if cap<n:
        # For f>cap: U_f majorizes c_f by positivity at z, V_f=|Aut|*U_f^2.
        # U and 1/|Aut| decrease; V's first ratio is <1 and its denominator
        # (f+1)(f+2)(n-f) is log-concave, so the maximum is at an endpoint.
        def U(f):return z/2+n/6+f*log(1+z)-(n-f)/2*logz-lgamma(f+1)
        def V(f):return stabilizer(f)+2*U(f)
        assert (1+z)**4*z**2 < (cap+1)*(cap+2)*(n-cap)
        tail=(log(n+1)+max(max(V(cap),V(n))-hg,U(cap)-hs,-stabilizer(cap)-hc))/log(10)
    else:tail=float('-inf')
    main=(n*log(n)-n)/6+sqrt(n)+n**(1/3)+2*n**(1/6)-1.25-log(36*pi*n)/2
    return exp(hg+hc-2*hs),hg-main,tail

def exact(n):
    """Exact small n via all four S3 orbit multiplicities; no recurrence."""
    c={}
    for d in range(n//6+1):
        for b in range((n-6*d)//3+1):
            for j in range((n-6*d-3*b)//2+1):
                a=n-6*d-3*b-2*j
                f=a+b
                c[f]=c.get(f,0)+Fraction(1,factorial(a)*factorial(b)*2**j*factorial(j)*6**d*factorial(d))
    def aut(f):
        t=(n-f)//2
        return factorial(f)*2**t*factorial(t)
    return sum(v*v*aut(f) for f,v in c.items())*sum(Fraction(1,aut(f)) for f in c)/sum(c.values())**2

if __name__=='__main__':
    for n in range(1,41):
        assert abs(float(exact(n))-ratio(n)[0])<1e-10
    print('Exact four-orbit check n=1,...,40 passed.')
    print('n  H_G H_C2/H_S3^2   log(H_G/main)  log10(tail/partial) upper estimate')
    for n in (100,1000,10000,20000,40000,100000,250000,1000000,4000000):
        r,err,tail=ratio(n)
        print(f'{n:8d} {r:.8f} {err:+.8f} {tail:.1f}', flush=True)
