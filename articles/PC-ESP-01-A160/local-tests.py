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