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
