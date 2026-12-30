"""Recover lower coefficient directions by rational cyclic differences."""
from fractions import Fraction as F
from math import gcd

def undo(v,a):
    n=len(v)
    if sum(v)!=0 or gcd(a,n)!=1:
        raise ValueError("bad cyclic difference")
    w=[F(0)]*n
    for i in range(1,n):
        j=((i-1)*a)%n
        w[(j+a)%n]=w[j]-v[j]
    mu=sum(w)/n
    return [x-mu for x in w]

def cyclic(p,a,b,k):
    v=[F(int(i==0))-F(1,p) for i in range(p)]
    for h in [a,b]+[1]*(k-2):
        v=undo(v,h)
    return v

def rank(q,k):
    basis={}
    for p in range(2,q+1):
        if q%p:
            continue
        units=[i for i in range(1,p) if gcd(i,p)==1]
        # At the primitive frequency, one fixed odd direction times
        # the varying odd directions spans the real subfield.
        for a in units:
            for b in sorted({1,p-1}):
                v=cyclic(p,a,b,k)*(q//p)
                if sum(v):
                    raise ArithmeticError("nonzero mean")
                for j,x in enumerate(v):
                    if not x:
                        continue
                    if j not in basis:
                        basis[j]=[h/x for h in v]
                        break
                    row=basis[j]
                    for t in range(j,q):
                        v[t]-=x*row[t]
    return len(basis)

for k in range(2,6):
    ranks=[rank(q,k) for q in range(2,33)]
    if ranks!=list(range(1,32)):
        raise ArithmeticError((k,ranks))
    print("factors",k,"periods 2 through 32","sum of ranks",sum(ranks))
