"""Paired multipliers in codimension six. Finite tests only. CPython 3.12."""
from itertools import combinations
from collections import Counter
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def test(b, h, alpha, dual):
    k = b + 6
    L, R = b + 3, b + 4
    m = [None] + [y - j for j, y in enumerate(h, 1)]
    u = sum(z < b for z in m[1:])
    c = [None] + [b + j - 3 + int(alpha == j) for j in range(1, 7)]
    shift = {}
    for j in range(1, min(4, u) + 1):
        shift[j] = sum(c[1:j])
    kind = 'short'
    if u >= 5:
        if m[4] == b - 1:
            kind = 'pair45'
            assert (h[3], h[4]) == (L, R)
            for j in range(1, 5):
                shift[j] -= int(dual)
            shift[5] = shift[4] + b
            if u == 6:
                shift[6] = 5*b
        else:
            assert m[4] <= b - 2
            for j in range(1, 5):
                shift[j] -= j - 1
            shift[5] = 4*b - 3 - int(alpha == 5)
            kind = 'separate'
            if u == 6:
                shift[6] = 5*b
                if (h[4], h[5]) == (L, R):
                    kind = 'pair56'
                    shift[5] = 4*b
                elif h[5] == L:
                    kind = 'swap'
                    shift[5], shift[6] = 5*b, 4*b - 3 - int(alpha == 6)
    # Check admissibility from the actual column positions.
    table = {h[j-1]: shift[j] for j in shift}
    for col, ex in table.items():
        low = b*max(0, col-b-1) - int(dual and col <= b)
        assert low <= ex <= (4*b if col == L else 5*b)
        if dual:
            assert ex + b - (col - 1) >= 0
    if L in table and R in table:
        assert table[R] == table[L] + b
    # All degree intervals are tested, including values absent in actual slices.
    seen = {}
    for j in range(1, u+1):
        for e in range(b - m[j], c[j]+1):
            key = e + shift[j]
            assert key >= 0
            if u <= 4:
                assert key < b*u
            if u == 5:
                assert key < 5*b + int(not dual)
            if key in seen:
                old = seen[key]
                assert h[old-1] == L and h[j-1] == R
            seen[key] = j
    return kind, u


def rank(vectors, p):
    pivots = {}
    for row in vectors:
        v = row[:]
        for i in range(len(v)):
            if v[i] % p == 0:
                continue
            if i not in pivots:
                mult = pow(v[i], -1, p)
                pivots[i] = [x * mult % p for x in v[i:]]
                break
            v[i:] = [(x-v[i]*y) % p for x, y in zip(v[i:], pivots[i])]
    return len(pivots)


def common(b, dual):
    """One coefficient list across the tight family. No monomial choices here."""
    rng = Random(38540 + b + 20*dual)
    p = 1000000007
    L = b + 3
    W = {z: {i: rng.randrange(1,p) for i in range(
            max(0, z-b-1)*b - int(dual and z <= b),
            (4*b if z == L else 5*b)+1)}
         for z in range(1, b+7) if z != L+1}
    W[L+1] = {i+b:c for i,c in W[L].items()}
    for alpha in range(6):
        vectors = {}
        for j in range(1,6):
            for e in range(1,b+j-2+int(j==alpha)):
                z = b-1+j
                key = (L, e+b) if z == L+1 else (z,e)
                col = [W[z].get(idx-e,0) for idx in range(5*b+int(not dual))]
                if key in vectors:
                    assert col == vectors[key]
                vectors[key] = col
        assert rank(vectors.values(),p) == len(vectors)
    return 6


def main():
    counts = Counter()
    for b in range(6,13):
        for h in combinations(range(1,b+7),6):
            for dual in (False,True):
                # Zero means no exceptional first entry. Even impossible
                # choices are included to test a superset of the patterns.
                for alpha in range(7):
                    kind,u = test(b,h,alpha,dual)
                    counts[kind] += 1
    assert sum(counts.values()) == sum(comb(b+6,6)*14 for b in range(6,13))
    print("Pattern tests",sum(counts.values()),sorted(counts.items()))
    print("Common multiplier rank tests",
          sum(common(b,dual) for b in (6,7,11,16) for dual in (False,True)))


if __name__ == "__main__":
    main()
