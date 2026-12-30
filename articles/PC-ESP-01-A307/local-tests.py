"""Independent exact test of strict prefix inequalities for the TP2 examples."""
from itertools import product
from fractions import Fraction
if not __debug__: raise RuntimeError('Enable assertions.')
def signed(rows,split,jump,seed):
    n=len(rows[0])
    alpha=[1+(i*i+7*seed)%13 if i<split else 0 for i in range(n)]
    beta=[1+(3*i+5*seed)%17 if i>=split else 0 for i in range(n)]
    dot=lambda r,v:sum(a*b for a,b in zip(r,v))
    ratio=lambda r:Fraction(dot(r,alpha),dot(r,beta))
    top=ratio(rows[jump-1])
    bot=ratio(rows[jump])
    assert top>bot
    midpoint=(top+bot)/2
    return [x*midpoint.denominator-y*midpoint.numerator for x,y in zip(alpha,beta)]
def check(m,n,p,i,j,s,rect):
    K=[[(s+1+r*c)**p for c in range(1,n+1)] for r in range(1,m+1)]
    for r in range(1,m):
        for c in range(1,n):
            assert K[r][c]*K[r-1][c-1]>K[r][c-1]*K[r-1][c]
    u=signed(list(zip(*K)),i,j,s)
    v=signed(K,j,i,s+2*rect)
    C=[[x*y*z for x,y in zip(row,v)] for row,z in zip(K,u)]
    assert min(map(sum,C))>0 and min(map(sum,zip(*C)))>0
    for a,b in product(range(1,m+1),range(1,n+1)):
        assert sum(sum(row[:b])for row in C[:a])>0
    return m*n
def symmetric():
    out=[check(n,n,p,i,i,s,False)for n in range(2,10) for p in range(1,6)for i in range(1,n)for s in range(8)]
    print('Symmetric matrices',len(out),'strict prefixes',sum(out))
def rectangular():
    out=[(m!=n,check(m,n,p,i,j,m+n+p+i+j,True))for m in range(2,7) for n in range(2,8) for p in range(1,4)for i in range(1,m)for j in range(1,n)]
    print('Rectangular family',len(out),'nonsquare',sum(x for x,_ in out),'strict prefixes',sum(y for _,y in out))
rectangular()
