"""Ising block identity via a direct odd, even-positive or absent edge sum."""
from itertools import product
from collections import defaultdict
from fractions import Fraction
from math import prod
def spins(E,R,opposite=0):
    total=0
    def valid(j,z):
        return not(opposite>>j&1) or z[0]!=z[1]
    pairs=list(product([0,1],repeat=2))
    for s in product(*[[z for z in pairs if valid(j,z)] for j in range(len(R))]):
        f=prod(R[j]**sum(z) for j,z in enumerate(s))
        total+=f*prod(k**sum(s[u][i]==s[v][i^t] for i in (0,1)) for u,v,k,t in E)
    return total
def block(n,E,F,R,expected):
    before=[(a,b,k,0) for a,b,k,t in E]
    lhs=(spins(before+F,R)-spins(E+F,R))*2**n
    sums=defaultdict(int)
    for choices in product(range(3),repeat=len(E)):
        # A positive odd edge has index 1. Enforce parity and negative sign first.
        if sum(e[3] for e,x in zip(E,choices) if x==1)%2==0:continue
        active=parity=0
        for (u,v,k,t),i in zip(E,choices):
            if i:active|=1<<u|1<<v
            if i==1:parity^=1<<u|1<<v
        if parity:continue
        reached=active&-active
        while True:
            old=reached
            for (u,v,k,t),i in zip(E,choices):
                if i and reached&(1<<u|1<<v):reached|=1<<u|1<<v
            if reached==old:break
        if reached!=active:continue
        f=2
        for (u,v,k,t),i in zip(E,choices):
            if not (active&(1<<u|1<<v)):continue
            f*= [k,Fraction(k*k-1,2),Fraction((k-1)**2,2)][i]
        sums[active]+=f
    rhs=0
    for active,f in sums.items():
        kept=[e for e in before if not active&(1<<e[0]|1<<e[1])]
        rhs+=f*spins(kept+F,R,active)
    assert rhs*2**n==lhs==expected
    print('Contributing vertex sets and common value',len(sums),lhs)
block(3,[(0,1,2,1),(1,2,3,0),(0,2,5,0)],[(0,3,2,0),(3,4,2,1),(4,5,3,0),(3,5,2,0)],[2,-3,4,5,-6,7],-3085060718592)
block(2,[(0,1,2,1),(0,1,3,0)],[(0,2,5,1),(0,2,3,0),(1,3,3,0),(1,3,2,1),(3,4,3,1)],[2,3,5,7,11],247955742720)
block(5,[(i,j,2+(i+j)%5,1) for i in range(5) for j in range(i)],[(1,5,2,1),(1,5,4,0),(2,6,3,1),(2,6,5,0)],[-2,3,-5,7,11,13,17],-286668620765770199040000)
