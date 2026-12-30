"""Exact test of the divisor family in the sine tail estimate."""
from fractions import Fraction as F
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions.")

def least(y, q):
    return min(y % q, -y % q)

def examine(m):
    n = m+1
    D = 6**n
    q = D-1
    H = 2**m
    divisors = {2**i * 3**j for i in range(n+1) for j in range(n+1)}
    vertices = {least(d,q) for d in divisors}
    assert D in divisors and 1 in vertices
    assert sum(vertices) <= sum(divisors)-D
    assert sum(divisors) == (2**(n+1)-1)*(3**(n+1)-1)//2
    assert sum(vertices) < 2*q
    for x in vertices:
        assert 0 < 2*x < q and gcd(x,q)==1
        candidates = [least(t*x,q) for t in (2,3)]
        assert any(y in vertices and y != x for y in candidates)
    chosen = set()
    for j in range(m//2+1):
        y = 3**j
        assert y <= H
        while y <= H:
            y *= 2
        assert y <= 2*H and y in divisors and y in vertices
        chosen.add(y)
    assert len(chosen) == m//2+1
    assert 4*H < q
    assert all(H<y<=2*H for y in chosen)
    assert sum(F(H,y) for y in chosen) >= F(len(chosen),2)
    return len(vertices), len(chosen)

total = 0
for m in range(2,49):
    count, labels = examine(m)
    total += count
    if m in (2,4,8,16,32,48):
        print("m",m,"vertices",count,"witness labels",labels)
print("families",47,"rows",total)
