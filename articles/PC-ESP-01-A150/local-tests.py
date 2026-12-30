# For any normalized pair with difference at most 300, the positive
# entries y have product <=300 and sum <=302. Recover the other triple
# from the first two moments and an anchored zero.
bound=300
local={d for d in range(1,bound+1) if d%4==0 and d%9 in (0,3,6,4,5)}
integ=set()
simple=set()
for a in range(1,7):
    for b in range(a,bound+1):
        if a*b*b>bound: break
        for c in range(b,bound//(a*b)+1):
            s=a+b+c
            for x in range(0,s//2+1):
                if x*x+(s-x)**2==a*a+b*b+c*c:
                    integ.add(a*b*c)
                    if len({0,x,s-x})==3 and a<b<c:simple.add(a*b*c)
S={a*b*(a+b) for a in range(1,bound+1) for b in range(a,bound+1) if a*b*(a+b)<=bound}
assert {e*f for e in S for f in S if e*f<=bound}==integ<=local
print('tested through',bound,'first missing, first simple, first missing with simplicity',min(local-integ),min(simple),min(local-simple))
assert (min(local-integ),min(simple),min(local-simple))==(48,12,4)
from itertools import combinations_with_replacement
from math import prod,factorial
p=7
anchors={}
for roots in combinations_with_replacement(range(p),5):
    k=tuple(sum(x**i for x in roots)%p for i in range(1,5))
    assert anchors.setdefault(k,roots)==roots
print('degree five modulo seven, distinct moment vectors',len(anchors))
# A nonzero multiple of seven is in the lifted class when the first
# polynomial has five different residues. Its minimal valuation is one.
assert factorial(4)%7 and 5%7
assert (49-7)%7==0 and (49-7)%49!=0
print('membership mod 7 alone does not fix the minimum valuation')
