"""Recover integer Bell coefficients for one record of the seven-setting stream."""
import argparse
from itertools import permutations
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


def slack(height, mask):
    # Recover H + r_i + c_j from the zero contacts.
    h = [0] * 12
    for x, v in zip((5, 6, 7, 9, 10, 11), height):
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
    if min(s) < 0 or sum(1 << i for i, v in enumerate(s) if v == 0) != mask:
        raise ValueError("Bad contact mask")
    return s


def additive(table):
    out = [table[0]] + [table[i] - table[0] for i in (4, 8, 1, 2, 3)]
    for x, c in enumerate(table):
        i, j = divmod(x, 4)
        if c != table[4*i] + table[j] - table[0]:
            raise ValueError("Nonadditive coefficient")
    return out


def decode(dictionary, record):
    if len(record) != 7 or len({c // 2 for c in record}) != 7:
        raise ValueError("Expected seven distinct ray indices")
    lines = dictionary.read_text(encoding="ascii").splitlines()
    columns, masks = [], []
    for code in record:
        if code >= 186:
            raise ValueError("Bad dictionary index")
        r = list(map(int, lines[code // 2].split()))
        sign = (-1) ** (code % 2)
        columns.append([sign * x for x in r[:6]])
        j = 6 if sign == 1 else 7 + r[6]
        masks.append(r[j+1:j+1+r[j]])
    cofactor = [(-1) ** i * determinant(columns[:i] + columns[i+1:]) for i in range(7)]
    if max(cofactor) < 0:
        cofactor = [-x for x in cofactor]
    if min(cofactor) <= 0:
        raise ValueError("Not a positive circuit")
    weights = [x // gcd(*cofactor) for x in cofactor]
    families = []
    for vector, w, cells in zip(columns, weights, masks):
        family = [slack([w * v for v in vector], m) for m in cells]
        if any(min(tied) != 0 for tied in zip(*family)):
            raise ValueError("Missing tight completion")
        families.append(family)
    base = additive([sum(f[0][i] for f in families) for i in range(12)])
    delta = [[additive([x-y for x, y in zip(row, family[0])])
              for row in family[1:]] for family in families]
    arities = list(map(len, families))
    tight = sum(prod(sum(row[x] == 0 for row in f) for f in families)
                for x in range(12))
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
    with args.stream.open("rb") as f:
        f.seek(7 * args.index)
        print(json.dumps(decode(args.dictionary, f.read(7)), indent=2))
