"""Recover integer Bell coefficients for one record of the one-plane stream."""
import argparse
from itertools import combinations, permutations
import json
from math import gcd, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if not (HERE / "local_rays.py").is_file():
    sys.path.insert(0, str(HERE.parent))
import local_rays as lr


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


def parse(dictionary):
    source = iter(dictionary.read_text(encoding="ascii").splitlines())
    def read():
        return tuple(map(int, next(source).split()))
    planes = []
    for _ in range(5):
        mask, dim, nc, ng, n, nf, np = read()
        free = read()
        grid = [x for x in range(12) if mask & (1 << x)]
        for _ in range(nc):
            read()
        lines = [read() for _ in range(n)]
        families = [read() for _ in range(nf)]
        for _ in range(ng):
            read()
        for _ in range(np):
            q = read()
            planes.append((mask,grid,free,lines,families,q[:dim],q[dim:2*dim]))
    return planes


def flexible_family(bits, grid, free, height, u, v, index):
    edges = set(divmod(x, 4) for x in grid)
    coords = [divmod(x, 4) for x in free]
    tables = lr.families(edges, coords, height)
    masks = lr.cycles(edges, coords)
    valid = []
    for n in range(2, min(len(tables),6) + 1):
        for cells in combinations(sorted(tables), n):
            union = 0
            for c in cells:
                union |= c
            if union != bits:
                continue
            active = [r for r, z in masks.items() if any(c & z == z for c in cells)]
            if lr.rank(active) != len(free) - 2:
                continue
            if any(sum(x*y for x,y in zip(r, w)) for r in active for w in (u,v)):
                continue
            valid.append(cells)
    return valid[index]


def decode(planes, record):
    if len(record) != 8:
        raise ValueError("Expected an eight-byte record")
    index, m = record[:2]
    bits, grid, free, lines, entries, u, v = planes[index]
    ids = record[2:m+1]
    if not (4 <= m <= 6 and all(x == 255 for x in record[m+1:7])):
        raise ValueError("Bad arity or padding")
    columns = [u, v]
    masks = []
    for i in ids:
        line, neg, q, _, *values = entries[i]
        columns.append(tuple((-1)**neg*x for x in lines[line]))
        masks.append(values[:q])
    for pivots in combinations(range(len(free)),m):
        a = [[c[i] for i in pivots] for c in columns]
        cofactor = [(-1)**i * determinant(a[:i] + a[i+1:]) for i in range(m+1)]
        if any(cofactor):
            break
    else:
        raise ValueError("Not enough independent columns")
    if cofactor[2] < 0:
        cofactor = [-x for x in cofactor]
    if min(cofactor[2:]) <= 0 or not any(cofactor[:2]):
        raise ValueError("Bad relation signs")
    c = [x // gcd(*cofactor) for x in cofactor]
    if any(sum(x*y for x,y in zip(row,c)) for row in zip(*columns)):
        raise ValueError("Nonzero height sum")
    h = tuple(c[0]*x+c[1]*y for x,y in zip(u,v))
    heights = [tuple(w*x for x in vector)
               for w,vector in zip(c[2:],columns[2:])] + [h]
    masks.append(flexible_family(bits,grid,free,h,u,v,record[-1]))
    scale = gcd(*(x for vector in heights for x in vector))
    heights = [tuple(x//scale for x in vector) for vector in heights]
    families = []
    for vector, cells in zip(heights, masks):
        family = [slack(vector, cell, free, grid) for cell in cells]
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
    return dict(codes=list(record), heights=heights, arities=arities, constant=base,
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
        f.seek(8 * args.index)
        print(json.dumps(decode(parse(args.dictionary), f.read(8)), indent=2))
