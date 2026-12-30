"""Exact local arity test for the 3-by-4 grid. Standard library, Python 3.10+.

The algorithm enumerates local rigid directions and two-setting facets.
It does not assume a list of facets or a bound on the number of outputs.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

ROWS = range(3)
COLS = range(4)


def primitive(v):
    """Normalize projective integer coordinates, returning () for zero."""
    d = gcd(*v)
    if not d:
        return ()
    if next(x for x in v if x) < 0:
        d = -d
    return tuple(x // d for x in v)


def cycles(edges, free):
    """Map each unoriented simple cycle's normal to its set of edges."""
    masks = {}
    for length in (2, 3):
        for r in permutations(ROWS, length):
            for c in permutations(COLS, length):
                signs = {}
                for j in range(length):
                    signs[r[j], c[j]] = 1
                    signs[r[j - 1], c[j]] = -1
                if not signs.keys() <= edges:
                    continue
                n = primitive(tuple(signs.get(e, 0) for e in free))
                mask = sum(1 << (4 * i + j) for i, j in signs)
                if not n or masks.setdefault(n, mask) != mask:
                    raise ArithmeticError("Invalid cycle coordinates")
    return masks


def rays(normals, dim):
    """Exterior products enumerate all flats, retaining one minor vector per span."""
    spans = {(1,)}
    for k in range(1, dim):
        previous = {s: i for i, s in enumerate(combinations(range(dim), k - 1))}
        # Laplace expansion on the last row. A global sign is immaterial.
        stencils = [
            [(j, previous[s[:i] + s[i + 1:]], (-1) ** i)
             for i, j in enumerate(s)]
            for s in combinations(range(dim), k)
        ]
        fresh = set()
        for normal in normals:
            terms = [[(idx, sign * normal[j]) for j, idx, sign in row if normal[j]]
                     for row in stencils]
            for v in spans:
                w = primitive(tuple(sum(v[t] * a for t, a in row) for row in terms))
                if w:
                    fresh.add(w)
        spans = fresh
    # Lexicographic (dim-1)-subsets omit coordinates in reverse order.
    return {primitive(tuple((-1) ** i * x for i, x in enumerate(reversed(v))))
            for v in spans}


def rank(rows):
    pivots = {}
    for v in rows:
        while any(v):
            k = next(i for i, x in enumerate(v) if x)
            if k not in pivots:
                pivots[k] = v
                break
            b = pivots[k]
            v = tuple(b[k] * x - v[k] * y for x, y in zip(v, b))
    return len(pivots)


def families(edges, free, direction):
    """All distinct spanning lower contacts of one oriented height."""
    h = dict.fromkeys(edges, 0)
    h.update(zip(free, direction))
    incident = {j: [i for i in ROWS if (i, j) in edges] for j in COLS}
    # A spanning contact graph connects the three rows by two shared-column ties.
    potentials = set()
    for root in ROWS:
        a, b = [i for i in ROWS if i != root]
        left = [j for j in COLS if (a, j) in edges and (root, j) in edges]
        right = [j for j in COLS if (b, j) in edges and (root, j) in edges]
        for j, k in product(left, right):
            p = [0, 0, 0]
            p[a] = h[a, j] - h[root, j]
            p[b] = h[b, k] - h[root, k]
            potentials.add((p[1] - p[0], p[2] - p[0]))
    contacts = {}
    for p1, p2 in potentials:
        p = (0, p1, p2)
        mask = 0
        pairs = set()
        q = [0] * 4
        for j, rows in incident.items():
            values = [h[i, j] - p[i] for i in rows]
            low = min(values)
            q[j] = low
            tied = [i for i, value in zip(rows, values) if value == low]
            mask |= sum(1 << (4 * i + j) for i in tied)
            pairs.update(combinations(tied, 2))
        # With three rows, two distinct tied pairs are necessary and sufficient.
        if len(pairs) >= 2:
            contacts[mask] = tuple(-p[i] - q[j] for i, j in sorted(GRID - edges))
    return contacts



GRID = set(product(ROWS, COLS))


def free_positions(edges):
    """A spanning tree fixes the additive gauge."""
    blocks = list(range(7))
    free = []
    for i, j in sorted(edges):
        a, b = blocks[i], blocks[3 + j]
        if a == b:
            free.append((i, j))
        else:
            blocks = [b if x == a else x for x in blocks]
    if len(set(blocks)) == 1:
        return free
    return None


