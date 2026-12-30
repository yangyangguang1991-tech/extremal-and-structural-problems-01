"""Exact supplementary checks for A153 and A154, Python 3.11 or newer."""
from math import comb, gcd, isqrt
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Use assertions for this check.")


def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c


def images(j):
    H=[F(1)]
    for i in range(-j,j+1):
        H=mul(H,[-i,1])
    L=[i*a for i,a in enumerate(H) if i]
    # Multiplication by T in the quotient by H prime.
    def times_t(v):
        z=[F(0)]+v
        return [a-b*z[-1]/L[-1] for a,b in zip(z[:-1],L[:-1])]
    v=[F(0)]*(len(L)-1)
    for a in reversed(H):
        v=times_t(v)
        v[0]+=a
    return [v,times_t(v),times_t(times_t(v))]


for j,rows,c,result in [
        (2,[[0,16,0,-10],[8,0,-14,0],[0,8,0,-14]],F(7,5),[0,F(72,25),0,0]),
        (3,[[0,-216,0,196,0,-28],[-144,0,372,0,-84,0],
            [0,-144,0,372,0,-84]],F(3),[0,-72,0,F(216,7),0,0])]:
    a,b,d=images(j)
    assert [[z*(2*j+1) for z in r] for r in [a,b,d]]==rows
    assert [c*x-y for x,y in zip(a,d)]==result

primes=[p for p in range(7,10000) if all(p%i for i in range(2,isqrt(p)+1))]
main=more=extra=0
for p in primes:
    for d in range(1,(p-1)//5+1):
        n=p-1-d
        assert n>=4
        if 9*p<=11*n+13:
            main+=1
            more+=int(6*p>=7*n+9)
        else:
            y=11*d-2*p-2
            assert y>0
            extra+=int(6*y+12<d and d+2*y-12+y*y<2*p)
assert (main+extra,more,extra)==(1051758,223542,9145)
print('A153: six remainders and two signed identities verified.')
print('Main interval, main beyond the strict earlier interval, additional:',main,more,extra)

# Work in Q before reducing coefficients. Extract u^i w^j by two
# binomial expansions, independently of the truncated multiplication.
def contact(poly,t,i,j):
    H=t**3-t
    y=F(3*t*t-2,2*H)
    slope=F(-3*t**4+3*t*t-4,2*H*H)
    return sum((c*comb(a,x)*t**(a-x)*comb(b,j)*comb(b-j,i-x)
                *y**(b-j-i+x)*slope**(i-x)
                for (a,b),c in poly.items() if b>=j
                for x in range(max(0,i-b+j),min(i,a)+1)),F(0))


p1={(0,0):44100,(0,2):864,(1,1):-50280,(2,0):-25,(2,2):14112}
assert not any(contact(p1,t,i,0) for t in [-3,-2,2,3] for i in range(2))
a,b,c=[x-y for x,y in zip([0,50280**2,0],mul([4*864,4*14112],[44100,-25]))]
assert [a,b,c]==[-152409600,38808000,1411200]
assert b*b-4*a*c==2366382574080000
for num,allowed in [(abs(a*c),[2,3,5,7]),(b*b-4*a*c,[2,3,5,7,97])]:
    for r in allowed:
        while num%r==0:
            num//=r
    assert num==1
exceptions=[(p,d) for d in range(1,18) for p in primes
            if 11<=p<5*d and 7*p>=34*d-6 and d<=4*gcd(d,5*d+1-p)]
assert exceptions==[(19,4),(29,6),(43,9)]
rows={
 19:[1,3,8,3,4,17,12,16,10,16,11,4,4,6,9,10,18,1],
 29:[0,4,4,22,21,16,18,2,2,0,7,24,10,15,8,8,1,1],
 43:[35,3,1,11,31,25,20,6,3,2,19,34,9,36,26,32,20,1]}
terms=[(i,j) for i in range(7) for j in range(5) if (i+j)%2==0]
for (p,d),leading in zip(exceptions,[10,8,32]):
    poly=dict(zip(terms,rows[p],strict=True))
    assert poly[6,0]==leading
    checks=0
    for t in (-4,-3,-2,2,3,4):
        m={4:1,3:3,2:6}[abs(t)]
        for j in range((m+1)//2):
            for i in range(m-2*j):
                v=contact(poly,t,i,j)
                assert v.denominator%p and v.numerator%p==0
                checks+=1
    assert checks==34
    print('A154: prime',p,'degree',d,'contact conditions',checks,'leading coefficient',leading)
