"""Directed decimal checks of shifted joint Hellinger distances."""
from math import comb, isqrt
from fractions import Fraction as F
def certify(n,a,m):
    b=m-a
    scale=10**16
    den=(3*m)**n
    row=[comb(n,i)*b**(n-i)*(2*a)**i for i in range(n+1)]
    mass=low=high=0
    for j in range(n+1):
        mult=comb(n,j)
        mass+=mult*sum(row)
        for x,y in zip(row,row[1:]):
            z=x*y*scale**2
            t=isqrt(z)
            low+=mult*t
            high+=mult*(t+(t*t<z))
        if j<n:
            # Cancel one factor b+2az, then multiply by a+2bz.
            v=0
            for i in range(n+1):
                w,r=divmod(row[i]-2*a*v,b)
                assert r==0 and w>=0
                row[i]=a*w+2*b*v
                v=w
            assert v==0
    assert mass==den
    l,r=2-2*F(high,scale*den),2-2*F(low,scale*den)
    if a==0:
        assert l==r==2
    else:
        s=F(2*b+a,3*m)
        p,q=F(2*b,a+2*b),F(2*a,b+2*a)
        v=s*p*(1-p)+(1-s)*q*(1-q)
        assert l>=1/(4*n*v+1)
        assert r<=1/((n+1)*s*p*(1-p))
    s1=(l*10**6+F(1,2))//1
    assert s1==(r*10**6+F(1,2))//1
    return f"{s1//10**6}.{s1%10**6:06d}"
for n in [1,8,32,128,256]:
    print(n,*(certify(n,a,100) for a in [0,1,10,50]))
