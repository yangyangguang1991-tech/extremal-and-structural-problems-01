"""Independent facet-only moment test. Python 3.10+."""
from itertools import combinations
from math import comb,prod

def decide(n,m,r):
    grid=list(range(r,n+1,m))
    d=len(grid)
    weights=[comb(n,t) for t in range(n+1)]
    def total(roots,k=0):
        return sum(w*t**k*prod(t-x for x in roots) for t,w in enumerate(weights))
    for k in range(1,d):
        for R in combinations(grid,k):
            signs={(sum(x>v for x in R)%2) for v in grid if v not in R}
            if len(signs)==1 and (-1)**next(iter(signs))*total(R)<0:
                return k-1
    for k in range(d,n+1):
        if total(grid,k-d)!=0:
            return k-1
    raise ArithmeticError("unexpected full independence")

for n in (24,30,36,42):
    for m in (3,4,5):
        print(n,m,*(decide(n,m,r) for r in range(m)))
