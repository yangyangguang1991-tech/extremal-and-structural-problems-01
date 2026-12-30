"""Independent finite checks of the symmetric-state and ladder examples."""
from itertools import combinations
from collections import Counter
from math import comb

def check(b):
    if not b:
        raise ArithmeticError('independent calculation failed')

def reduce2(rows):
    d = {}
    for row in rows:
        while row:
            p = row.bit_length()-1
            if p not in d:
                d[p] = row
                break
            row ^= d[p]
    return d

def null(rows,n):
    piv = reduce2(rows)
    for i in range(n):
        if i in piv:
            continue
        u = 1 << i
        for j,row in sorted(piv.items()):
            if (u & row).bit_count()%2:
                u |= 1 << j
        check(all((u&r).bit_count()%2==0 for r in rows))
        yield u

def ladder(n):
    A=[sum(1 << ((j+k)%n) for k in (-1,1,n//2)) for j in range(n)]
    counts=Counter()
    for s in (n//2,n//2+1):
        for lost in combinations(range(n),n-s):
            rows=[1 << j for j in lost]+[A[j] for j in lost]
            base = list(null(rows,n))
            def adj(x):
                return sum(((v & x).bit_count()%2)<<i for i,v in enumerate(A))
            masks=[(x & adj(y))^(y & adj(x)) for x,y in combinations(base,2)]
            active=0
            for m in masks:
                check(m.bit_count()%2==0)
                active |= m
            codim=len(reduce2(masks))
            c=2**(s-codim-1)-1
            counts[s,len(base),active.bit_count(),c]+=1
    return counts

if __name__=='__main__':
    for n,expected in [(8,{(4,0,0,7):28,(4,1,0,7):42,(5,2,2,7):56}),
                       (10,{(5,0,0,15):72,(5,1,0,15):180,(6,2,2,15):180,(6,3,6,7):30})]:
        actual=ladder(n)
        check(actual==expected)
        for k,c in sorted(actual.items()):
            print('A175',n,*k,c)
