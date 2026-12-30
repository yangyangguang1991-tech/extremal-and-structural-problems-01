"""Check sparse and padded row families by direct modular differences."""
from fractions import Fraction as Q
from math import gcd
def audit(W,K,a):
    q=3*2**a-1
    B=W*a
    assert a%2==K%2==0 and K*2<a and 3**W<q//2
    full=set(range(B+1))
    carrier={i for i in full if i%2==0 or i<a or i%a<=K or i%a>=a-K}
    assert len(carrier)==(W+1)*a//2+(W-1)*K+1
    room=sorted(full-carrier,reverse=True)
    assert len(room)>=W
    values=[pow(2,i,q)for i in range(B+2)]
    assert len({min(v,q-v)for v in values})==len(values)
    for padding in range(W+1):
        Y=[values[i]for i in sorted(carrier|set(room[:padding]))]
        for x in Y:
            inv=pow(x,-1,q)
            R=[min(y*inv%q,-y*inv%q) for y in Y if y!=x]
            # Downward rounding with denominator q**2 and a check of the
            # borderline rows by exact arithmetic if needed.
            lower=Q(sum(q*q//r for r in R),q*q)
            goal=1-Q(1,3**W)-Q(1,2**K)
            if lower<goal:assert sum(Q(1,r)for r in R)>=goal
    return sum(len(carrier)+j for j in range(W+1))
for W in range(2,11):
    count=sum(audit(W,K,4*W+24) for K in (2,4,8,12))
    print('Width, padded examples, independently summed rows',W,4*(W+1),count)
assert sum(Q(1,t)for t in [2,3,4,6,8,9,12])-Q(1,2)==Q(77,72)
