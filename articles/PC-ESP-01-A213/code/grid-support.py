"""Finite moment-cone tests by exact dual facets and primal weights."""
from math import comb
from itertools import combinations
from fractions import Fraction

def polynomial(roots):
    a=[1]
    for r in roots:
        a=[v-r*w for v,w in zip([0]+a, a+[0])]
    return a

def at(f,x):
    y=0
    for a in reversed(f):
        y=y*x+a
    return y

def solve(n,m,c):
    grid=list(range(c,n+1,m))
    moments=[sum(comb(n,x)*x**j for x in range(n+1))
             for j in range(2*len(grid)+1)]
    def expected(f):
        return sum(t*u for t,u in zip(f,moments))
    for k in range(min(2*len(grid)-1,n-1),-1,-1):
        for support in combinations(grid,min(k+1,len(grid))):
            weights=[]
            for r in support:
                f=polynomial(t for t in support if t!=r)
                w=Fraction(expected(f),at(f,r))
                if w<0:
                    break
                weights.append(w)
            if len(weights)!=len(support):
                continue
            if not all(sum(w*x**j for x,w in zip(support,weights))==moments[j]
                       for j in range(k+1)):
                continue
            # Search for a polynomial of degree at most k+1 on the dual side.
            for roots in combinations(grid,min(k+1,len(grid))):
                f=polynomial(roots+(0,)*max(0,k+1-len(grid)))
                if expected(f)>0:
                    f=[-a for a in f]
                if expected(f)<0 and min(at(f,x) for x in grid)>=0:
                    assert len(f)<=k+2
                    return k
            raise ValueError("no separating polynomial found")
    raise ValueError("no primal certificate")

for m in (3,4,5):
    for n in (24,30,36,42):
        print("n",n,"m",m,"orders",[solve(n,m,c) for c in range(m)])
