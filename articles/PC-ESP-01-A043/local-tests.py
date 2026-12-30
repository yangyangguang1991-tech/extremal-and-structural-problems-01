"""Count by splitting at the leading bit. Check each closed interval using integers."""
from fractions import Fraction as Q
from functools import lru_cache as cache
def require(x):
    if not x:raise ArithmeticError("Comparison failed")
@cache(None)
def counts(r):
    if r==0:return (0,0)
    q=1<<(r.bit_length()-1)
    a=r-q
    e,n=counts(a)
    return (q**3+e+6*q*a*a,q**4+n+14*q*e)
def cover(u,v):
    size=leaves=simple=depth=0
    todo=[(1,1)]
    while todo:
        p,a=todo.pop()
        b=a+1
        h,k=(p,a) if 2*p*p>=a*b else (b,2*p)
        w,z=(2*h-k)**2,k**2
        if w*2<=z:w,z=1,2
        if v*b**4*(z*z-w*(z-w))<=u*z*z*counts(a)[1]:
            leaves+=1
            simple+=int(z==2)
            depth=max(depth,p.bit_length()-1)
            size+=Q(1,p)
        else:
            require(p<2**35)
            todo.extend(((2*p,2*a),(2*p,2*a+1)))
    require(size==1)
    print("Terminal, simple, depth",leaves,simple,depth)
    return leaves,simple,depth
if __name__=="__main__":
    for n in range(1,10):
        s=sum(all((x^a^b^c)<n for a in (0,u) for b in (0,v) for c in (0,w))
              for x in range(n) for u in range(16) for v in range(16) for w in range(16))
        require(s==counts(n)[1])
    for r,q in ((43,64),(689,1024)):
        b=q-r
        val=Q(2*q*r**4+3*r**5+b**3*r*r+2*b**5,5*q*counts(r)[1])
        require(val>Q("1.899"))
        print("Auxiliary ratio",r,val)
    require(cover(172435161,10**8)==(39283,39277,29))
    u,_,d=cover(4311,2500)
    require((u,d)==(611,17))
    r=179844069
    L=2**27
    n=counts(r)[1]
    require(n==455008928643454880630089019579769)
    require((2*max(Q(L,r),Q(r,2*L))-1)**2<Q(1,2))
    require(Q("1.72435160")<Q(3*r**4,4*n)<=Q("1.72435161"))
    print("Limiting test",r,n)
