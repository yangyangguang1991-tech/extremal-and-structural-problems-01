import math
from itertools import product
from collections import Counter
from functools import lru_cache
def cycletypes(n,lo=1):
    if n==0: yield ()
    for i in range(lo,n+1):
        for tail in cycletypes(n-i,i):yield(i,)+tail
def partition_count(typ):
    # A fixed partition induces exactly one block permutation on each of
    # its six names. Count surjective equivariant maps for each such action.
    from itertools import permutations
    tot=0
    for p in permutations(range(3)):
        a=Counter({0:1})
        for n in typ:
            counter=Counter()
            for j in range(3):
                x=j;used=0
                for _ in range(n):used|=1<<x;x=p[x]
                if x==j:
                    for mask,wt in a.items():counter[mask|used]+=wt
            a=counter
        tot+=a[7]
    assert tot%6==0
    return tot//6
def counts():
    x=y=z=0
    for t in cycletypes(8):
        size=math.factorial(8)//math.prod(n**c*math.factorial(c) for n,c in Counter(t).items())
        a,b,c=[partition_count([i//math.gcd(i,k)for i in t for j in range(math.gcd(i,k))])for k in [1,2,3]]
        x+=size
        y+=size*(math.comb(a,2)+(b-a)//2)
        z+=size*(math.comb(a,3)+a*((b-a)//2)+(c-a)//3)
    print("Three-block partitions, group order, pair orbits, triple orbits")
    print(partition_count([1]*8), x, y//x, z//x)
    assert x==40320 and y==123*x and z==8745*x
counts()
