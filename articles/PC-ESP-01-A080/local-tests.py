"""An exact check by interpolation in cos(theta) and local Taylor bounds."""
from fractions import Fraction as Q
from math import comb,lcm,isqrt
def check(c):
    if not c:raise ArithmeticError()
def moments(n):
    D=(n-1)*(n-2)*(n-3)
    t=[Q(D)]
    for j in range(1,5):t.append(t[-1]*(n*j)/(n-4+j))
    check(all(v.denominator==1 for v in t))
    return list(map(int,t))
def differences(rows):
    while rows:
        yield rows[0]
        rows=[[x-y for x,y in zip(a,b)] for b,a in zip(rows,rows[1:])]
def interpolate(samples):
    # Equally spaced points x=-1+2*j/d. Newton basis in x.
    d=len(samples)-1
    a=[0]*(d+1)
    b=[Q(1)]
    for j,(v,) in enumerate(differences([[v]for v in samples])):
        for i,w in enumerate(b):a[i]+=w*v
        t=[Q(0)]*(len(b)+1)
        for i,w in enumerate(b):
            t[i]+=w*(d-2*j)/(2*j+2)
            t[i+1]+=w*d/(2*j+2)
        b=t
    return a
def positive(a,depth=0):
    # After clearing positive denominators, use constant term minus absolute tail.
    if a[0]>sum(map(abs,a[1:])):return depth
    check(a[0]>0 and depth<24)
    d=len(a)-1
    return max(positive([sum(a[k]*(2**(d-k))*comb(k,j)*s**(k-j) for k in range(j,d+1))
                         for j in range(d+1)],depth+1) for s in (-1,1))
def signs(rows,d):
    m=lcm(*(x.denominator for row in rows for x in row))
    vals=[[int(m*x)for x in row]for row in rows]
    depth=0
    for j,a in enumerate(differences(vals)):
        if j<=d:depth=max(depth,positive(a))
        else:check(not any(a))
    return depth
def circle(coefs,r,x):
    # value a + i*b*sin(theta)
    a=b=0
    for c in coefs:
        a,b=c+r*(x*a-(1-x*x)*b),r*(a+x*b)
    return a,b
def square(v,x):return v[0]**2+(1-x*x)*v[1]**2
def lin(V,W,t=1):return (V[0]-t*W[0],V[1]-t*W[1])
def mul(V,W,x):return (V[0]*W[0]-(1-x*x)*V[1]*W[1],V[0]*W[1]+V[1]*W[0])
def two(n,r,h,x):
    D,a,b,c,d=moments(n)
    A=circle([n*n*D,-2*n*n*a,n*n*b],r,x)
    B=circle([n*a,-2*n*b,n*c],r,x)
    C=circle([b,-2*c,d],r,x)
    J=lin(B,A)
    G=lin(lin(A,B,2),C,-1)
    u2=((n-1)*h/(3*n))**2
    v2=((n-1)*h/(4*n))**2
    p=square(G,x)-u2*square(J,x)
    q=square(J,x)-u2*square(A,x)
    # A determinant formula avoids direct expansion of the skew product.
    det=square(lin(mul(G,A,x),mul(J,J,x)),x)
    return n**2*p,n**4*(p+v2*q), n**8*((p-v2*q)**2-4*u2*v2*det)
def pol(n):
    D,a,b,c,d=moments(n)
    p=[D,-3*a,3*b,-c]
    q=[a,-3*b,3*c,-d]
    return p,q,[n*i-j for i,j in zip(p,q)],[D,-4*a,6*b,-4*c,d]
def one(n,r,h,x):
    p,q,U,_=pol(n)
    l=0 if r<3 else 3 if r<Q(16,5) else 5
    t=((h-1)/3)**3*10**8
    k=isqrt(t.numerator//t.denominator)
    k+=int(k*k<t)
    check((k-1)**2<t<=k*k)
    v,w,y=[square(circle(o,r,x),x) for o in [p,q,U]]
    return n*y-(n-2)*Q(k,10000)*((n**2-l*r*r)*v+l*w)
for t,r,deg in [(2,Q(123,50),4),(3,Q(7,2),3)]:
    def schur(n):
        c=pol(n)[t]
        v=[w*r**(len(c)-j-1) for j,w in enumerate(c)]
        while len(v)>1:
            a,b=v[0],v[-1]
            yield a+b,a-b
            v=[a*y-b*z for y,z in zip(v,v[::-1])][:-1]
    for j in range(t+1):
        bound=deg*2**j
        rows=[list(schur(n))[j] for n in range(8,10+bound)]
        for s in range(2):signs([[v[s]]for v in rows],bound)
    print('Schur tests passed',r)
for i,j in [(100,123),(123,175)]:
    depth=0
    for k in range(i,j):
        r,h=Q(k,50),Q(k+1,50)
        if i==100:
            grid=[Q(x,2) for x in range(-2,3)]
            data=[[two(n,r,h,x)for x in grid]for n in range(8,38)]
            for z,b in enumerate([12,14,28]):
                rows=[interpolate([u[z] for u in row])for row in data[:b+2]]
                depth=max(depth,signs(rows,b))
        else:
            grid=[Q(x,3) for x in [-3,-1,1,3]]
            rows=[interpolate([one(n,r,h,x) for x in grid]) for n in range(8,19)]
            depth=max(depth,signs(rows,9))
    print('Closed intervals',j-i,'maximum Taylor subdivision depth',depth)
