from itertools import permutations,product,groupby
from math import prod,gcd
from functools import lru_cache
@lru_cache(None)
def minor(cols,t):
    r=len(cols)
    M=sum((-1)**sum(k>l for k in perm for l in perm[perm.index(k)+1:])*prod(k**p for k,p in zip(perm,t)) for perm in permutations(cols))
    assert M>0
    return M
def solve(s,j):
    n=len(s)
    runs=[tuple(i for i,t in g) for tag,g in groupby(enumerate(s,1),lambda v:v[1])]
    r=len(runs)-1
    t=tuple(4*i+int(i>j) for i in range(1,r+1))
    out=[0]*n
    for i in range(1,n+1):
        out[i-1]=s[i-1]*sum(minor(v,t) for v in product(*(g for g in runs if i not in g)))
    D=gcd(*out)
    c=[a//D for a in out]
    assert all(x*y>0 for x,y in zip(c,s))
    def ev(a):return sum(x*i**a for i,x in enumerate(c,1))
    assert [a for a in range(61) if not ev(a)]==list(t)
    return c
count=0
for n in range(1,8):
    for s in product((1,-1),repeat=n):
        for j in range(1+sum(a*b<0 for a,b in zip(s,s[1:]))):
            solve(s,j)
            count+=1
print(count,solve((1,-1,-1,1,-1),2))
