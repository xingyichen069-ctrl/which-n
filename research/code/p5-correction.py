from fractions import Fraction as R
u=R(8,21);w=R(1,2);dwu=1
du=-R(26,7)*u
r=w**3*u; dr=3*w*w*u+w**3*du
t=w*u;dt=u+w*du
c=0;dc=u
e=0;de=u/w
s=t+u;ds=dt+du+de
m=(1-s)/2;dm=-ds/2
A=2*t+3*u;dA=2*dt+3*du+de
B=2*t;dB=2*dt
C=3*r+2*t;dC=3*dr+2*dt+4*dc
det=A*C-B*B;ddet=dA*C+A*dC-2*B*dB
num=C+B+A/4;dnum=dC+dB+dA/4
K=2*num/det-1/s-1/(4*m);dK=2*(dnum/det-num*ddet/det**2)+ds/s**2+dm/(4*m**2)
dlog=(ds/s+dm/m-dK/K)/2-ddet/det
print(' '.join(f'{x}={y}' for x,y in globals().copy().items() if not x.startswith('_') and x!='R'))
print('dlogPrefactor coefficient',dlog/8,'* 21^(2/3)',float(dlog/8)*21**(2/3))
assert (s,m,det,K)==(R(4,7),R(3,14),R(32,49),R(49,48))
assert dlog/8==R(59,336) and dlog/8+R(1,18)==R(233,1008)
from math import log,exp
for n,ratio in [(100,.93477),(251,.94031),(500,.94728),(1000,.95480),(2001,.96197),(4000,.96843)]:
    T=(21/n)**(1/3)
    print(n,ratio,exp(-3/14*T),exp(-3/14*T+dlog/8*T*T),n*(log(ratio)+3/14*T-dlog/8*T*T))
