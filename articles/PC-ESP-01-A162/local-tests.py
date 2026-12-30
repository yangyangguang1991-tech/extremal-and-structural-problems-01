from collections import Counter
from itertools import combinations_with_replacement as lists
from math import prod, factorial
def mult(x):
    return factorial(len(x)) // prod(factorial(n) for n in Counter(x).values())
def neg(x):
    return tuple(sorted(-v for v in x))
c = 0
a = {}
for x in lists(range(1,9),4):
    key = tuple(sum(t**j for t in x) for j in [1,2,3])
    for y in a.setdefault(key,[]):
        ds = {abs(prod(s-t for s in x)) for t in y} | {abs(prod(s-t for s in y)) for t in x}
        assert len(ds)==1 and 0 not in ds
        c += 2*mult(x)*mult(y)
    a[key].append(x)
d=0
for z in lists(range(-5,6),6):
    if sum(z) or sum(v**3 for v in z) or z==neg(z): continue
    assert not any(-v in z for v in z if v) and z.count(0)<2
    d+=mult(z)
assert (c,d)==(288,120)
print('Ordered unequal pairs',c,'and unpaired sextuples',d)
from fractions import Fraction as Q
for k in range(4,161):
    s=(k+2)//2; t=k+2-s
    g=Q(s*t,k); tau=2/g
    assert g>=Q(9,4)
    # All vertices of tau <= lambda <= tau + mu, 0 <= mu <= 1.
    for ell in range(k+2):
        for lam,mu in [(tau,0),(tau,1),(tau+1,1)]:
            G=g*lam if ell<2 else 2*lam+(s-2)*mu
            b=ell+G-ell*lam if ell<s else ell
            assert b-(1+lam)>=1-tau
print('rank bounds verified at vertices through k=160')
