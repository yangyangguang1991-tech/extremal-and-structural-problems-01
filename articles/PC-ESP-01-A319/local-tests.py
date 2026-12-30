"""Exact finite models for the compact-operator calculation in the radial pair theorem."""
from fractions import Fraction as F
from math import comb, factorial

def rise(x, n):
    v = F(1)
    for i in range(n):
        v *= x+i
    return v

def inner(v, w, m):
    return sum(a*b*m[i][j] for i,a in enumerate(v) for j,b in enumerate(w))

def joint(p, s, n):
    # Expand (1-u-v+(1-s)uv)^(-p) via two univariate factors.
    return [[sum(comb(a,k)*comb(b,k)*factorial(k)*rise(p,k)*s**k*
                 rise(p+k,a-k)*rise(p+k,b-k) for k in range(min(a,b)+1))
             for b in range(n)] for a in range(n)]

def direct(p, s, a, b):
    # Direct multinomial expansion, with cancellations.
    return sum((-1)**k*comb(a,k)*comb(b,k)*factorial(k)*(1-s)**k*
               rise(p,a+b-k) for k in range(min(a,b)+1))

def orthogonal(m):
    basis = []
    for k in range(len(m)):
        v = [F(0)]*k + [F(1)]
        for w in basis:
            t = inner(v,w,m)/inner(w,w,m)
            for j,x in enumerate(w):
                v[j] -= t*x
        assert all(inner(v,w,m)==0 for w in basis)
        assert inner(v,v,m)>0
        basis.append(v)
    return basis

n=9
count=0
for d in [1,F(3,2),2,3,8,23,101]:
    p=F(d,2)
    m=[[rise(p,i+j) for j in range(n)] for i in range(n)]
    b=orthogonal(m)
    for s in (F(0),F(1,11),F(1,2),F(15,16),F(1)):
        a=joint(p,s,n)
        for i,u in enumerate(b):
            for j,v in enumerate(b):
                assert a[i][j]==direct(p,s,i,j)
                assert inner(u,v,a)==(s**i*inner(u,u,m) if i==j else 0)
                count+=1
print("Pairs of exact moments and spectral entries checked",count)
print("Degrees 0 through",n-1)
print("The endpoint tests are identities for the limiting moments.")