"""Construct all contact-space anchors for the three-setting search.

Run this script with local_rays.py in the same directory or on PYTHONPATH.
Its standard output is the complete input for the compiled enumerator.
"""
from itertools import combinations
import sys
from math import lcm

import local_rays as lr


def basis(vectors):
    """Canonical row span over the rationals in primitive reduced rows."""
    pivots = {}
    for v in vectors:
        for k, w in sorted(pivots.items()):
            if v[k]:
                v = tuple(w[k]*x - v[k]*y for x, y in zip(v, w))
        if not any(v):
            continue
        v = lr.primitive(v)
        k = next(i for i, x in enumerate(v) if x)
        for i, w in list(pivots.items()):
            if w[k]:
                pivots[i] = lr.primitive(tuple(v[k]*x - w[k]*y for x, y in zip(w, v)))
        pivots[k] = v
    return tuple(w for i, w in sorted(pivots.items()))


def complement(normals, d):
    """Return a primitive basis for the common kernel of independent rows."""
    pivots = {next(i for i, x in enumerate(v) if x): v for v in normals}
    rows = []
    for j in range(d):
        if j in pivots:
            continue
        a = lcm(*(v[i] for i, v in pivots.items()))
        w = [0]*d
        w[j] = a
        for i, v in pivots.items():
            w[i] = -(v[j]*a)//v[i]
        rows.append(lr.primitive(w))
    return tuple(rows)


def act(h, perm, edges, free):
    heights = [0]*12
    for (i, j), x in zip(free, h):
        heights[perm[4*i+j]] = x
    p = {0: 0}
    tree = edges - set(free)
    while len(p) < 7:
        for i, j in tree:
            if i in p:
                p[3+j] = heights[4*i+j] - p[i]
            if 3+j in p:
                p[i] = heights[4*i+j] - p[3+j]
    return tuple(heights[4*i+j] - p[i] - p[3+j] for i, j in free)


def anchors(edges, free, masks, group):
    d = len(free)

    def contacts(h):
        tables = lr.families(edges, free, h)
        normals = [v for v, m in masks.items() if any(c & m == m for c in tables)]
        return basis(normals)

    oriented = []
    for line in sorted(lr.rays(masks, d)):
        for sign in (1, -1):
            v = tuple(sign*x for x in line)
            if len(contacts(v)) == d-1:
                oriented.append(v)
    rays = {(lr.primitive(v),) for v in oriented}
    planes = set()
    if d >= 4:
        for u, v in combinations(oriented, 2):
            h = tuple(x+y for x, y in zip(u, v))
            if not any(h):
                continue
            ns = contacts(h)
            if len(ns) == d-2 and all(sum(x*y for x, y in zip(n, u)) == 0 for n in ns):
                planes.add(basis([u, v]))
    triples = set()
    if d == 6:
        for ns in combinations(masks, 3):
            f = basis(ns)
            if len(f) == 3:
                triples.add(complement(f, d))
    if d == 6 and (len(rays), len(planes), len(triples)) != (93, 403, 3327):
        raise ArithmeticError("Unexpected number of full-grid anchor spaces")

    for a, spaces in enumerate((rays, planes, triples), 1):
        reduced = set()
        if a < 3 and 3*a <= d+1:
            unseen = set(spaces)
            while unseen:
                v = min(unseen)
                reduced.add(v)
                for g in group:
                    unseen.discard(basis(act(r, g, edges, free) for r in v))
        print(len(spaces), len(reduced))
        for space in sorted(spaces):
            print(int(space in reduced), *(x for r in space for x in r))
        print("dimension", d, "anchor", a, len(spaces), len(reduced), file=sys.stderr)


def main():
    for holes in range(5):
        seen = set()
        for omitted in combinations(sorted(lr.GRID), holes):
            edges = lr.GRID - set(omitted)
            mask = sum(1 << (4*i+j) for i, j in edges)
            if mask in seen:
                continue
            seen.update(lr.remap(mask, g) for g in lr.PERMS)
            free = lr.free_positions(edges)
            if free is None:
                continue
            masks = lr.cycles(edges, free)
            group = [g for g in lr.PERMS if lr.remap(mask, g) == mask]
            print(mask, len(free), len(masks), len(group))
            print(*(4*i+j for i, j in free))
            for v, m in masks.items():
                print(m, *v)
            for perm in group:
                print(*perm)
            anchors(edges, free, masks, group)
    print(0)


if __name__ == "__main__":
    main()
