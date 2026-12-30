"""Binary covering classes of multiplicity three. Uses only integer arithmetic."""
from math import gcd
from itertools import combinations
import json

def squarefree_divisors(n):
    out=[(1,1)]
    p=3
    while n>1 and p*p<=n:
        if n%p==0:
            out.extend([(p*d,-sign) for d,sign in out])
            while n%p==0:
                n//=p
        p+=2
    if n>1:
        out.extend([(n*d,-sign) for d,sign in out])
    return out

def three(m):
    q=(1<<m)-1
    count=(m-1)*(m-2)
    for d,mu in squarefree_divisors(q)[1:]:
        H={pow(2,i,d) for i in range(m)}
        assert m%len(H)==0
        r=m//len(H)
        B=sum((-1-u)%d in H for u in H)
        b=r*r*B-3*r*((d-1) in H)+2*(3%d==0)
        assert b>=0
        count+=mu*b
    assert count%6==0
    return count//6

def direct(m):
    q=(1<<m)-1
    a=sum(gcd((1<<i)+(1<<j)+(1<<k),q)==1 for i,j,k in combinations(range(m),3))
    assert a%m==0
    return a//m

results=[three(m) for m in range(3,53)]
assert results==[direct(m) for m in range(3,53)]
assert results[8:13]==[14,8,22,21,22]
assert all(6*n<=(m-1)*(m-2) for m,n in enumerate(results,3))
print(json.dumps({"first":3,"last":52,"multiplicity_three":results}))
