"""Check the printed real costs against an adaptive tiling. Python 3.10+."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
from functools import lru_cache

S = 10**27

def check(t):
    if not t:
        raise ValueError("invalid comparison")

def down(a):
    return F(a*S//1,S)

@lru_cache(None)
def lower_log(x):
    check(1 < x < 6)
    v=(x-1)/(x+1)
    return 2*sum(v**j/j for j in range(1,52,2))

def lower_exp(x):
    check(-8 < x < 0)
    # 1+z <= exp(z) applies to the negative increment too.
    k=36
    t=((1+x/2**k)*S)//1
    for _ in range(k):
        t=t*t//S
    return F(t,S)

def estimate(a,b,l,r):
    v,w=2/b-1,2/a-1
    m=min(v*(1-v),w*(1-w))
    u=F(21,50)*m
    z=1+u+u*u/2
    # Combine all exponentials into one before rounding.
    L=-2*r+2*v*lower_log(2*l)
    A=down(z*z*(1+m/(2*r+2-v))**2*lower_exp(L))
    check(0<A<1)
    root=F(1+isqrt(((1-A)*S*S)//1),S)
    s=(1-root)/(1+root)
    # One tangent power bound and one binomial bound.
    H=1+a*s+a*(a-1)*s*s/(2*(1+s))
    x=(a-1)*A
    G=1+(a/2)*x-a*(2-a)*x*x/8
    # exp(pt) from below by repeated squaring.
    T=((1+a*l/2**36)*S)//1
    for _ in range(36):
        T=T*T//S
    return down((1-F(S,T))*max(H,G))

def tile(a,b,l,r,c,depth=0):
    target=estimate(a,b,l,r)
    if target>c:
        return 1,depth,target-c
    check(depth<30)
    if 2*(b-a)>r-l:
        mid=(a+b)/2
        left=tile(a,mid,l,r,c,depth+1)
        right=tile(mid,b,l,r,c,depth+1)
    else:
        mid=(l+r)/2
        left=tile(a,b,l,mid,c,depth+1)
        right=tile(a,b,mid,r,c,depth+1)
    return left[0]+right[0],max(left[1],right[1]),min(left[2],right[2])

if __name__=='__main__':
    check(8*lower_log(F(2))+lower_log(F(257,256))
          -sum(F(1,k) for k in range(2,258))>F(21,50))
    table=Path(__file__).with_name('loss.txt').read_text('ascii').splitlines()
    a=F('1.06')
    total=0
    for row in table[:-1]:
        i,j,v=map(int,row.split()[:3])
        b=F(j,1000)
        check(a==F(i,1000) and a<b)
        count,depth,gap=tile(a,b,F(18849,10000),F(88,35),F(v,10**9))
        print(i,j,count,depth,(gap*10**12)//1,flush=True)
        a=b
        total+=count
    check(a==F('1.963') and len(table)==31)
    print("Verified leaves",total)
