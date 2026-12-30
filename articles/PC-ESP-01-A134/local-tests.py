from fractions import Fraction as F
from itertools import combinations
from math import prod,comb
for n in range(2,31):
    def moment(a,b):
        # Integrate t^a by expanding it in powers of (1-t).
        return sum(F((-1)**i*comb(a,i),n+b+i+1) for i in range(a+1))
    q=(n+1)*(n+2)*(n+3)
    assert moment(0,2)*q==(n+1)*(n+2)
    assert moment(1,1)*q==n+1
    assert moment(2,0)*q==2
    assert moment(1,0)*(n+1)*(n+2)==1
cnt=0
for n in range(2,7):
    for cuts in combinations(range(15+n),n):
        a=(-1,)+cuts+(15+n,)
        v=[y-x-1 for x,y in zip(a,a[1:])]
        assert prod(min(v[:i+1]) for i in range(1,n+1))*(n+1)**n<=15**n
        cnt+=1
assert cnt==74596
print("moment tests",29,"prefixes",cnt)

def above(x,k):
    scale=1<<108
    lo,hi=0,scale
    while hi**k*x.denominator<x.numerator*scale**k:hi*=2
    while lo+1<hi:
        m=(lo+hi)//2
        if m**k*x.denominator<x.numerator*scale**k:lo=m
        else:hi=m
    return F(hi,scale)
def check(n,l):
    t=F(1,2**l)
    R=(1+t)/(1-t)
    s=4*(t+above(F(n,n-2)*t*t,2))
    if s>=1:return False
    d=(R-1)/(n+1)
    q=(n+1)*(n+2)
    a=10*q*(n+3)*d
    rem=3/R-2
    return rem>0 and rem**2>4**(n+2)*(8*d+2*a/q) and (rem/2+1/R)*(1-s)>1+a+above(2*6**n*d,n+1)
for n,E in enumerate([57,84,125,174,238,304,378,470,561,672],3):
    assert E%n==0 and check(n,E//n)
    better=next(l for l in range(2,E//n+1) if check(n,l))
    print("dimension",n,"original",E,"also sufficient",n*better)
