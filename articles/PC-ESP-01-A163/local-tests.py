from collections import Counter
from fractions import Fraction as F
def check(k,E,H):
    # Multiply the sparse moment polynomial one factor at a time.
    zero=(0,)*len(E)
    A={zero:1}
    row=[tuple(x**j for j in E) for x in range(1,H+1)]
    for i in range(k):
        B=Counter()
        for u,c in A.items():
            for v in row:
                B[tuple(a+b for a,b in zip(u,v))]+=c
        A=B
    total=sum(c*c for c in A.values())
    assert sum(A.values())==H**k
    # Pick the positions carrying the largest symbol on both sides.
    from math import comb
    counts=[1]+[0]*k
    for _ in range(H):
        counts=[sum(comb(j,l)**2*counts[j-l] for l in range(j+1)) for j in range(k+1)]
    print(k,E,H,counts[k],total-counts[k])
    assert total>=counts[k]
for k,E,H in [(3,(1,2),15),(3,(1,3),20),(3,(1,5),22),(3,(2,3),35),
              (4,(1,2,3),12),(4,(1,2,4),12),(5,(1,2,3,4),16),
              (7,(1,2,3,4,5),13),(7,(2,3,4,5,6),12)]:
    check(k,E,H)
a,b=F(202741,10**6),F(91288,10**6)
assert (a-F(1,10**6))**3*120<1<a**3*120
assert (b-F(1,10**6))**2*120<1<b**2*120
assert 3*a+(1-a)*(F(1,3)+b)==F(118344522449,125000000000)<F(947,1000)
print('threefold threshold verified')