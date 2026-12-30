"""Fixed-word counts by rotations and direct checks of the smallest cases."""
from math import gcd
from itertools import product
def number(n):
    # State A has a final 2, state B has a final 3 or 4.
    count=0
    for first in [2,3,4]:
        a,b=int(first==2),int(first!=2)
        for _ in range(n-1):a,b=b,2*(a+b)
        count+=b+(a if first!=2 else 0)
    return count
total=0
for n in range(3,16):
    s=sum(number(gcd(n,i))for i in range(n))
    assert not s%n
    if n<=9:
        words={w for w in product((2,3,4),repeat=n)if all(w[i]!=2 or w[i-1]!=2 for i in range(n))}
        assert len(words)==number(n)
        assert len({min(w[i:]+w[:i]for i in range(n))for w in words})==s//n
    total+=s//n
    print('Length, admissible words, rotation representatives',n,number(n),s//n)
assert total==387941
print('Total representatives',total)
assert sum((2,2046,2,2048,3))==4101
for q,n in [(683,11),(2047,11),(2049,11),(2731,13)]:
    assert all(2**i%q not in (1,q-1)for i in range(1,n))
    print(q,n,pow(2,n,q))
    assert pow(2,n,q) in (1,q-1)
for n in range(11,14):print('Window',n,7**n//4**n)