def actions():
    return [tuple(4 * r[i] + c[j] for i, j in sorted(GRID))
            for r in permutations(ROWS) for c in permutations(COLS)]


PERMS = actions()


def remap(mask, perm):
    return sum(1 << k for i, k in enumerate(perm) if mask & (1 << i))


def canonical(plus, minus, stabilizer):
    def key(perm):
        return tuple(sorted(tuple(sorted(remap(c, perm) for c in cells))
                            for cells in (plus, minus)))
    return min(map(key, stabilizer))


def eligible(table, masks, all_edges, s):
    """All covering subfamilies with two or more distinct outcomes."""
    for q in range(2, len(table) + 1):
        for cells in combinations(table, q):
            covered = 0
            for cell in cells:
                covered |= cell
            if covered != all_edges:
                continue
            active = [n for n, m in masks.items() if any(c & m == m for c in cells)]
            minimum = [min(table[c][k] for c in cells) for k in range(s)]
            yield cells, active, minimum


def scan(edges, free):
    s = len(GRID - edges)
    dim = len(free)
    masks = cycles(edges, free)
    lines = rays(masks, dim)
    all_edges = sum(1 << (4 * i + j) for i, j in edges)
    stabilizer = [p for p in PERMS if remap(all_edges, p) == all_edges]
    counts = Counter()
    two = set()
    for line in lines:
        tables = []
        joint = set()
        for direction in (line, tuple(-x for x in line)):
            contacts = families(edges, free, direction)
            tables.append(contacts)
            covered = 0
            for cell in contacts:
                covered |= cell
            if covered != all_edges:
                raise ArithmeticError("Lower contacts do not cover the grid")
            active = [n for n, m in masks.items() if any(c & m == m for c in contacts)]
            if any(sum(x * y for x, y in zip(n, direction)) for n in active):
                raise ArithmeticError("A contact has nonzero cycle sum")
            joint.update(active)
            if len(contacts) >= 2 and rank(active) == dim - 1:
                counts[len(contacts)] += 1
        if rank(joint) != dim - 1:
            continue
        left, right = [list(eligible(t, masks, all_edges, s)) for t in tables]
        for (a, an, am), (b, bn, bm) in product(left, right):
            if any(x + y <= 0 for x, y in zip(am, bm)):
                continue
            if rank(an + bn) == dim - 1:
                two.add(canonical(a, b, stabilizer))
    return len(masks), len(lines), dict(sorted(counts.items())), two


EXPECTED = (
    # Connected puncture orbits, candidate lines, rigid heights by output count.
    (1, 3537, (42, 72, 72)),
    (1, 217, (20, 24, 18)),
    (3, 95, (39, 34, 6)),
    (5, 41, (38, 20, 3)),
    (9, 26, (40, 10, 0)),
    (8, 8, (14, 2, 0)),
)

PAIRS = {(2, 2): 2, (3, 3): 1, (3, 4): 1, (4, 4): 1}


def census():
    for s, (geos, candidates, rigid) in enumerate(EXPECTED):
        seen = set()
        total = Counter()
        profiles = Counter()
        geometries = 0
        lines = 0
        for spots in combinations(sorted(GRID), s):
            edges = GRID - set(spots)
            mask = sum(1 << (4 * i + j) for i, j in edges)
            if mask in seen:
                continue
            seen.update(remap(mask, u) for u in PERMS)
            free = free_positions(edges)
            if free is None:
                continue
            geometries += 1
            n, l, counts, two = scan(edges, free)
            lines += l
            total.update(counts)
            if s <= 1 and n != (42, 24)[s]:
                raise ArithmeticError("Incorrect number of cycle normals")
            for pair in sorted(two):
                print("Pair of sorted contact masks", pair)
            profiles.update(tuple(sorted(map(len, t))) for t in two)
        if (geometries, lines) != (geos, candidates):
            raise ArithmeticError("Incorrect puncture or ray counts")
        if total != Counter(dict(enumerate(rigid, 2))):
            raise ArithmeticError("Incorrect rigid counts")
        if profiles != Counter(PAIRS if not s else {}):
            raise ArithmeticError("Incorrect two-setting profiles")
        print("Holes", s, "connected orbits", geometries, "projective lines", lines,
              "rigid by arity", dict(sorted(total.items())),
              "two-setting profiles", dict(sorted(profiles.items())), flush=True)
    print("PASS local arity bounds and complete two-setting catalogue")


if __name__ == "__main__":
    census()
