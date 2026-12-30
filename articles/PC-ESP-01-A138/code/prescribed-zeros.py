"""Exact interpolation with square bases for one common root sign."""
from fractions import Fraction
from itertools import product
from math import gcd

def det(matrix):
    a=[[Fraction(t) for t in row] for row in matrix]
    d=1
    for i in range(len(a)):
        if not a[i][i]:
            raise ArithmeticError("unexpected pivot")
        d*=a[i][i]
        for j in range(i+1,len(a)):
            t=a[j][i]/a[i][i]
            for c in range(i,len(a)):
                a[j][c]-=t*a[i][c]
    return int(d)

def trial(signs,j):
    blocks=[[0]]
    for i in range(1,len(signs)):
        if signs[i-1]!=signs[i]:
            blocks.append([])
        blocks[-1].append(i)
    r=len(blocks)-1
    # Doubled nodes. The last r-j nodes are half integers.
    nodes=[4*t+(t>j) for t in range(1,r+1)]
    coeff=[0]*len(signs)
    for cols in product(*blocks):
        for i in cols:
            d=det([[(k+1)**t for k in cols if k!=i] for t in nodes])
            if d<=0:
                raise ArithmeticError("minor")
            coeff[i]+=signs[i]*d
    d=gcd(*coeff)
    coeff=[c//d for c in coeff]
    if not all(c*s>0 for c,s in zip(coeff,signs)):
        raise ArithmeticError("wrong sign")
    def value(t):
        return sum(c*(i+1)**t for i,c in enumerate(coeff))
    if any(value(t) for t in nodes):
        raise ArithmeticError("node")
    if [m for m in range(31) if not value(2*m)]!=list(range(2,2*j+1,2)):
        raise ArithmeticError("zero")
    return coeff

count=0
for n in range(1,8):
    for s in product((1,-1),repeat=n):
        for j in range(1+sum(a!=b for a,b in zip(s,s[1:]))):
            trial(s,j)
            count+=1
print(count)
print(trial((1,-1,-1,1,-1),2))
