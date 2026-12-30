"""Construct the full dictionary of every reduced rigid local family."""
from pathlib import Path
from itertools import combinations
import sys
HERE=Path(__file__).resolve().parent
if not (HERE / 'local_rays.py').is_file():
    sys.path.insert(0, str(HERE.parent))
from local_rays import GRID, PERMS, remap, free_positions, cycles, rays, families, eligible, rank


def geometries():
    for s in range(5):
        seen = set()
        for spots in combinations(sorted(GRID), s):
            edges = GRID - set(spots)
            mask = sum(1 << (4*i+j) for i, j in edges)
            if mask in seen:
                continue
            seen.update(remap(mask, p) for p in PERMS)
            if free_positions(edges) is not None:
                yield edges, [p for p in PERMS if remap(mask, p) == mask]


def local(edges):
    free = free_positions(edges)
    masks = cycles(edges, free)
    dim = len(free)
    all_edges = sum(1 << (4*i+j) for i, j in edges)
    records = {}
    for line in sorted(rays(masks, dim)):
        orientations = []
        for h in (line, tuple(-x for x in line)):
            t = families(edges, free, h)
            normals = [n for n, m in masks.items() if any(c & m == m for c in t)]
            accepted = []
            if rank(normals) == dim - 1:
                for cells, active, minimum in eligible(t,masks,all_edges,6-dim):
                    if rank(active) == dim - 1:
                        accepted.append((tuple(sorted(cells)),tuple(minimum)))
            orientations.append(sorted(accepted))
        if any(orientations):
            records[line] = orientations
    return records

def copy_flags(masks):
    flags = 0
    swaps = [(a,b,4) for a,b in combinations(range(3),2)]
    swaps += [(a,b,3) for a,b in combinations(range(4),2)]
    for bit,(a,b,n) in enumerate(swaps):
        pairs = [(4*a+j,4*b+j) if n==4 else (4*j+a,4*j+b) for j in range(n)]
        if all(not (((m >> i) ^ (m >> j)) & 1) for m in masks for i,j in pairs):
            flags |= 1 << bit
    return flags


def encode(edges, group):
    records = local(edges)
    all_edges = sum(1 << (4*i+j) for i,j in edges)
    labels = []
    blocks = []
    action = {}
    for i, (line, options) in enumerate(records.items()):
        labels.append(line)
        for neg, ways in enumerate(options):
            for cells, minima in ways:
                if cells in action:
                    raise ArithmeticError("Ambiguous rigid line")
                action[cells] = len(blocks)
                blocks.append((i, neg, cells, minima))
    yield (all_edges, 12-len(edges), len(labels), len(blocks), len(group))
    yield from labels
    for i, neg, cells, minima in blocks:
        yield (i, neg, len(cells), copy_flags(cells), *cells, *minima)
    for perm in group:
        indices = [action[tuple(sorted(remap(c, perm) for c in cells))]
                   for i,neg,cells,mins in blocks]
        if sorted(indices) != list(range(len(blocks))):
            raise ArithmeticError("Invalid group action")
        images = {}
        for src, dst in enumerate(indices):
            i, neg = blocks[src][:2]
            j, n = blocks[dst][:2]
            signed = (j+1) * (-1 if neg!=n else 1)
            if images.setdefault(i,signed) != signed:
                raise ArithmeticError("Ambiguous signed action")
        if sorted(map(abs,images.values())) != list(range(1,len(labels)+1)):
            raise ArithmeticError("Incomplete projective permutation")
        yield (*[abs(images[i])-1 for i in range(len(labels))], *indices)


def main():
    grids = list(geometries())
    rows = [(len(grids),)]
    for edges, group in grids:
        rows.extend(encode(edges, group))
    data = "".join(" ".join(map(str, row)) + "\n" for row in rows)
    (HERE / "rigid.txt").write_bytes(data.encode("ascii"))
    print("Checked rigid families on",len(grids),"connected grids")


if __name__ == "__main__":
    main()
