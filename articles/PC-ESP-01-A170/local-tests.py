"""Eliminate the endpoint pair algebraically after centering at the middle."""
from math import isqrt
from collections import Counter
H=100
counts=Counter()
for c in range(1-H,H):
    for d in range(1-H,H):
        s=4*(c+d)
        r=8*(c*c+d*d)-s*s
        if r<0 or isqrt(r)**2!=r:
            continue
        t=isqrt(r)
        if (s+t)%2:
            continue
        a,b=(s+t)//2,(s-t)//2
        if a**3+b**3!=4*(c**3+d**3):
            continue
        assert a==-b and c==-d and abs(a)==2*abs(c)
        xs=[a,b,c,d,0]
        counts[max(xs)-min(xs)]+=1+(a!=b)
for h in range(1,H+1):
    value=sum((h-w)*num for w,num in counts.items() if w<h)
    m=(h-1)//4
    assert value==(1+4*m)*h-8*m*(m+1)
    if h in (12,42,H):
        print(h,value)
assert 6*409**2>1000**2
print('Three coordinates. The saving 9/100 leaves more than 1/1000 before losses.')
