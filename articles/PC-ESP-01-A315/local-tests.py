"""Independent high-precision cross-check. Run next to paper.md with Python 3.10+.
The enclosure certificate remains the integer program in code/.
"""
from decimal import Decimal as D, getcontext
from functools import lru_cache
from math import factorial
from pathlib import Path
import re
getcontext().prec=66
if not __debug__:raise RuntimeError("Enable assertions.")
one=D(1)
def arctan(x):
    return sum((-one)**k*x**(2*k+1)/(2*k+1)for k in range(80))
pi=16*arctan(one/5)-4*arctan(one/239)
@lru_cache(None)
def gaussian(z,s):
    # Integrate the marginal by the entire even-power expansion.
    a=one/2-sum((-one)**k*z**(2*k+1)/(2**k*factorial(k)*(2*k+1))for k in range(65))/(2*pi).sqrt()
    # Orthogonal Hermite expansion for a pair of threshold indicators.
    g=a*(1-a)
    prev,now=0,one
    power=s*(-z*z).exp()/(2*pi)
    for n in range(1,601):
        g+=power*now*now
        prev,now=now,z*now-(n-1)*prev
        power*=-s/(n+1)
    assert s**601/4<D('1e-55')
    phi=(-(z*z)/(1-s)).exp()/(2*pi*(1-s*s).sqrt())
    return a,g,s*(1-s)*(5-s+(1+s)*z*z)*phi/(9*(1+s)**2)
def start(p,t):
    total=term=(-t).exp()
    for j in range(1,p):
        term*=t/j
        total+=term
    return term,total
@lru_cache(None)
def threshold(p,a):
    lo,hi=D(0),D(2*p+12)
    assert start(p,hi)[1]<a
    for j in range(113):
        x=(lo+hi)/2
        if start(p,x)[1]<a:hi=x
        else:lo=x
    return (lo+hi)/2
def joint(p,s,a):
    # Direct probabilities from zero, without a mode or renormalization.
    t=threshold(p,a)/(1-s)
    u=threshold(p,1-a)/(1-s)
    tx,A=start(p,t)
    uy,B=start(p,u)
    P=(1-s)**p
    cumulative=out=D(0)
    for j in range(100000):
        out+=P*A*B
        cumulative+=P
        r=s*(p+j)/(1+j)
        if r<1 and P*r/(1-r)<D('1e-49'):
            assert abs(cumulative-1)<D('1e-48')
            return out
        tx*=t/(p+j)
        uy*=u/(p+j)
        A+=tx
        B+=uy
        P*=r
    raise ArithmeticError('truncation')
path=Path(__file__).with_name('paper.md')
src=path.read_text('utf-8-sig')
z=D(0)
checked=0
minimum=1
for line in src.splitlines():
    if 'hence $z=1/2$' in line:z=one/2
    if 'hence $z=1$' in line:z=one
    row=re.match(r'^\s*(\d+)&(\d+)/(\d+)&(\d+)&(\d+)',line)
    if not row:continue
    d,h,b,L,M=map(int,row.groups())
    s=D(h)/b
    a,g,c=gaussian(z,s)
    prob=joint(d//2,s,a)
    ratio=d*(g-prob)/c
    assert min(prob,g-prob,ratio)>0
    for delta in (prob*10**13-L,ratio*10**9-M):
        assert D('1e-15')<delta<1-D('1e-15'),(d,s,z,delta)
        minimum=min(minimum,delta,1-delta)
    checked+=1
    print('%4d'%d,z,str(h)+'/'+str(b),int(prob*10**13),int(ratio*10**9))
assert checked==30
print('Matched rows',checked,'least distance to a printed endpoint in table units',format(minimum,'.7g'))
