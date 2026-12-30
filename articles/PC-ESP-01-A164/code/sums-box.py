"""Exact finite checks for the surface and threefold estimates."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial, prod


def count(k, degrees, H):
    buckets = defaultdict(list)
    power = [tuple(x**e for e in degrees) for x in range(H+1)]
    diag = other = total = 0
    patterns = Counter()
    for x in combinations_with_replacement(range(1,H+1), k):
        m = Counter(x)
        w = factorial(k)//prod(factorial(i) for i in m.values())
        key = tuple(map(sum,zip(*(power[i] for i in x))))
        for y, v in buckets[key]:
            n = Counter(y)
            c = sum((m & n).values())
            assert c < k - len(degrees)
            patterns[c, len(m-n)+len(n-m)] += 2*w*v
            other += 2*w*v
        buckets[key].append((x,w))
        diag += w*w
        total += w
    assert total == H**k
    assert diag + other == sum(sum(v for y,v in rows)**2 for rows in buckets.values())
    print(k, degrees, H, diag, other, sorted(patterns.items()))


if __name__ == '__main__':
    a, b = F(202741,10**6), F(91288,10**6)
    assert 120*a**3>1 and 120*b**2>1
    omega = 3*a + (1-a)*(F(1,3)+b)
    print('threefold upper bound', omega)
    assert omega < F(947,1000)
    for k in range(4,1001):
        s = (k+2)//2
        g = F(s*(k+2-s),k)
        assert g >= F(9,4) and 1-2/g >= F(1,9)
    for k,E,H in [(3,(1,2),15),(3,(1,3),20),(3,(1,5),22),(3,(2,3),35),
                  (4,(1,2,3),12),(4,(1,2,4),12),(5,(1,2,3,4),16),
                  (7,(1,2,3,4,5),13),(7,(2,3,4,5,6),12)]:
        count(k,E,H)
