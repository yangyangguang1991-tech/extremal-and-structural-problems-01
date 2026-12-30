"""Exact endpoint tests and rational bounds for the Airy integral at zero."""
from math import comb, factorial
from itertools import combinations
from fractions import Fraction as F

def integral(h):
    # Taylor at 0 with integral remainder. On r>=3 use r^h<=r^2 for h=0,1.
    return sum(F((-1)**i*3**(2*i+h+1),factorial(i)*(3*i+h+1)) for i in range(41))+F(1,8000)
assert sum(F(9**i,factorial(i)) for i in range(31))>8000
assert integral(0)*F(1733,6280)<F(36,100)
assert integral(1)*F(1733,6280)<F(27,100)
assert F(1,3)+F(36,200)+F(27,800)<F(55,100)
assert F(153,100)*F(55,100)<1-F(55,100)**2/2
print("Airy bounds checked")

def value(n,k,p):
    weights=[comb(n,j)*p.numerator**j*(p.denominator-p.numerator)**(n-j) for j in range(n+1)]
    # Try nonnegative primal measures; a strict dual obstruction at a+1 proves optimality.
    for a in range(n-k,-1,-1):
        for nodes in combinations(range(a,n+1),k+1):
            co=[]
            for r in nodes:
                den=1
                terms=weights[:]
                for j in nodes:
                    if j==r:
                        continue
                    den*=r-j
                    terms=[v*(x-j) for x,v in enumerate(terms)]
                mass=F(sum(terms),den)
                if mass<0:
                    break
                co.append(mass)
            if len(co)!=k+1:
                continue
            assert all(sum(m*r**j for r,m in zip(nodes,co))==sum(w*x**j for x,w in enumerate(weights)) for j in range(k+1))
            if a==n-k:
                return a
            for roots in combinations(range(a+1,n+1),k):
                v=[1]*(n+1)
                for r in roots:
                    v=[t*(x-r) for x,t in enumerate(v)]
                dot=sum(w*t for w,t in zip(weights,v))
                if dot and max(t*dot for t in v[a+1:])<=0:
                    return a
            raise AssertionError("missing obstruction")
    raise AssertionError("missing primal")

def floored(n,d,p):
    for x in range(n+1):
        v,w=F(0),F(1)
        for j in range(d+1):
            v,w=w,(n*p+(1-2*p)*j-x)*w-p*(1-p)*j*(n+1-j)*v
            if w<=0:
                return x if w==0 and j==d else x-1
    raise ValueError("integer bound failure")

for p in (F(1,5),F(1,3),F(1,2),F(2,3),F(4,5)):
    checked={}
    for n in range(1,12):
        for k in range(1,n+1):
            a=value(n,k,p)
            checked[n,k]=a
            if k%2==0:
                assert a==checked[n-1,k-1]
            else:
                upper=floored(n,k//2,p)
                assert a<=upper
                if p<=F(1,2):
                    assert upper-1<=floored(n+1,k//2,p)-1<=a
            if k>=2*p*n:
                assert a==0
    print("p",p,"cases",len(checked),"endpoints at n=11",[checked[11,k] for k in range(1,12)])
