"""Real trial integral. The only floating value is a search seed for an integer proof."""
from math import factorial
from fractions import Fraction as F
from functools import lru_cache
if not __debug__:
    raise RuntimeError("Assertions are required.")
A=10**15
pl=3141592653589793
pu=pl+1
def ceil(a,b):
    assert a>=0 and b>0
    return (a+b-1)//b

def arctan(q,n):
    return sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
assert F(pl,A)<16*arctan(5,14)-4*arctan(239,5)
assert 16*arctan(5,15)-4*arctan(239,4)<F(pu,A)

@lru_cache(None)
def upper(j,n,kind):
    assert 0<=2*j<=n and kind in (0,1)
    # Sinc or cosine at a nonnegative argument bounded by pi/2.
    t=pl*j//n
    return sum(-((-(-1)**k*A*t**(2*k))//(factorial(2*k+kind)*A**(2*k))) for k in range(11))

def power(x,p):
    a,b=p.numerator,p.denominator
    assert 0<=x<=2*A
    if a==b:
        return x
    rhs=(x**a*A**(max(0,b-a))+A**max(0,a-b)-1)//A**max(0,a-b)
    v=max(0,int((x/A)**(a/b)*A))
    while v**b<rhs:
        v+=1
    assert v**b>=rhs
    return v

def trial(m,p,n=32768,s=2048,N=64):
    # a=m/100. The first two intervals each contain a removable pole.
    assert 100<m<=150 and n%2==s%2==0 and 2*p>1
    total=0
    for j in range(2*n):
        k=j//n
        dist=max(0,abs(2*j+1-(2*k+1)*n)-1)//2
        sinc=upper(dist,n,1)
        if k==0:
            # On [0,1] the rational correction decreases from one.
            top=pu*sinc*n*9*(m*m*n*n-10000*j*j)
            bot=2*A*(2*j+n)*m*m*(9*n*n-4*j*j)
        else:
            r=max(abs(m*m*n*n-10000*x*x) for x in (j,j+1))
            top=9*pu*sinc*n*r
            bot=2*A*m*m*(4*j*j-n*n)*(2*j+3*n)
        total+=power(ceil(top,bot),p)
    out=F(total,n*A)
    # Above two both rational factors in the absolute value decrease.
    vals=[upper(min(j,s-j-1),s,0) for j in range(s)]
    total=0
    for j in range(2*s,N*s):
        top=9*vals[j%s]*s*s*(10000*j*j-m*m*s*s)
        bot=m*m*(4*j*j-s*s)*(4*j*j-9*s*s)
        total+=power(ceil(top,bot),p)
    out+=F(total,s*A)
    c=ceil(9*A*(10000*N*N-m*m),m*m*(4*N*N-1)*(4*N*N-9))
    # The envelope times x^2 is decreasing. Sum periods by a decreasing integral.
    mean=F(power(ceil(2*A*A,pl),min(p,F(1))),A)
    out+=F(power(c,p),A)*mean*(1+N/(2*p-1))
    ratio=F(114191,100000)*p*out
    x=ratio-1
    assert 0<x<1
    return x-x*x/2+x**3/3-x**4/4+x**5/5

# The same zero must be used at both endpoints of an interpolation.
samples=[(144,94,52200),(144,100,54500),(140,100,55500),(140,104,59100),(140,106,62000)]
if __name__=='__main__':
    for m,r,b in samples:
        v=trial(m,F(r,100))
        print('Zero and exponent in hundredths',m,r,'log upper in millionths',ceil(v.numerator*10**6,v.denominator))
        assert v<F(b,10**6)
    print('All trial integral bounds passed.')
