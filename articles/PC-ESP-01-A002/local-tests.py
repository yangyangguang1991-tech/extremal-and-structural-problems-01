"""Independent exact checks for the two witnesses and the profile argument."""
from itertools import combinations_with_replacement as multi
from math import gcd, prod
def witness(A,B,center,step):
    X,Y=(sorted((center+s*x)//step for x in L for s in (-1,1)) for L in (A,B))
    assert all((center-x)%step==0 for x in A+B)
    assert len(set(X+Y))==16
    assert all(sum(t**j for t in X)==sum(t**j for t in Y) for j in range(1,8))
    c=prod(X)-prod(Y)
    print(X,Y,c)
    for u in range(10):
        assert prod(u-v for v in X)-prod(u-v for v in Y)==c
    return c
a=witness([317,541,953,1049],[139,719,827,1087],1087,2)
b=witness([5,14,23,24],[2,16,21,25],0,1)
G=2**6*3**3*5**2*7**2*11*13
assert G==gcd(a,b)==302702400
print('Multipliers',a//G,b//G)
for p in [11,13]:
    assert all(8%i or 8%(p-i) for i in range(1,p))
    U=[l for k in range(1,9) for l in multi(range(1,9),k)
       if sum(l)==8 and max(l.count(j) for j in l)<=p-9]
    print(p,'support upper bound per side',max(map(len,U)))
    if p==13:
        print([(l,sum(x*x for x in l)) for l in U if len(l)>=3])
    for X,Y in multi(U,2):
        if len(X)+len(Y)<9 or sum(x*x for x in X+Y)%p:continue
        s=sum(x**3 for x in X)-sum(y**3 for y in Y)
        print('Square survivors',X,Y,'signed cube sum',s)
        assert p==13 and all((z**3+s)%p for z in range(p))
