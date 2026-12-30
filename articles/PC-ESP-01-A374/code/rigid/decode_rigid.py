"""Recover integer Bell coefficients for one record of the rigid-family stream."""
import argparse
from itertools import combinations, permutations, islice
import json
from math import gcd, prod
from pathlib import Path


def determinant(columns):
    n = len(columns)
    result = 0
    for p in permutations(range(n)):
        sign = (-1) ** sum(x > y for i, x in enumerate(p) for y in p[i + 1:])
        result += sign * prod(c[j] for c, j in zip(columns, p))
    return result


def slack(height, mask, free, grid):
    # Recover H + r_i + c_j from the zero contacts.
    h = [0] * 12
    for x, v in zip(free, height):
        h[x] = v
    rows, cols = {0: 0}, {}
    for _ in range(7):
        for x in range(12):
            if mask & (1 << x):
                i, j = divmod(x, 4)
                if i in rows:
                    cols[j] = -rows[i] - h[x]
                if j in cols:
                    rows[i] = -cols[j] - h[x]
    s = [v + rows[x // 4] + cols[x % 4] for x, v in enumerate(h)]
    if min(s[x] for x in grid) < 0 or sum(1 << x for x in grid if s[x] == 0) != mask:
        raise ValueError("Bad contact mask")
    return s


def additive(table):
    out = [table[0]] + [table[i] - table[0] for i in (4, 8, 1, 2, 3)]
    for x, c in enumerate(table):
        i, j = divmod(x, 4)
        if c != table[4*i] + table[j] - table[0]:
            raise ValueError("Nonadditive coefficient")
    return out


def free_positions(grid):
    components = [{i} for i in range(7)]
    result = []
    for x in grid:
        i, j = divmod(x, 4)
        if j+3 in components[i]:
            result.append(x)
        else:
            joined = components[i] | components[j+3]
            for v in joined:
                components[v] = joined
    return result


def decode(dictionary, record):
    bits, m, *ids = record
    if len(ids) != m or len(set(ids)) != m:
        raise ValueError("Bad record")
    grid = [i for i in range(12) if bits & (1 << i)]
    free = free_positions(grid)
    rows = iter(dictionary.read_text(encoding="ascii").splitlines())
    for _ in range(int(next(rows))):
        mask, s, n, blocks, group = map(int, next(rows).split())
        lines = [list(map(int, next(rows).split())) for _ in range(n)]
        entries = [list(map(int, next(rows).split())) for _ in range(blocks)]
        if mask == bits:
            break
        for _ in range(group):
            next(rows)
    else:
        raise ValueError("Unknown contact grid")
    columns, masks = [], []
    for j in ids:
        if not 0 <= j < blocks:
            raise ValueError("Bad family index")
        i, neg, k, copied, *row = entries[j]
        columns.append([(-1)**neg*x for x in lines[i]])
        masks.append(row[:k])
    for pivots in combinations(range(6-s),m-1):
        a = [[c[i] for i in pivots] for c in columns]
        cofactor = [(-1)**i * determinant(a[:i] + a[i+1:]) for i in range(m)]
        if any(cofactor):
            break
    else:
        raise ValueError("Insufficient rank")
    if max(cofactor) < 0:
        cofactor = [-x for x in cofactor]
    if min(cofactor) <= 0:
        raise ValueError("Not a positive circuit")
    weights = [x // gcd(*cofactor) for x in cofactor]
    if any(sum(x*y for x,y in zip(row,weights)) for row in zip(*columns)):
        raise ValueError("Nonzero height sum")
    families = []
    for vector, w, cells in zip(columns, weights, masks):
        family = [slack([w * v for v in vector], cell, free, grid) for cell in cells]
        if any(min(row[x] for row in family) != 0 for x in grid):
            raise ValueError("Missing tight completion")
        families.append(family)
    for x in set(range(12)) - set(grid):
        if sum(min(row[x] for row in family) for family in families) <= 0:
            raise ValueError("Invalid missing-cell slack")
    base = additive([sum(f[0][i] for f in families) for i in range(12)])
    delta = [[additive([x-y for x, y in zip(row, family[0])])
              for row in family[1:]] for family in families]
    arities = list(map(len, families))
    tight = sum(prod(sum(row[x] == 0 for row in f) for f in families)
                for x in grid)
    return dict(codes=list(record), weights=weights, arities=arities, constant=base,
                increments=delta, words=12*prod(arities), tight=tight)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dictionary", type=Path)
    parser.add_argument("stream", type=Path)
    parser.add_argument("index", type=int, help="zero-based record number")
    args = parser.parse_args()
    if args.index < 0:
        raise ValueError("Negative index")
    with args.stream.open("r", encoding="ascii") as f:
        line = next(islice(f, args.index, args.index+1))
        print(json.dumps(decode(args.dictionary, list(map(int,line.split()))), indent=2))
