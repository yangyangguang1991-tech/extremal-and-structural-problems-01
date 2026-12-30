"""Construct and check full-grid (3,4) witnesses using only small integer heights."""

import json
from itertools import product
from math import gcd
from pathlib import Path

from independent import evaluate, feature, intrinsic, orbit, require, table


HEIGHTS = {
    "sum3": [(1, 1, 2, 2, 0, 2), (2, 1, 1, 2, 2, 0), (-3, -2, -3, -4, -2, -2)],
    "arity4": [(-2, 0, 2, 0, 2, 2), (0, 3, -3, -3, 0, -3),
               (-1, -1, -2, 0, -1, -1), (3, -2, 3, 3, -1, 2)],
    "sum4": [(0, 1, 1, -1, -1, 0), (-2, -5, -2, 0, -5, -5),
             (4, 4, 0, 1, 4, 4), (-2, 0, 1, 0, 2, 1)],
    "arity5": [(-1, 1, 0, 0, 1, 1), (3, 0, 3, 6, 3, 3),
               (0, -1, 1, 1, 0, 1), (0, 2, 2, -2, -2, 0),
               (-2, -2, -6, -5, -2, -5)],
    "sum5": [(-1, 1, 0, 0, 1, 1), (5, 5, 10, 5, 0, 5),
             (-7, 0, -7, -14, -7, -7), (3, 3, 6, 0, 6, 6),
             (0, -9, -9, 9, 0, -5)],
    "sum6": [(-1, 0, -1, 0, -1, -1), (-1, 0, -1, -1, 1, 0),
             (-4, -8, -4, 0, -4, -4), (-1, 1, 0, 0, 1, 1),
             (4, 4, 0, 4, 0, 4), (3, 3, 6, -3, 3, 0)],
}


def all_outcomes(h):
    """Use row potentials to enumerate all spanning supports at height h."""
    a = [0]*4 + [0] + list(h[:3]) + [0] + list(h[3:])
    columns = set()
    for root, j, k in product(range(3), range(4), range(4)):
        i, l = [r for r in range(3) if r != root]
        p = [0, 0, 0]
        p[i] = a[4*i+j] - a[4*root+j]
        p[l] = a[4*l+k] - a[4*root+k]
        q = [min(a[4*r+c] - p[r] for r in range(3)) for c in range(4)]
        if a[4*root+j] == q[j] and a[4*root+k] == q[k]:
            columns.add(tuple(a[x] - p[x//4] - q[x%4] for x in range(12)))
    return sorted(columns)


def record(heights):
    require(all(len(h) == 6 for h in heights), "Height width")
    require(all(sum(v) == 0 for v in zip(*heights)), "Unbalanced heights")
    g = gcd(*(x for h in heights for x in h))
    families = [all_outcomes([x//g for x in h]) for h in heights]
    sizes = [len(f) for f in families]
    common = list(map(sum, zip(*(f[0] for f in families))))
    blocks = [common] + [[a-b for a, b in zip(row, f[0])]
                         for f in families for row in f[1:]]
    coeffs = []
    for block in blocks:
        c = [block[0]] + [block[x]-block[0] for x in (4, 8, 1, 2, 3)]
        require(all(sum(c[i] for i in feature(3, 4, x)) == block[x] for x in range(12)),
                "Nonadditive score")
        coeffs.extend(c)
    literal = evaluate(3, 4, sizes, coeffs)
    z, loss, masks, tight, distinct = table(3, 4, literal)
    require(distinct and not any(z), "Alice copy or missing cell")
    require(loss == [[list(a) for a in f] for f in families], "Slack mismatch")
    return dict(arity=sizes, coefficients=coeffs, holes=[],
                dimensions=list(intrinsic(masks)[1]), tight=tight, aut=orbit(3, 4, masks)[1])


def main():
    output = {}
    expected = {"sum3": [6, 6, 7], "sum4": [4, 6, 6, 6], "sum5": [4, 4, 4, 6, 6],
                "sum6": [4, 4, 4, 4, 4, 6], "arity4": [4, 4, 4, 8], "arity5": [4, 4, 4, 4, 7]}
    for name, heights in HEIGHTS.items():
        f = record(heights)
        require(f["arity"] == expected[name], "Witness profile")
        output[name] = f
        print(name, f["arity"], f["dimensions"], f["tight"], sum(f["arity"]))
    destination = Path(__file__).resolve().parent / "data" / "attainment.json"
    if destination.is_file():
        require(output == json.loads(destination.read_text(encoding="ascii")), "Witness data")
    return output


if __name__ == "__main__":
    main()
