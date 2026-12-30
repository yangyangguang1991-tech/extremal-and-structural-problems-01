"""Check the integer witnesses and the necessary two-adic profiles."""
from itertools import product
from math import gcd, prod

def require(p):
    if not p:
        raise ValueError("certificate mismatch")

def valuations(x):
    x=abs(x)
    require(x>0)
    return (x & -x).bit_length()-1

def coeffs(a):
    z=[1]
    for t in a:
        z=[x-t*y for x,y in zip([0]+z,z+[0])]
    return z

def verify(x,y,e):
    a,b=coeffs(x),coeffs(y)
    require(a[1:]==b[1:] and len(a)==9)
    c=a[0]-b[0]
    require(valuations(c)==e and len(set(x+y))==16)
    for k in range(1,8):
        require(sum(h**k for h in x)==sum(h**k for h in y))
    if e<8:
        require(sum(x)%8==sum(y)%8==4)
    print("signed constant",c,"valuation",e,"sum mod 8",sum(x)%8)
    return c

def gaussian(data,h,n,e):
    require(all(u*u+v*v==n and u%2 and v%4==2 for u,v in data))
    a,b,c,d=[(u*v//2)**2 for u,v in data]
    require(a+b==c+d)
    def expand(p):
        return sorted((h+r*(u+s*v))//2 for u,v in p for r,s in product([1,-1],repeat=2))
    x,y=expand(data[:2]),expand(data[2:])
    C=verify(x,y,e)
    require(C==a*b-c*d)
    print(n,"collision",a+b,x,y)
    return C

def local():
    # In one class modulo four, count elements of its first child modulo eight.
    # A row/column must have exactly e-4-m further levels of shared residues.
    for e in (6,7):
        valid=[]
        for size in range(1,5):
            gap=e-4-size
            for a,b in product(range(size+1),repeat=2):
                if (a-b)%2:
                    continue
                if all((not s or (u==0 if gap==0 else 0<u<=gap)) and
                       (not u or (s==0 if gap==0 else 0<s<=gap))
                       for s,u in [(a,b),(size-a,size-b)]):
                    valid.append((size,a,b))
        pairs=[(x,y) for x,y in product(valid,repeat=2) if x[0]+y[0]==4]
        require(pairs and all(x[0]==2 for x,y in pairs))
        needed={(2,2,0),(2,0,2)} if e==6 else {(2,1,1)}
        require({x for x,y in pairs}==needed)
        print("valuation",e,"local profiles",sorted(needed))

local()
one=gaussian([(683,366),(747,206),(613,474),(773,54)],1087,600445,6)
two=gaussian([(237,106),(189,178),(227,126),(141,218)],367,67405,7)
def signed(a):
    return [s*x for x in a for s in [1,-1]]
three=verify(signed([5,14,23,24]),signed([2,16,21,25]),8)
require(three==1210809600 and gcd(one,three)==302702400)
print("witness gcd",gcd(one,three))
