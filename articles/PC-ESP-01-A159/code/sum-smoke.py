"""Exact small-box checks for the product reductions in the equal-sums notes."""
from collections import defaultdict
from itertools import product
from math import factorial, gcd, prod


def polynomial(roots):
    coeffs = [1]
    for x in roots:
        coeffs = [a - x*b for a, b in zip(coeffs + [0], [0] + coeffs)]
    return coeffs


def differences(k, d, H):
    m = k - d
    classes = defaultdict(list)
    for x in product(range(1, H+1), repeat=k):
        signature = tuple(sum(z**j for z in x) for j in range(1, k+1) if j != m)
        classes[signature].append(x)
    total = 0
    for lists in classes.values():
        for x in lists:
            for y in lists:
                if sorted(x) == sorted(y):
                    continue
                total += 1
                diff = [a-b for a,b in zip(polynomial(x), polynomial(y))]
                a = diff[m]
                assert a and not any(diff[:m])
                assert m*a == sum(z**m for z in y)-sum(z**m for z in x)
                C = gcd(*diff)
                assert (factorial(k)*C) % a == 0
                u, v = list(x), list(y)
                for z in x:
                    if z in v:
                        u.remove(z)
                        v.remove(z)
                assert k - len(u) <= d and not set(u).intersection(v)
                for s, t in [(u,v), (v,u)]:
                    for z in s:
                        P = prod(abs(z-w) for w in t)
                        assert P > 0 and P % C == 0
                        if k-len(u) == d:
                            assert P == abs(a)
    print('degree', k, 'omitted', m, 'height', H, 'ordered off-diagonal', total)
    return total


def odd(k, H):
    total = zeros = 0
    for z in product(range(-H,H+1), repeat=2*k+2):
        if sum(z) or any(sum(x**j for x in z) for j in range(3, 2*k, 2)):
            continue
        c = polynomial(z)
        assert not any(c[1:-2:2])
        if sorted(z) == sorted(-x for x in z):
            assert c[-2] == 0
            continue
        total += 1
        zeros += int(0 in z)
        assert c[-2] and z.count(0) <= 1
        assert all(prod(abs(v+w) for j,w in enumerate(z) if j!=i)==abs(c[-2])
                   for i,v in enumerate(z))
    print('odd orders', k, 'height', H, 'unpaired', total, 'with a zero', zeros)
    return total, zeros


if __name__ == '__main__':
    counts = [differences(k, d, H) for k,H in [(2,18),(3,12),(4,8)]
              for d in range(k)]
    assert any(counts) and counts[2] and counts[5]
    assert odd(1,3)[1]
    assert odd(2,5)[0]
