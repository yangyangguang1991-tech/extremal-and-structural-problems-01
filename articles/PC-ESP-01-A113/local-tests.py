from math import isqrt,comb
from fractions import Fraction as F
# At fixed observed count j expand (a+bz)^(n-j) (c+dz)^j
# via its logarithmic derivative, independently for each row.
def check(n,e):
    if not e:return "2.000000"
    a,b,c,d=100-e,2*e,e,2*(100-e)
    S=1<<88
    total=(300)**n
    lo=hi=mass=0
    for j in range(n+1):
        now=comb(n,j)*a**(n-j)*c**j
        prev=0
        mass+=now
        for k in range(n):
            T=(b*c*(n-j-k)+a*d*(j-k))*now+b*d*(n-k+1)*prev
            nxt,r=divmod(T,a*c*(k+1))
            assert r==0 and nxt>0
            root=isqrt(now*nxt*S*S)
            lo+=root
            hi+=root+1
            prev,now=now,nxt
            mass+=now
        assert now==comb(n,j)*b**(n-j)*d**j
    assert mass==total
    lower=2-2*F(hi,total*S)
    upper=2-2*F(lo,total*S)
    x,y=F(a*b,300*(a+b)),F(c*d,300*(c+d))
    assert 1/(4*n*(x+y)+1)<=lower<=upper<=1/((n+1)*y)
    def rd(v):return (10**6*v+F(1,2))//1
    assert rd(lower)==rd(upper)
    return "%d.%06d"%divmod(rd(lower),10**6)
for n in (1,8,32,128,256):print(n,*(check(n,e) for e in (0,1,10,50)))
