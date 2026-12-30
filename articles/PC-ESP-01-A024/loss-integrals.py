"""Recompute the real bounds using a staggered mesh and interpolation in L^r."""
from fractions import Fraction as Q
from math import prod, factorial
from pathlib import Path
from ast import literal_eval
from functools import lru_cache

unit = 10**14
low = Q(31415926535,10**10)
high = low+Q(1,10**10)
N = 144
B = 192
D = 2*B

def test(v):
    if not v:
        raise ArithmeticError("directed comparison failed")

def atan(q,n):
    return sum(Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))

test(low < 16*atan(5,10)-4*atan(239,5))
test(high > 16*atan(5,11)-4*atan(239,4))

def ceil(a,b):
    return (a+b-1)//b

def root(y,p,q):
    # Bound unit*(y/unit)^(p/q) by finding an integer upper endpoint.
    if y==0:
        return 0
    u=max(1,int(unit*(y/unit)**(p/q)))
    right=y**p
    if p>=q:
        left=unit**(p-q)
    else:
        left=1
        right*=unit**(q-p)
    while u**q*left<right:
        u+=1
    return u

@lru_cache(None)
def waves(c):
    values=[]
    for j in range(B):
        k=(2*j+1+c*B)%D
        k=min(k,D-k)
        z=high*k/D
        test(z<low/2)
        s=sum((-1)**i*z**(2*i+1)/factorial(2*i+1) for i in range(13))
        values.append(ceil(s.numerator*unit,s.denominator))
    return values

def estimate(power,roots,c):
    r=Q(power)
    p,q=r.numerator,r.denominator
    wave=waves(c)
    ys=list(map(Q,roots))
    poles=[Q(2*j+c,2) for j in range(1,len(ys)+1)]
    test(all(j<y<N for j,y in enumerate(ys,1)))
    factors=[(y.numerator**2*D**2, y.denominator**2, v.numerator**2*D**2, v.denominator**2)
             for y,v in zip(ys,poles)]
    mult=prod((v/y)**2 for y,v in zip(ys,poles))
    def value(j):
        u=2*j+1
        sq=u*u
        top=wave[j%B]*mult.numerator
        bot=mult.denominator
        if c:
            top*=D**2
            bot*=abs(D**2-4*sq)
        else:
            top*=D*low.denominator
            bot*=u*low.numerator
        for a,b,f,g in factors:
            top*=abs(a-b*sq)*g
            bot*=abs(f-g*sq)*b
        return root(ceil(top,bot),p,q)

    integral=Q(2*sum(value(j) for j in range(N*B))+value(N*B),2*B*unit)
    if c:
        test(all(y<v for y,v in zip(ys,poles)))
        ev=prod(((N/y)**2-1)/((N/v)**2-1) for y,v in zip(ys,poles))/(4*N*N-1)
        alpha=2*r
        mean=Q(1)
    else:
        ev=mult/(low*N)
        alpha=r
        mean=Q(root(unit//2,p,2*q),unit)
    tail=Q(root(ceil(ev.numerator*unit,ev.denominator),p,q),unit)*mean*(1+N/(alpha-1))
    return (integral+tail)/(1-high**2/(8*B**2))**2

def endpoint(half,roots):
    # The power at two is exact by orthogonality of integer translates of sinc.
    xs=list(map(Q,roots))
    full=Q(1)
    for k in range(1,len(xs)+1):
        coeff=Q(1,2)*prod(1-(Q(k)/v)**2 for v in xs)
        coeff/=prod(1-Q(k*k,j*j) for j in range(1,len(xs)+1) if j!=k)
        full+=2*coeff**2
    a=ceil(2*half.numerator*unit,half.denominator)
    b=ceil(full.numerator*unit,full.denominator)
    return Q(root(a,37,40)*root(b,3,40),2*unit**2)

if __name__=="__main__":
    home=Path(__file__).resolve().parent
    table=(home/'loss.txt').read_text('ascii').splitlines()[:-1]
    upper={int(r.split()[1]):int(r.split()[3]) for r in table}
    src=(home/'loss-trials.py').read_text('ascii')
    data=literal_eval(src.split('trials = ',1)[1].split('def integral',1)[0].strip())
    data.insert(0,['1.10',['1.367','2.383','3.398','4.399','5.406','6.414'],1])
    def verify(r,cost):
        index=int(r*1000)
        test(r*1000==index)
        gap=upper.pop(index)-(ceil(cost.numerator*10**9,cost.denominator))
        print(index,ceil(cost.numerator*10**9,cost.denominator),gap,flush=True)
        test(gap>0)
    for p,roots,c in data:
        y=estimate(p,roots,c)
        verify(Q(p),Q(p)*y)
        if Q(p)==Q('1.96'):
            test(c==0)
            verify(Q('1.963'),Q('1.963')*endpoint(y,roots))
    test(not upper)
