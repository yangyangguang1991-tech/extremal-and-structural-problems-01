"""Independent verification of the uniform finite bound in A173."""
from fractions import Fraction as F
from math import comb, factorial, prod
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions.")


def det(entries, size):
    result = 0
    for p in permutations(range(size)):
        inv = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        result += (-1)**inv * prod(entries[i + v] for i, v in enumerate(p))
    return result


def tests(k, t, e):
    s = k // 2
    b = s + 1
    n = b*t + e
    weights = [i*n//b for i in range(1-k%2, b)]
    assert t >= k+1 and all(v-u > k for u, v in zip(weights, weights[1:]))
    moment = [sum(comb(w, j) for w in weights)*factorial(j)
              *comb(n-j, k-j)*factorial(k-j) for j in range(k+1)]
    # Multiply the polynomial by each linear factor in turn via its action
    # on the functional. The loop doubles each interior factor.
    a = moment[k%2:]
    for i in range(1, b):
        for _ in range(2):
            a = [b*y-i*x for x, y in zip(a, a[1:])]
    assert len(a) == 1
    yield k, -a[0]
    sub = [x-y for x, y in zip(moment, moment[1:])]
    pairs = ((moment, s+1), (sub[1:], s)) if k % 2 else ((moment[1:], s), (sub, s))
    for values, cap in pairs:
        for j in range(1, cap+1):
            yield k*j, det(values, j)


def verify(r, cutoff):
    k = r + 1
    b = k//2 + 1
    count = 0
    assert cutoff <= 5*r*r
    for e in range(b):
        t = (cutoff-e+b-1)//b
        assert b*(t-1)+e < cutoff <= b*t+e
        data = [list(tests(k, t+j, e)) for j in range(k*b+1)]
        for column, (degree, _) in enumerate(data[0]):
            for order in range(degree+1):
                value = sum((-1)**(order-j)*comb(order, j)*data[j][column][1]
                            for j in range(order+1))
                assert value > 0 if order == 0 else value >= 0
                count += 1
    print("r", r, "sufficient N", cutoff, "residues", b, "differences", count)
    return count


def constants():
    assert F(9, 100)-F(1, 110) > F(809, 10000) > F(2, 25)*(1+F(1, 4**11))
    assert F(14, 100)**2 < F(1, 50) and F(10, 100)**2 > F(1, 110)
    assert F(8, 100) > F(22, 7)/42
    assert 21*F(6, 605) < F(13, 60) < F(7, 50)*F(156, 100)
    assert F(157, 100)-(F(11, 7)**3)/(6*21**2) > F(156, 100)
    assert 3*F(50, 605)+F(50, 605)**2 < F(51, 100)**2
    assert F(2, 5)*F(151, 100)**2 < 1


if __name__ == "__main__":
    constants()
    bounds = [8, 15, 18, 38, 50, 112, 149, 296, 401]
    print("Verified constants and", sum(verify(i, n) for i, n in enumerate(bounds, 2)),
          "exact difference conditions.")
