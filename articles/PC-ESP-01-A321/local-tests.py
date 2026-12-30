"""Exact finite models for the compact-operator calculation in the radial pair theorem."""
from fractions import Fraction as F
from math import comb, factorial

def rise(x, n):
    v = F(1)
    for i in range(n):
        v *= x+i
    return v

def inner(v, w, m):
    return sum(a*b*m[i][j] for i,a in enumerate(v) for j,b in enumerate(w))

def joint(p, s, n):
    # Expand (1-u-v+(1-s)uv)^(-p) via two univariate factors.
    return [[sum(comb(a,k)*comb(b,k)*factorial(k)*rise(p,k)*s**k*
                 rise(p+k,a-k)*rise(p+k,b-k) for k in range(min(a,b)+1))
             for b in range(n)] for a in range(n)]

def direct(p, s, a, b):
    # Direct multinomial expansion, with cancellations.
    return sum((-1)**k*comb(a,k)*comb(b,k)*factorial(k)*(1-s)**k*
               rise(p,a+b-k) for k in range(min(a,b)+1))

def orthogonal(m):
    basis = []
    for k in range(len(m)):
        v = [F(0)]*k + [F(1)]
        for w in basis:
            t = inner(v,w,m)/inner(w,w,m)
            for j,x in enumerate(w):
                v[j] -= t*x
        assert all(inner(v,w,m)==0 for w in basis)
        assert inner(v,v,m)>0
        basis.append(v)
    return basis

n=9
count=0
for d in [1,F(3,2),2,3,8,23,101]:
    p=F(d,2)
    m=[[rise(p,i+j) for j in range(n)] for i in range(n)]
    b=orthogonal(m)
    for s in (F(0),F(1,11),F(1,2),F(15,16),F(1)):
        a=joint(p,s,n)
        for i,u in enumerate(b):
            for j,v in enumerate(b):
                assert a[i][j]==direct(p,s,i,j)
                assert inner(u,v,a)==(s**i*inner(u,u,m) if i==j else 0)
                count+=1
print("Pairs of exact moments and spectral entries checked",count)
print("Degrees 0 through",n-1)
print("The endpoint tests are identities for the limiting moments.")
"""A two-parameter certificate of the endpoint-density polynomial signs."""
from fractions import Fraction as F
from math import comb

class Poly(dict):
    def __add__(x,y):
        if not isinstance(y,Poly):y=Poly({(0,0):F(y)})
        z=Poly(x)
        for k,a in y.items():z[k]=z.get(k,0)+a
        return z
    __radd__=__add__
    def __neg__(x):return x*(-1)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return y+(-x)
    def __mul__(x,y):
        if not isinstance(y,Poly):y=Poly({(0,0):F(y)})
        z=Poly()
        for (i,j),a in x.items():
            for (k,l),b in y.items():
                key=(i+k,j+l)
                z[key]=z.get(key,0)+a*b
        return z
    __rmul__=__mul__
    def __pow__(x,n):
        a=Poly({(0,0):F(1)})
        for i in range(n):a=a*x
        return a
