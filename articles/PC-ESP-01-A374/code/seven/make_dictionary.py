"""Construct all oriented rigid local families on a 3-by-4 full grid."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
if not (here / "local_rays.py").is_file():
    sys.path.insert(0, str(here.parent))
from local_rays import GRID, PERMS, free_positions, cycles, rays, families, eligible, rank, remap

def build():
    free = free_positions(GRID)
    masks = cycles(GRID, free)
    active = {}
    for line in sorted(rays(masks, 6)):
        for side in (line, tuple(-x for x in line)):
            t = families(GRID, free, side)
            normals = [n for n, m in masks.items() if any(c & m == m for c in t)]
            if rank(normals) != 5:
                continue
            valid = [tuple(sorted(cs)) for cs, ns, _ in eligible(t, masks, 4095, 0)
                     if rank(ns) == 5]
            if valid != [tuple(sorted(t))]:
                raise ArithmeticError("Nonunique rigid family")
            active[side] = valid[0]
    lines = sorted(v for v in active if next(x for x in v if x) > 0)
    if len(lines) != 93 or len(active) != 186:
        raise ArithmeticError("Incorrect ray count")
    lookup = {}
    rows = []
    for i, line in enumerate(lines, 1):
        a, b = active[line], active[tuple(-x for x in line)]
        lookup[a], lookup[b] = i, -i
        rows.append((*line, len(a), *a, len(b), *b))
    if len(lookup) != 186:
        raise ArithmeticError("Nonunique orientation")
    for p in PERMS:
        action = [lookup[tuple(sorted(remap(c, p) for c in active[v]))] for v in lines]
        if sorted(map(abs, action)) != list(range(1,94)):
            raise ArithmeticError("Invalid group image")
        for v, j in zip(lines, action):
            source = active[tuple(-x for x in v)]
            if lookup[tuple(sorted(remap(c, p) for c in source))] != -j:
                raise ArithmeticError("Incorrect sign map")
        rows.append(tuple(action))
    return rows

if __name__ == "__main__":
    records = build()
    data = "".join(" ".join(map(str, row)) + "\n" for row in records)
    (here / "dictionary.txt").write_bytes(data.encode("ascii"))
    print("Checked 186 oriented local families and 144 signed permutations")
