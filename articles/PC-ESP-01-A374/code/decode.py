"""Reconstruct integer Bell scores from tight-set keys and check the census."""

import argparse
from collections import Counter
from functools import lru_cache
import json
import sys
from math import gcd, prod
from pathlib import Path

import independent as checks
from independent import require
from local_rays import GRID, free_positions
from three import basis, complement

DATA = Path(__file__).resolve().parent / "data"


@lru_cache(None)
def frame(T):
    free = free_positions({(i, j) for i, j in GRID if T & (1 << (4*i+j))})
    require(free is not None, "Disconnected grid")
    return [tuple(int((i, j) == divmod(x, 4)) for i, j in free) for x in range(12)]


def subtract(a, b):
    return tuple(x-y for x, y in zip(a, b))


@lru_cache(None)
def interpolation(T, mask):
    """Fit the affine correction on a tree. Retain the residual map at all cells."""
    require(mask and mask & T == mask, "Invalid contact")
    H = frame(T)
    p = {0: (0,)*len(H[0])}
    while len(p) < 7:
        n = len(p)
        for x in range(12):
            if mask & (1 << x):
                i, j = x//4, 3 + x%4
                if i in p and j not in p:
                    p[j] = subtract(H[x], p[i])
                if j in p and i not in p:
                    p[i] = subtract(H[x], p[j])
        require(len(p) > n, "Disconnected contact graph")
    return tuple(subtract(subtract(H[x], p[x//4]), p[3 + x%4]) for x in range(12))


@lru_cache(None)
def constraints(T, block):
    require(len(block) >= 2 and tuple(sorted(set(block))) == block, "Unreduced setting")
    covered = 0
    rows = []
    for mask in block:
        covered |= mask
        for x, row in enumerate(interpolation(T, mask)):
            if mask & (1 << x) and any(row):
                rows.append(row)
    require(covered == T, "Incomplete coverage")
    return basis(rows)


@lru_cache(None)
def relation(a, b, c, d):
    zero = (0,)*d
    ns = basis([r + zero for r in a] + [zero + r for r in b] + [r + r for r in c])
    require(len(ns) == 2*d-1, "Wrong dimension for the vanishing scores")
    z, = complement(ns, 2*d)
    h1, h2 = z[:d], z[d:]
    h3 = tuple(-x-y for x, y in zip(h1, h2))
    require(all(any(v) for v in (h1, h2, h3)), "Inactive component")
    return h1, h2, h3


@lru_cache(maxsize=32768)
def column(T, mask, h):
    values = tuple(sum(a*b for a, b in zip(row, h)) for row in interpolation(T, mask))
    zeros = sum(1 << x for x, v in enumerate(values) if not v) & T
    require(zeros == mask, "Incorrect zero set")
    signs = {v > 0 for x, v in enumerate(values) if v and T & (1 << x)}
    require(len(signs) == 1, "Inconsistent column signs")
    return values, next(iter(signs))


@lru_cache(65536)
def general_relation(normals, d):
    """Find the one-dimensional kernel of addition in local bases."""
    if len(normals) == 3:
        return relation(*normals, d)
    spaces = [complement(n, d) for n in normals]
    vectors = [r for u in spaces for r in u]
    equations = basis(zip(*vectors))
    require(len(equations) == len(vectors)-1, "Wrong dimension for the vanishing scores")
    weights, = complement(equations, len(vectors))
    h = []
    p = 0
    for u in spaces:
        v = tuple(sum(weights[p+i]*r[j] for i, r in enumerate(u)) for j in range(d))
        require(any(v), "Inactive component")
        h.append(v)
        p += len(u)
    g = gcd(*(x for v in h for x in v))
    return tuple(tuple(x//g for x in v) for v in h)


def decode(T, blocks, profile):
    d = len(frame(T)[0])
    normals = [constraints(T, b) for b in blocks]
    dims = [d-len(n) for n in normals]
    require(sorted(dims) == list(profile), "Incorrect dimension profile")
    h = general_relation(tuple(normals), d)
    families, signs = [], set()
    for block, v in zip(blocks, h):
        cols, orientations = zip(*(column(T, m, v) for m in block))
        signs.update(orientations)
        families.append(cols)
    require(len(signs) == 1, "Inconsistent orientation")
    if not next(iter(signs)):
        families = [[tuple(-x for x in col) for col in group] for group in families]
    missing = [x for x in range(12) if not T & (1 << x)]
    for x in missing:
        require(sum(min(c[x] for c in g) for g in families) > 0, "Invalid omitted cell")
    base = tuple(map(sum, zip(*(g[0] for g in families))))
    all_blocks = [base] + [subtract(c, g[0]) for g in families for c in g[1:]]
    coefficients = []
    for values in all_blocks:
        coefficients.extend([values[0]] + [values[x]-values[0] for x in (4, 8, 1, 2, 3)])
    require(gcd(*coefficients) == 1, "Nonprimitive score")
    tight = sum(prod(sum((m >> i) & 1 for m in block) for block in blocks) for i in range(12))
    return dict(arity=list(map(len, blocks)), coefficients=coefficients,
                holes=missing, dimensions=dims, tight=tight)


def read(file):
    for i, line in enumerate(file, 1):
        data = iter(map(int, line.split()))
        T, digits = next(data), next(data)
        profile = tuple(map(int, str(digits)))
        require(0 < T < 4096 and 2 <= len(profile) <= 7, "Invalid record")
        groups = []
        for _ in profile:
            n = next(data)
            require(2 <= n <= 10, "Bad arity")
            groups.append(tuple(next(data) for _ in range(n)))
        require(next(data, None) is None, "Trailing fields")
        yield i, T, tuple(groups), profile


def validate(f):
    counts = Counter()
    seen = set()
    m = None
    for i, T, blocks, profile in read(f):
        if m is None:
            m = len(profile)
        require(m in (2, 3) and len(profile) == m, "Use --record for larger or mixed catalogues")
        rec = decode(T, blocks, profile)
        sizes = rec["arity"]
        data = checks.evaluate(3, 4, sizes, rec["coefficients"])
        distinct = (len({tuple(data[j:j+4]) for j in (0, 4, 8)}) == 3
                    and len({tuple(data[j::4]) for j in range(4)}) == 4)
        key, _ = checks.orbit(3, 4, blocks)
        require(key not in seen, "Repeated physical class")
        seen.add(key)
        counts[m, len(rec["holes"]), profile, tuple(sorted(sizes)), int(distinct)] += 1
    require(m is not None, "Empty stream")
    expected = {k: v for k, v in checks.census().items() if k[0] == m}
    require(counts == expected and len(seen) == {2: 5, 3: 70239}[m], "Mixed census")
    print("PASS", len(seen), "distinct facets on", m, "settings and", len(counts), "profile counts")


def compare_higher(f):
    profiles = {tuple(map(int, p)) for p in ("1113", "1114", "1123", "11113")}
    counts = {}
    for line in f:
        n, holes, digits, *sizes, distinct, total = map(int, line.split())
        dims = tuple(map(int, str(digits)))
        key = n, holes, dims, tuple(sizes), distinct
        require(key not in counts, "Repeated cell in higher census")
        counts[key] = total
    expected = {k: v for k, v in checks.census().items() if k[2] in profiles}
    require(counts == expected, "Incorrect higher profile census")
    print("PASS", sum(counts.values()), "facets in", len(counts), "higher profile cells")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", type=Path, nargs="?", default=DATA / "triples.txt")
    ap.add_argument("--record", type=int, help="decode one record by its one-based line number")
    ap.add_argument("--higher", action="store_true", help="check the output of higher --counts")
    args = ap.parse_args()
    if args.record is not None and (args.record < 1 or args.higher):
        ap.error("Use a positive record number without --higher")
    with (sys.stdin if args.file == Path("-") else args.file.open(encoding="ascii")) as f:
        if args.higher:
            compare_higher(f)
        elif args.record is None:
            validate(f)
        else:
            for i, line in enumerate(f, 1):
                if i == args.record:
                    _, T, blocks, profile = next(read([line]))
                    record = decode(T, blocks, profile)
                    data = checks.evaluate(3, 4, record["arity"], record["coefficients"])
                    _, _, masks, tight, _ = checks.table(3, 4, data)
                    require((blocks, record["tight"]) == (masks, tight), "Direct score check")
                    print(json.dumps(record))
                    return
            ap.error("Record number out of range")


if __name__ == "__main__":
    main()
