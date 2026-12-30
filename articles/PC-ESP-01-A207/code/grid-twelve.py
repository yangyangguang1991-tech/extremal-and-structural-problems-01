"""Small exact counts for the twelve-column exclusion."""
from itertools import combinations_with_replacement
from math import comb
C=lambda n:comb(n,2)
cap=lambda h:min(C(h),11*(h//2)//2,5*h//2)
types=[a[::-1] for a in combinations_with_replacement(range(9),4)]
P=lambda a:sum(C(h) for h in a)
O=lambda a:sum(h%2 for h in a)
assert [cap(h) for h in range(9)]==[0,0,1,3,6,10,15,16,20]
for r,expect in [(22,[8860]),(23,[8870,8861,6665])]:
    hits=sorted(int(''.join(map(str,a))) for a in types if sum(a)==r and sum(map(cap,a))>=55)
    assert hits==sorted(expect)
    print(r,hits)
for r in range(29,33):
    s=12*min(P(a) for a in types if sum(a)==r)
    low=2*s-3*C(r)
    high=66*(r//2)
    assert low>high
    print(r,s,low,high)
for o,c in [(0,86),(2,85),(4,84)]:
    assert min(P(a) for a in types if sum(a)==28 and O(a)==o)==c
for n in range(13):
    for k in range(13-n):
        low=2*(1008+2*n+12-n-k)-3*C(28)
        high=924-(66-C(n))-(66-C(12-k))
        assert low>high
all27=[a for a in types if sum(a)==27]
assert min(P(a) for a in all27 if O(a)==3)==78
assert sorted((P(a),a) for a in all27 if O(a)==1 and P(a)<81)==[(79,(8,7,6,6))]
for k in range(13):
    for b in range(13-k):
        d=15+2*k-4*b
        if d<66-C(12-k):continue
        assert k<=1 and 12-k-b>=9 and d-(66-C(12-k))<=15
assert 4*C(9)+15==159<27*C(4)==162
print("All arithmetic checks passed.")
