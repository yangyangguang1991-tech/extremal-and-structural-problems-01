"""Average the characteristic polynomial using orbit sizes over F2."""
from math import prod
from fractions import Fraction as F
for m in range(1,41):
    t=m//2
    ranks=[]
    for r in range(t+1):
        bases=prod(2**m-2**i for i in range(2*r))
        symp=2**(r*r)*prod(4**i-1 for i in range(1,r+1))
        size,res=divmod(bases,symp)
        assert not res
        ranks.append(size)
    N=2**(m*(m-1)//2)
    assert sum(ranks)==N
    for j in range(t+1):
        def at(r):
            return prod((F(4**h,4**r)-1)/(4**h-1) for h in range(t-j+1,t+1))
        total=sum(c*at(r) for r,c in enumerate(ranks))
        assert total*2**((2*((m+1)//2)-1)*j)==N
    if m in (5,6,7):print(m,ranks)
print("Verified the normalized polynomial means in dimensions 1 through 40.")
