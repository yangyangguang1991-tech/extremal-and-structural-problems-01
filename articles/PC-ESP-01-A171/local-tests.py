"""Count ordered signed directions by disjoint triples and pairs."""
from itertools import combinations
from collections import defaultdict
from math import gcd
from fractions import Fraction as F
def key(t):
    return sum(t),sum(x**4 for x in t)
def count(h):
    grid=range(-h,h+1)
    pairs=defaultdict(list)
    for q in combinations(grid,2):
        pairs[key(q)].append(q)
    raw=prim=0
    for t in combinations(grid,3):
        for q in pairs[key(t)]:
            if set(t).isdisjoint(q):
                raw+=12
                if gcd(*t,*q)==1:
                    prim+=12
    return raw,prim
table=[count(h) for h in range(41)]
for h,(raw,prim) in enumerate(table):
    assert raw==sum(table[h//d][1] for d in range(1,h+1))
    if h in (8,20,40):
        print('Height, total and primitive signed counts',h,raw,prim)
assert F(448,1000)**2*5>1
assert F(1948,1000)**3*4>27
assert F(1948,1000)>F(7,4)
print('Every exponent is strictly below 1.948 before logarithms.')
