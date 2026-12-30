from fractions import Fraction as F
from itertools import combinations
from math import prod,comb
for n in range(2,31):
    def moment(a,b):
        # Integrate t^a by expanding it in powers of (1-t).
        return sum(F((-1)**i*comb(a,i),n+b+i+1) for i in range(a+1))
    q=(n+1)*(n+2)*(n+3)
    assert moment(0,2)*q==(n+1)*(n+2)
    assert moment(1,1)*q==n+1
    assert moment(2,0)*q==2
    assert moment(1,0)*(n+1)*(n+2)==1
cnt=0
for n in range(2,7):
    for cuts in combinations(range(15+n),n):
        a=(-1,)+cuts+(15+n,)
        v=[y-x-1 for x,y in zip(a,a[1:])]
        assert prod(min(v[:i+1]) for i in range(1,n+1))*(n+1)**n<=15**n
        cnt+=1
assert cnt==74596
print("moment tests",29,"prefixes",cnt)

def partitions(n,cap):
    if n==0:
        yield ()
    for j in range(1,min(n,cap)+1):
        for v in partitions(n-j,j):yield (j,)+v
checks=0
for n in range(1,21):
    choices=[(len(v),prod((x+1)**x for x in v)) for v in partitions(n,n)]
    for m in range(2,n+4):
        q,b=divmod(n,m)
        best=min(z for k,z in choices if k<=m)
        assert best==(q+1)**(q*(m-b))*(q+2)**(b*(q+1))
        assert best*(n*m+1)**n>(n+1)**(2*n)
        assert (best==2**n)==(m>=n)
        if (n,m) in [(3,2),(4,2),(5,2),(5,3),(6,3)]:print(n,m,F(n+1,n*m+1)**n,F(best,(n+1)**n))
        checks+=1
print("partition minima",checks)
