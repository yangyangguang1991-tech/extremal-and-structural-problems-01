"""One half unit of height. Python 3.10 or later. No external dependencies."""
from fractions import Fraction as F
from math import factorial, prod, comb
from functools import lru_cache

# Units for an upper bound on each power. All comparisons determining
# correctness use integers. Floating point only guesses an integer.
scale = 10**13
pi0 = F(314159265358979,10**14)
pi1 = pi0+F(1,10**14)

def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n+1))
assert pi0 < 16*atan(5,13)-4*atan(239,4)
assert 16*atan(5,14)-4*atan(239,5) < pi1

def upper_power(a,b,c,d):
    if a==0:return 0
    assert a>0 and b>0
    v=max(1,int(scale*(a/b)**(c/d))+1)
    u,den = a**c * scale**d,b**c
    while v**d * den < u:
        v += 1
    return v

@lru_cache(None)
def trig(j,m,cosine):
    if cosine:j+=m//2
    j%=m
    j=min(j,m-j)
    if not j:return 0
    if 2*j==m:return scale
    assert pi1*j/m<pi0/2
    z=pi1*j/m
    t=sum((-1)**k*z**(2*k+1)/factorial(2*k+1) for k in range(11))
    return -(-t.numerator*scale//t.denominator)

def coefficients(roots,cosine):
    # Partial fractions in x^2. Express the function as a linear
    # combination of translates of sin(pi*x)/(pi*x).
    if not cosine:
        coeffs={F(0):F(1)}
        for k in range(1,len(roots)+1):
            x=F(k)
            a=F((-1)**(k+1),2)*prod(1-(x/b)**2 for b in roots)
            a/=prod(1-(x/j)**2 for j in range(1,len(roots)+1) if j!=k)
            coeffs[x]=abs(a)
        return coeffs
    coeffs={}
    ps=[F(2*j+1,2) for j in range(len(roots)+1)]
    for x in ps:
        a=pi1*x/2*prod(1-(x/b)**2 for b in roots)
        a/=prod(1-(x/z)**2 for z in ps if x!=z)
        coeffs[x]=abs(a)
    return coeffs

def integral(r,bs,cosine=False):
    roots=tuple(map(F,bs))
    coeffs=coefficients(roots,cosine)
    mass=sum((1 if x==0 else 2)*c for x,c in coeffs.items())
    assert mass<=2
    # Use a uniform lower bound -2*pi^2*mass^2/3 on the second
    # derivative of the absolute power. The sinc-only case uses mass one.
    N=128
    m=1024 if roots else 2048
    u,v=r.numerator,r.denominator
    def endpoint(j):
        if not j:return scale
        if j<=(len(roots)+1)*m:
            val=coeffs.get(F(j,m))
            if val is not None:return upper_power(val.numerator,val.denominator,u,v)
        a=trig(j%m,m,cosine)
        if not a:return 0
        b=scale
        if cosine:
            a*=m*m
            b*=abs(m*m-4*j*j)
        else:
            a*=m*pi0.denominator
            b*=j*pi0.numerator
        for i,t in enumerate(roots,1):
            p=2*i+1 if cosine else 2*i
            a*=abs((t.numerator*m)**2-(t.denominator*j)**2)*p*p
            b*=t.numerator**2*abs((p*m)**2-4*j*j)
        return upper_power(a,b,u,v)
    trapezoids=F(endpoint(0)+2*sum(endpoint(j) for j in range(1,N*m))+endpoint(N*m),2*m*scale)
    error=2*pi1**2*mass**2*N/(3*12*m*m)
    if cosine:
        assert all(F(i)<b<F(2*i+1,2) for i,b in enumerate(roots,1))
        # On x>=N bound x^2 times the rational factor by its value at N.
        a=F(N*N,4*N*N-1)*prod((F(N*N)/b**2-1)/(F(4*N*N,(2*i+1)**2)-1) for i,b in enumerate(roots,1))
        envelope,decay,average = a/N**2,2,F(1)
    else:
        assert all(i<b<N for i,b in enumerate(roots,1))
        envelope=prod((i/b)**2 for i,b in enumerate(roots,1))/(pi0*N)
        decay=1
        # Convexity in the exponent bounds the mean by a chord.
        average=(2-r)*2/pi0+(r-1)/2
    tail=F(upper_power(envelope.numerator,envelope.denominator,u,v),scale)*average*(1+N/(r*decay-1))
    return trapezoids+error+tail

def ceil9(x):
    return -(-x.numerator*10**9//x.denominator)

def verify():
    bounds=[
        ("1.06","1.30","1.30",("1.255","2.285","3.310"),True),
        ("1.30","1.60","1.60",("1.10","2.11","3.115","4.12"),False),
        ("1.60","1.80","1.80",("1.045",),False),
        ("1.80","1.93","1.92",(),False),
        ("1.93","1.963","1.96",(),False)]
    for left,right,r,roots,cosine in bounds:
        l,h,r=map(F,(left,right,r))
        value=integral(r,roots,cosine)
        if r==h:
            ratio=h*value
        else:
            assert not roots and not cosine
            # Interpolate the full integral with the exact integral at two.
            power=(2-h)/(2-r)
            # First round the input up to keep integer powers manageable.
            a=ceil9(2*value)
            ratio=h*F(upper_power(a,10**9,power.numerator,power.denominator),2*scale)
        w=pi0*l
        rhs=1-1/sum(w**j/factorial(j) for j in range(36))
        assert ratio<rhs
        print(left,right,"upper",ceil9(ratio),"lower",rhs*10**9//1,"gap",(rhs-ratio)*10**9//1,flush=True)

if __name__=="__main__":
    verify()
