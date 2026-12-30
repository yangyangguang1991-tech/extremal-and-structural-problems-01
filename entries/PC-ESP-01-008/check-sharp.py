"""Independent finite checks for the projective separation construction.

Requires Python 3.10 or later and only the standard library.
Run with python check-sharp.py. The checks raise exceptions on failure.
"""
from collections import Counter
from itertools import combinations, product
from math import lcm


def require(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def placements(d, r, pivots, stats):
    """List possible unknown contributions before testing any decoding target."""
    k = d+r
    cols = tuple(h for h in range(1, k+1) if h not in pivots)
    u = pivots[-1]-d
    stats["patterns"] += 1
    stats["prefix length >= 2"] += u >= 2
    # Map power to (row, column, subset size, excess over restricted rank).
    # All ranks allowed by the dimensions and the number of nonpivots
    # are included, whether or not the tested column would be constant.
    good = [[] for _ in range(d*r+d)]
    full = [[] for _ in range(d*r+d)]
    for t, i in enumerate(pivots, 1):
        for h in cols:
            if h <= i:
                continue
            n = sum(i < v < h for v in pivots)
            width = h-i-1
            for s in range(min(width, d-1)+1):
                g = max(h-d, h-i-s)
                if not 1 <= g <= r:
                    continue
                point = s+d*(g-1)
                if i == 1 and g != 1 and s != d-1:
                    point -= d-1
                require(point >= 0, pivots, i, h, s)
                require(point+k-i-s+1 <= (d+1)*r, "cost", pivots, i, h)
                for rank in range(max(0, s-width+n), min(s, n)+1):
                    power = point+(d-t-rank)
                    item = t, h, s, s-rank
                    full[power].append(item)
                    if rank == s:
                        good[power].append(item)
                    stats["rank cases"] += 1
    if u >= 2:
        a, b = d*(u-1)+1, d*u-1
        power = b if pivots[0] == 1 else a
        require(not good[power], "auxiliary", d, r, pivots, good[power])
        if a != b:
            stats["lower slot obstructed alone"] += bool(good[a])
            stats["upper slot obstructed alone"] += bool(good[b])
    # Reconstruction order, generated without the claimed degree formula.
    targets = [(t, h) for t in range(d-1, 0, -1)
               for h in cols[:u] if pivots[t-1] < h]
    targets += [(t, h) for h in cols[u:] for t in range(d, 0, -1)]
    remaining = set(targets)
    for t, h in targets:
        i = pivots[t-1]
        n = sum(i < v < h for v in pivots)
        j = cols.index(h)+1
        if j <= u:
            base = max(h-d, j-(i-t))
            z = d*(base-1) if i == 1 and base >= 2 else d*base-t
            require(z < d*u, "prefix boundary", pivots, t, h, z)
            table = good if u >= 2 else full
        else:
            z = d*j-t
            table = full
        pending = [x for x in table[z] if x[:2] in remaining]
        require((t, h, n, 0) in pending, "missing pivot subset", pivots, t, h)
        require(all((a, b) == (t, h) and delta == 0
                    for a, b, _, delta in pending), "overlap", pivots, t, h, z, pending)
        # Any slice at a previously read event only needs that row up to
        # the tested column and lower rows up to the same column.
        for a, b, _, _ in table[z]:
            if (a, b) not in remaining:
                require(not any(v >= a and w <= b for v, w in remaining),
                        "unread dependency", pivots, t, h, a, b)
        remaining.remove((t, h))
        stats["entries"] += 1


def all_patterns():
    stats = Counter()
    for k in range(3, 13):
        for d in range(2, k):
            for pivots in combinations(range(1, k+1), d):
                placements(d, k-d, pivots, stats)
    for d, r in ((7, 7), (7, 8), (8, 7), (3, 12), (12, 3)):
        for pivots in combinations(range(1, d+r+1), d):
            placements(d, r, pivots, stats)
    for key in sorted(stats):
        print(key, stats[key])


def angular():
    # For a given difference and position, form every possible value of
    # a single translated difference. Allow independently chosen translates.
    total = 0
    K = 4
    B = lcm(*range(1, K+1))
    for p in (41, 101, 251, 401):
        for m in (1, 2, 3):
            D = 1
            while D**m < p:
                D += 1
            rows = []
            for j in range(m):
                def f(a):
                    t = (a*D**j) % p
                    if 2*t > p:
                        t -= p
                    return D+((2*D*t+p)//(2*p))
                rows.append([f(a) for a in range(p)])
            paths = {}
            for delta in range(p):
                zs = []
                for j in range(m+1):
                    residue = (B*D**j*delta) % p
                    z = residue if 2*residue < p else residue-p
                    zs.append(z)
                    if j == m:
                        break
                    vals = rows[j]
                    differences = {vals[(a+delta) % p]-vals[a] for a in range(p)}
                    sums = {0}
                    for c in range(1, K+1):
                        sums = {a+b for a in sums for b in differences}
                        if 0 in sums:
                            v = c*D**j*delta % p
                            require(min(v, p-v)*D <= c*p, p, j, c, delta)
                            require(abs(z)*D <= B*p, p, j, c, delta)
                        total += 1
                key = tuple(D*a-b for a, b in zip(zs, zs[1:]))
                require(all(v % p == 0 for v in key), "integrality")
                require(key not in paths, "grid", p, m, delta)
                paths[key] = delta
    print("angular translated sum cases", total)


def blocks():
    # All differences after arbitrary independent translations in small blocks.
    total = 0
    for p, width, K in ((2, 5, 4), (3, 3, 4), (5, 2, 4), (7, 2, 4)):
        strings = list(product(range(p), repeat=width))
        labels = {x: sum(z*p**i for i, z in enumerate(x)) for x in strings}
        for delta in strings[1:]:
            diffs = {labels[tuple((u+v) % p for u, v in zip(x, delta))]-labels[x]
                     for x in strings}
            for mask in range(1, 1 << K):
                sums = {0}
                for b in range(K):
                    if mask & (1 << b):
                        weight = 1 if p > K else p**b
                        sums = {u+weight*v for u in sums for v in diffs}
                require(0 not in sums, p, delta, mask)
                total += 1
    print("basis block translated sum cases", total)


def auxiliary():
    # Enumerate all binary prefixes of rank three in length six. Test the
    # extension of every feasible constant coordinate slice to a basis.
    stats = Counter()
    vecs = range(8)

    def dot(x, y):
        return (x & y).bit_count() % 2

    for reduced in product(vecs, repeat=3):
        cols = (1, 2, 4)+reduced
        for T in combinations(range(6), 3):
            for i in T:
                pts = {x for x in vecs if
                       all(dot(cols[t], x) == int(i == t) for t in T)}
                if not pts:
                    continue
                for h in set(range(6))-set(T):
                    if len({dot(cols[h], x) for x in pts}) != 1:
                        continue
                    found = False
                    for x in pts:
                        available = [a for a in range(6)
                                     if a != h and not dot(x, cols[a])]
                        for a, b in combinations(available, 2):
                            if cols[a] and cols[b] and cols[a] != cols[b]:
                                found = True
                                break
                        if found:
                            break
                    require(found, cols, T, i, h)
                    stats[len(pts)] += 1
    print("basis extension by slice size", sorted(stats.items()))


def symbols():
    # Small integer interpolation experiment with arbitrary erasures.
    counts = 0
    for remaining in combinations(range(1, 8), 4):
        seen = set()
        for digits in product(range(4), repeat=4):
            values = tuple(sum(a*l**i for i, a in enumerate(digits))
                           for l in remaining)
            require(values not in seen, remaining, digits)
            seen.add(values)
            counts += 1
    print("integer interpolation cases", counts)


if __name__ == "__main__":
    blocks()
    angular()
    symbols()
    auxiliary()
    all_patterns()
    print("All finite checks passed.")
