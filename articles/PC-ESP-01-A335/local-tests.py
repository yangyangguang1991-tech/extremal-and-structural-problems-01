"""Check the binary count and multiplicity-three formula via two direct counts."""
from math import gcd
from collections import Counter
from itertools import combinations
for m in range(3,16):
    q=2**m-1
    masks={u for u in range(1,q) if gcd(q,u)==1}
    count=Counter()
    while masks:
        u=next(iter(masks))
        orbit={u*2**j%q for j in range(m)}
        assert len(orbit)==m and orbit<=masks
        assert sum(orbit)==q*u.bit_count()
        masks-=orbit
        count[u.bit_count()]+=1
    print(m,[count[j]for j in range(1,m)],sum(count.values()))
    assert all(count[j]==count[m-j]for j in range(1,m))
# Count triples first with one bit marked at the origin and then without a marked bit.
for m in range(3,66):
    q=2**m-1
    a=sum(gcd(q,1+2**i+2**j)==1 for i,j in combinations(range(1,m),2))
    b=sum(gcd(q,2**i+2**j+2**k)==1 for i,j,k in combinations(range(m),3))
    assert m*a==3*b and b%m==0
    if m>=50:print('Multiplicity three',m,b//m)
