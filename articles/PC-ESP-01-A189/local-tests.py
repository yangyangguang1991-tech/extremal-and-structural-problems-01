"""Auxiliary audits independent of the article programs. Python 3.10+."""
from fractions import Fraction as F
from math import factorial, comb, isqrt
from itertools import product, combinations
from collections import Counter

def require(cond):
    if not cond:
        raise ArithmeticError("comparison failed")

def supports():
    # One affine slope per kernel, plus the constant direction.
    rows=[]
    for a,b in [(1,b) for b in range(7)]+[(0,1)]:
        bases=[(a*j+b)%7 for j in range(7)]+[a]
        x=tuple(0 if j==0 else 1 if j in {1,2,4} else -1 for j in bases)
        rows.extend([x,tuple(-v for v in x)])
    require(len(set(rows))==16)
    total=Counter()
    for i,j in combinations(range(16),2):
        total[tuple(k for k in range(8) if rows[i][k]==rows[j][k])]+=1
    require(sum(total.values())==120 and len(total)==64)
    tests=0
    for M in combinations(range(8),3):
        require(total[M]==2)
        rest=[k for k in range(8) if k not in M]
        r={tuple(x[k] for k in rest) for x in rows}
        require(len(r)==16)
        for x,y in combinations(rows,2):
            if any(x[k]!=y[k] for k in M):
                continue
            a,b=[tuple(u[k] for k in rest) for u in (x,y)]
            for d in sorted(r-{a,b}):
                require(not all(z in {i,j} for i,j,z in zip(a,b,d)))
                tests+=1
    require(tests==56*2*14)
    print("A189",len(total),"distinct agreement sets,",tests,"third-word tests")


if __name__=="__main__":
    supports()
