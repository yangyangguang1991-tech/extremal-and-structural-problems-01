"""Finite test of the equality criterion and sharp rational endpoints."""
from itertools import combinations, product
from fractions import Fraction as Q
from math import prod
from functools import lru_cache

def check(ok):
    if not ok:raise ArithmeticError("comparison failed")
V=tuple(range(8))
planes=[(i,j,k,l) for i,j,k,l in combinations(V,4) if i^j^k^l==0]
check(len(planes)==14)
@lru_cache(None)
def score(x):
    return (sum(z**8 for z in x)+14*sum((a*b)**4 for a,b in combinations(x,2))
            +168*sum(prod(x[i] for i in p)**2 for p in planes)+1344*prod(x))
def compare(x):
    return sum(sum(sum((-1)**((j&k).bit_count())*x[j]*x[j^h] for j in V)**4
                   for k in V) for h in V)
eq=strict=0
for x in product((0,1,4),repeat=8):
    v=score(x)
    if list(x)==sorted(x):check(compare(x)==8*v)
    for h in V[1:]:
        y=list(x)
        nz=0
        parity=0
        for i in V:
            j=i^h
            if i<j:
                nz+=x[i]!=x[j]
                if x[i]<x[j]:
                    y[i],y[j]=x[j],x[i]
                    parity^=1
        delta=score(tuple(y))-v
        # Four distinct representatives are dependent exactly when all four occur.
        check(delta>=0 and (delta>0)==(nz==4 and parity==1))
        eq+=delta==0
        strict+=delta>0
print("Assignments",3**8,"equalities",eq,"strict",strict)
rho,w=Q(99,100),Q(21,100)
d=14*rho**4-Q(7,6)*w**4-28*w*w
lead=8*(rho**7-w**7)-56*w**3-168*w**5
check(d==Q('12.211275195') and d>Q(61,5) and lead>6)
print("Derivative bounds",d,lead)
