"""A bordered-rank test of the three arrays, independent of the kernel calculation.
Run with Python 3.10+ in the article directory. No external packages are needed.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import comb
import re

if not __debug__:
    raise RuntimeError("Enable assertions for the finite tests.")


def experiment(q, matrix, expected):
    n = len(matrix)
    s = n // 2
    sites = range(n)
    assert all(len(row) == n and not row[i] for i, row in enumerate(matrix))
    assert all(matrix[i][j] == matrix[j][i] in range(q) for i in sites for j in sites)

    def product(a, b):
        if q == 3:
            return a * b % 3
        v = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
        return v ^ 7 if v & 4 else v

    def minus(a, b):
        return (a-b) % 3 if q == 3 else a ^ b

    mul = [[product(a, b) for b in range(q)] for a in range(q)]
    sub = [[minus(a, b) for b in range(q)] for a in range(q)]

    def rank(rows):
        piv = {}
        for row in rows:
            while any(row):
                idx = next(i for i, a in enumerate(row) if a)
                if idx not in piv:
                    piv[idx] = row
                    break
                old = piv[idx]
                left, right = mul[old[idx]], mul[row[idx]]
                row = [sub[left[a]][right[b]] for a, b in zip(row, old)]
        return len(piv)

    counts = Counter()
    cut_count = 0
    failures = Counter()
    for retained in range(s, s+3):
        for side in combinations(sites, retained):
            rest = [k for k in sites if k not in side]
            C = [[matrix[k][j] for j in side] for k in rest]
            r = rank(C)
            dimension = retained-r
            assert dimension == (0, 1, 3)[retained-s]
            counts[retained] += 1
            if dimension <= 1:
                continue
            bad = []
            for mask in range(1, 1 << (retained-1)):
                D = {i for k, i in enumerate(side) if mask >> k & 1}
                upper = [[sub[matrix[i][j] if i in D else 0][matrix[i][j] if j in D else 0]
                          for j in side] + [matrix[i][k] for k in rest] for i in side]
                diff = rank(upper + [row + [0]*len(rest) for row in C])-2*r
                assert diff in (0, 2)
                cut_count += 1
                if diff == 0:
                    bad.append(D)
                    assert min(len(D), retained-len(D)) > 1
            if q == 3 and side == (1,2,3,4,5,6):
                assert bad == [{1,4,5}]
            failures[len(bad)] += 1
    assert counts == {k: comb(n,k) for k in (s,s+1,s+2)}
    assert cut_count == comb(n,s+2)*(2**(s+1)-1)
    assert dict(failures) == expected
    print("Field", q, "sites", n, "subsets", dict(sorted(counts.items())),
          "cuts", cut_count, "separating cuts per subset", dict(sorted(failures.items())))


def main():
    source = Path(__file__).with_name("paper.md").read_text("utf-8-sig")
    rows = re.findall(r"\\mathtt\{([0-3]{9})\}", source)
    assert len(rows) == 18
    experiment(3, [list(map(int,t)) for t in rows[::2]], {0:72, 1:12})
    experiment(4, [list(map(int,t)) for t in rows[1::2]], {0:84})
    label, = re.findall(r"\\mathtt\{([0-3]{11})\}", source)
    row = list(map(int, label))
    experiment(4, [row[-i:]+row[:-i] for i in range(11)], {0:154, 1:143, 3:33})


if __name__ == "__main__":
    main()
