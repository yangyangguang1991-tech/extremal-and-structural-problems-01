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
