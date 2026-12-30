"""Construct split pairs at a fixed difference and verify coefficient congruences."""
from math import factorial,gcd,prod

def v(a,p):
    if not a:
        raise ArithmeticError("valuation at zero")
    n=0
    while a%p==0:
        n+=1
        a//=p
    return n

def logfloor(a,p):
    i=0
    while a>=p:
        a//=p
        i+=1
    return i

def threshold(n,p):
    return v(factorial(n-1),p)+logfloor(n-1,p)+1+(p==2)*(1+(n&(n-1)==0))

def crt(pairs):
    a,m=0,1
    for b,r in pairs:
        a+=m*((b-a)*pow(m,-1,r)%r)
        m*=r
    return a,m

def polynomial(roots):
    a=[1]
    for x in roots:
        a=[b-x*c for b,c in zip([0]+a,a+[0])]
    return a

def check(test):
    if not test:
        raise ArithmeticError("comparison failed")

def local(roots,shift,p):
    data=[]
    for a in roots:
        more=[a-b for b in roots if b!=a]
        r=max(v(h,p) for h in more)
        d=sum(v(h,p) for h in more)
        check(v(shift,p)>=1+r+d)
        data.append((a,r,d))
    prec=max(r+d for a,r,d in data)+8
    mod=p**prec
    out=[]
    for a,r,d in data:
        u=p**(r+1)
        div=u*p**d
        def f(y):
            return prod(a+u*y-b for b in roots)+shift
        y=0
        for i in range(prec):
            ys=[y+j*p**i for j in range(p) if f(y+j*p**i)%(div*p**(i+1))==0]
            check(len(ys)==1)
            y=ys[0]
        out.append((a+u*y)%mod)
    check(len(set(out))==len(roots))
    coeff=polynomial(roots)
    coeff[0]+=shift
    check(all((a-b)%mod==0 for a,b in zip(polynomial(out),coeff)))
    return prec

def sample(n):
    ps=[2,3,5]
    C=prod(p**threshold(n,p) for p in ps)
    if n%2:
        roots=list(range(-(n//2),n//2+1))
        shifts=(C//2,-C//2)
    else:
        a=[]
        for i in range(1,n//2+1):
            h,m=crt([(i if p==2 else 2*i-1,p**(1+logfloor(n,p))) for p in ps])
            while h<=max(a,default=0):
                h+=m
            a.append(h)
        roots=a+[-b for b in a]
        d,_=crt([(0,C),(7,49),(C+11,121)])
        shifts=(d,d-C)
    check(shifts[0]-shifts[1]==C)
    M=77*(30*(1+max(map(abs,shifts)))+1)
    check(gcd(M,30)==1)
    roots=[x*M for x in roots]
    h=polynomial(roots)
    for shift,q in zip(shifts,[7,11]):
        check((M//2)**n>abs(shift))
        if n%2:
            check(h[0]==0 and M//2>abs(shift))
        else:
            check(all(c%q==0 for c in h[1:-1]) and v(h[0]+shift,q)==1)
    return C, [min(local(roots,b,p) for b in shifts) for p in ps]

for n in range(3,13):
    print(n,*sample(n))
