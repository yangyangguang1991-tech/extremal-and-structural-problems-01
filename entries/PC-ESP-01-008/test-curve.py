"""Test the explicit affine slices in the supplement to Question 008."""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions.")


def field(q):
    if q in (3, 5, 7):
        return lambda x, y: (x+y) % q, lambda x, y: (x*y) % q
    assert q == 8

    def mul(x, y):
        # Polynomial basis, with X^3 + X + 1 irreducible over the binary field.
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 8:
                x ^= 11
        return z

    return lambda x, y: x ^ y, mul


def check(q, s):
    add, mul = field(q)
    assert all(len({mul(x, y) for y in range(q)}) == q for x in range(1, q))
    vectors = []
    for t in range(q):
        row = [t]
        for _ in range(1, s):
            row.append(mul(row[-1], t))
        vectors.append(row)
    total = worst = 0
    for lead in range(s):
        for tail in product(range(q), repeat=s-1-lead):
            counts = [0]*q
            for x in vectors:
                u = x[lead]
                for c, y in zip(tail, x[lead+1:]):
                    u = add(u, mul(c, y))
                counts[u] += 1
            assert sum(counts) == q
            assert max(counts) <= s
            total += q
            worst = max(worst, max(counts))
    assert total == q*(q**s-1)//(q-1) and worst == s
    return total


for q, cap in [(3, 2), (5, 4), (7, 5), (8, 6)]:
    print("field", q, "dimensions 1 through", cap, "hyperplanes",
          sum(check(q, s) for s in range(1, cap+1)))
for d, r in [(2, 1), (3, 12), (7, 7), (7, 8), (8, 7), (8, 8), (12, 3)]:
    k = d+r
    weights = [s for i, h in combinations(range(k), 2)
               for s in range(1, min(d, h-i))
               for _ in combinations(range(i+1, h), s)]
    count = sum(s*comb(k, s+2) for s in range(1, d))
    assert sum(weights) == count
    print("dimension", d, "codimension", r, "T", count)
print("All affine test checks passed.")
