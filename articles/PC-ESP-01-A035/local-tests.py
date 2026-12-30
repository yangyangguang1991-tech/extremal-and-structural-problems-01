"""Pauli expectation moments for normalized real frames by exact integers."""
from fractions import Fraction as Q
def check(x):
    if not x:raise ArithmeticError
def reflect(v,b):
    t=sum(x*y for x,y in zip(v,b))
    n=sum(y*y for y in b)
    return [x*n-2*t*y for x,y in zip(v,b)]
def moments(v):
    n=len(v)
    norm=sum(x*x for x in v)
    a=[]
    # X^x Z^z has an irrelevant scalar phase. Odd pairings vanish here.
    for x in range(n):
        for z in range(n):
            t=sum(v[i]*v[i^x]*(-1)**((z&i).bit_count()%2)for i in range(n))
            a.append(Q(abs(t),norm))
    check(sum(u*u for u in a)==n)
    return [sum(u**p for u in a)/n for p in (1,2,3,4,5,6,7,8)]
count=0
for d in (2,4,8):
    for s,t in [(1,0),(1,1),(3,2),(4,1),(9,7)]:
        v=[0]*(2*d)
        v[0],v[d+1]=s,t
        z=Q(abs(s*s-t*t),s*s+t*t)
        r=Q(2*s*t,s*s+t*t)
        ref=moments(v)
        check(ref==[(1+z**p+r**p)/2 for p in range(1,9)])
        for a in (1,2,3):
            for b in (2,5):
                rows=[reflect(v[i:i+d],list(range(b,b+d)))for i in (0,d)]
                w=[reflect(c,[1,a])for c in zip(*rows)]
                test=moments([k for col in zip(*w)for k in col])
                check(test[0]>=ref[0] and test[1]==ref[1] and all(x<=y for x,y in zip(test[2:],ref[2:])))
                count+=1
print("Exact real frame comparisons",count,"integer powers",8)
