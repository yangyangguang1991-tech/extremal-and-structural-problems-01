"""Exact small-box checks for the product reductions in the equal-sums notes."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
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


def check_lower_omission():
    """Count ordered pairs by sorting each multiset only once."""
    def multiplicity(values):
        return 24 // prod(factorial(s) for s in Counter(values).values())

    classes = defaultdict(list)
    for row in combinations_with_replacement(range(1, 33), 4):
        key = tuple(sum(x**j for x in row) for j in (1, 2, 4))
        classes[key].append(row)
    total = 0
    example = False
    for group in classes.values():
        for x, y in combinations(group, 2):
            assert not set(x).intersection(y)
            total += 2 * multiplicity(x) * multiplicity(y)
            diff = [b-a for a, b in zip(polynomial(x), polynomial(y))]
            a, content = diff[3], gcd(*diff)
            assert not any(diff[:3]) and a
            assert 3*a == sum(t**3 for t in x) - sum(t**3 for t in y)
            assert 24*content % abs(a) == 0
            for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
                if content % p == 0:
                    assert sorted(t % p for t in x) == sorted(t % p for t in y)
            if x == (1, 9, 18, 23) and y == (2, 7, 21, 21):
                assert a == -48 and content == 48
                example = True
    assert example and total == 24480
    print('degree 4 omitted 3 height 32 ordered off-diagonal', total)


if __name__ == '__main__':
    counts = [differences(k, d, H) for k,H in [(2,18),(3,12),(4,8)]
              for d in range(k)]
    assert any(counts) and counts[2] and counts[5]
    assert odd(1,3)[1]
    assert odd(2,5)[0]
    check_lower_omission()