def tests(band):
    r=Poly({(1,0):F(1)})
    t=Poly({(0,1):F(1)})
    f=[]
    for q in (F(7,10),F(1)):
        w=1-r*r*t
        v=r*(1-t)
        a=2*w*((1+q)*(1-2*r*r*t)-r*(1-q))
        b=7*w*(v-q*(1-r)*(1-r*t))
        c=Poly()
        # Odd coefficients of (1-rv)^4 (1+v)^3, divided by v.
        for i in range(5):
            for j in range(4):
                if (i+j)%2:
                    c+=q*comb(4,i)*comb(3,j)*(-r)**i*t**((i+j-1)//2)
        if band==0:f.extend([c,4*c+b])
        if band==1:f.append(4*a*c-b*b)
        if band==2:f.extend([2*a*v+b,a*v*v+b*v+c])
    return f

def bound(f,x,dx,y,dy):
    # Exact expansion in signed displacements from the midpoint.
    # Use the constant term minus the l1 norm of all other terms.
    nx=max(i for i,j in f)
    ny=max(j for i,j in f)
    def powers(n,m,h):
        return [[comb(i,l)*m**(i-l)*h**l for l in range(i+1)] for i in range(n+1)]
    u=powers(nx,x,dx)
    v=powers(ny,y,dy)
    out={}
    for (i,j),a in f.items():
        if not a:continue
        for k,b in enumerate(u[i]):
            for l,c in enumerate(v[j]):
                out[k,l]=out.get((k,l),0)+a*b*c
    return out.pop((0,0))-sum(map(abs,out.values()))

def region(i,left,right):
    polys=tests(i)
    stack=[(left,right,F(0),F(1),0)]
    excluded=passed=depth=0
    while stack:
        a,b,c,d,j=stack.pop()
        depth=max(j,depth)
        if 25*a*a*c>4:
            excluded+=1
            continue
        x,y=(a+b)/2,(c+d)/2
        if all(bound(f,x,x-a,y,y-c)>0 for f in polys):
            passed+=1
            continue
        assert j<40
        if j%2==0:stack.extend([(a,x,c,d,j+1),(x,b,c,d,j+1)])
        else:stack.extend([(a,b,c,y,j+1),(a,b,y,d,j+1)])
    print("Band",i+1,"positive",passed,"excluded",excluded,"depth",depth)
for i,(a,b) in enumerate([(0,4),(4,11),(11,20)]):
    region(i,F(a,20),F(b,20))

# A second check of the two differential equation coefficients.
def reduced(a,p,x):
    D=1-a*a
    # z'/z and its logarithmic derivative.
    j=-1/(a*D)
    c=1/a-2*a/D
    L=x/a**2+p/D-1/(2*a)
    L1=-2*x/a**3+2*p*a/D**2+1/(2*a**2)
    d=p-x
    M=a*a*D
    n=M*(c-2*L)
    t=M*(L1+c*L-L*L+(x*x*D/a**2+p**2)*j*j)
    assert n==2*a-4*a**3-2*x-2*d*a**2
    assert t==d*d+2*d*a+(5*a*a-1)/4
for i in range(1,14):
    for j in range(1,4):
        for k in range(1,4):reduced(F(i,14),F(j,2),F(k,7))
print("Transformed Bessel identities at 117 rational triples")


from functools import lru_cache
from itertools import product

def check(z,s):
    # Derivatives of G expressed in the three formal symbols G_x, G_y, g.
    x,y=z,-z
    D=1-s*s
    @lru_cache(None)
    def moment(i,j):
        if i<0 or j<0:return 0
        if not i and not j:return 1
        if i:
            return ((s*y-x)*moment(i-1,j)-(i-1)*moment(i-2,j)+s*j*moment(i-1,j-1))/D
        return ((s*x-y)*moment(i,j-1)-(j-1)*moment(i,j-2))/D
    @lru_cache(None)
    def der(i,j):
        if min(i,j)<0 or i+j==0:return (0,0,0)
        if i*j:return (0,0,moment(i-1,j-1))
        if i==1:return (1,0,0)
        if j==1:return (0,1,0)
        if i>1:
            a,b,c=der(i-1,0),der(i-2,0),der(i-1,1)
            t,l=x,i
        else:
            a,b,c=der(0,j-1),der(0,j-2),der(1,j-1)
            t,l=y,j
        return tuple(-t*u-(l-2)*v-s*w for u,v,w in zip(a,b,c))
    # Rounding-free evaluation of 2B + 4(A-P3)^2 + 18P4 with coefficients frozen.
    ap=[(1,0,x*x-1),(0,1,y*y-1),(3,0,-1),(0,3,-1),(1,2,-3*s),(2,1,-3*s)]
    terms=[(1,0,2*x*(x*x-7)),(0,1,2*y*(y*y-7)),
           (4,0,18),(0,4,18),(3,1,72*s),(1,3,72*s),(2,2,18*(4*s+2*s*s))]
    terms.extend((i+a,j+b,4*u*v) for (i,j,u),(a,b,v) in product(ap,repeat=2))
    b=[sum(t*der(i,j)[k] for i,j,t in terms) for k in range(3)]
    assert b[:2]==[0,0]
    assert b[2]*(1+s)**2==-4*s*(1-s)*(5-s+(1+s)*x*x)
    # One-dimensional coefficient after composing the moving upper quantile.
    h=[1,x]
    for n in range(1,5):h.append(x*h[-1]-n*h[-2])
    a=2*h[2]/3
    assert x*a*a/2-2*a*h[3]/3+h[3]+2*h[5]/9==(x**3-7*x)/9

for i in range(-6,7):
    for j in range(25):
        check(F(i,3),F(j,25))
print("Exact grid 13 by 25")
print("Threshold, marginal derivatives and mixed coefficient verified")

"""Independent enclosures using python-flint 0.9.0 and integer mass deficits."""
from flint import arb, ctx
from fractions import Fraction as Rat
from functools import lru_cache
from math import factorial
ctx.prec = 240
Y = 10**36

def scale(q):
    return arb(q.numerator)/q.denominator

@lru_cache(None)
def middle(p):
    x = arb(p)-arb(1)/3
    half = arb(1)/2
    for _ in range(8):
        x = (x+(x.gamma_upper(p,regularized=True)-half)/
             ((-x).exp()*x**(p-1)/arb(p).gamma())).mid()
    e = arb('1e-46')
    assert (x-e).gamma_upper(p,regularized=True)>half
    assert (x+e).gamma_upper(p,regularized=True)<half
    return x+arb(0,e)

def signs(p,y,nmax):
    # The Poisson recurrence is evaluated in ball arithmetic from the zero count.
    a = (-y).exp()
    cdf = arb(0)
    result = []
    for k in range(1,p+nmax+1):
        cdf += a
        if k>=p:
            t = (2*cdf-1)*Y
            v = min(Y,max(-Y,int(t.mid().floor().unique_fmpz())))
            assert abs(t-v)<2
            result.append(v)
        a = a*y/k
    return result

def check_chain(d,r,t,gain):
    p = d//2
    a,b = r/(1-r), t/(1-t)
    u = a/(a+b)
    i,j = u.numerator,u.denominator
    rate = 1+scale(a+b)
    med = middle(p)
    w = rate**(-p)
    weights = []
    mass = 0
    for n in range(10000):
        k = max(0,int((w*Y).mid().floor().unique_fmpz())-1)
        assert w*Y>=k
        weights.append(k)
        mass += k
        if Y-mass<10**10:
            break
        w *= (p+n)*(rate-1)/((n+1)*rate)
    else:
        raise AssertionError("Insufficient count range")
    left = signs(p,med/(1-scale(r)),n)
    right = left if r==t else signs(p,med/(1-scale(t)),n)
    center = signs(p,med*rate,n)
    # Direct conditional product for the joint gain. No pair subtraction.
    m = Y if gain else 0
    left = [v+m for v in left]
    right = [v+m for v in right]
    law = [Y]
    total = covered = 0
    for n,w in enumerate(weights):
        if w:
            accum = sum(q*left[k]*right[n-k] for k,q in enumerate(law) if q)
            total += w*(center[n]+m)*accum
            covered += w*sum(law)
        law = [((j-i)*v+i*u)//j for v,u in zip(law+[0],[0]+law)]
    # Every retained weight is rounded down. The missing mass absorbs both tails
    # and all binomial truncations. A product of three signed factors has error
    # at most 6/Y on the unit cube by telescoping.
    error = 1-arb(covered)/Y**2 + arb(6)/Y
    assert error>0 and error<arb('1e-24')
    joint = arb(total)/(Y**5*(8 if gain else 4))+arb(0,error)
    pi = arb.pi()
    R,T = scale(r),scale(t)
    if gain:
        assert abs(25*pi/(9*R**2)-d)<1 and R.is_finite() and r==t
        value = joint-arb(1)/8-(2*R.asin()+(R*T).asin())/(4*pi)
        return value*10**15, 10**11*pi**2*value/R**3
    main = 8/(3*arb(2*d).sqrt()*(2*pi)**arb('1.5'))*R*T/(1+R*T)
    main *= ((1-R)*(1-T)/((1+R)*(1+T))).sqrt()
    return joint*10**13,joint*10**9/main

for row in [["1/4","140","87654639586","5536746346"],
            ["1/8","558","15659664308","7913200219"],
            ["1/16","2234","2238168416","9047997176"],
            ["1/32","8936","295467085","9555618180"],
            ["1/64","35744","37827389","9786919999"]]:
    s,d,l,m0 = row
    a1,a2 = check_chain(int(d),Rat(s),Rat(s),True)
    assert int(l)<a1<int(l)+1 and int(m0)<a2<int(m0)+1,(a1,a2)
    print('Verified',*row)
