"""Combine the exact grid and rigid dictionaries for the single-plane search."""
from pathlib import Path
import argparse
from itertools import combinations
from math import gcd


def elementary_basis(rows):
    """Primitive reduced rows over the rational numbers."""
    pivots = {}
    def reduce_vector(v):
        f = gcd(*v)
        if not f:
            return tuple(v)
        if next(x for x in v if x) < 0:
            f = -f
        return tuple(x // f for x in v)
    for v in rows:
        for i, u in sorted(pivots.items()):
            v = tuple(u[i]*x-v[i]*y for x,y in zip(v,u))
        if not any(v):
            continue
        v = reduce_vector(v)
        j = next(i for i,x in enumerate(v) if x)
        for i, u in list(pivots.items()):
            pivots[i] = reduce_vector(tuple(v[j]*x-u[j]*y for x,y in zip(u,v)))
        pivots[j] = v
    return tuple(v for _,v in sorted(pivots.items()))


def interpolate(mask, height):
    rows, cols = {0: 0}, {}
    for _ in range(7):
        for x in range(12):
            if (mask >> x) & 1:
                i, j = divmod(x, 4)
                if i in rows:
                    cols[j] = height[x] - rows[i]
                if j in cols:
                    rows[i] = height[x] - cols[j]
    return tuple(height[x] - rows[x//4] - cols[x%4] for x in range(12))


def act(vector, perm, edges, free):
    h = [0] * 12
    for k, v in zip(free, vector):
        h[perm[k]] = v
    a = interpolate(edges - sum(1 << x for x in free), h)
    return tuple(a[x] for x in free)


def grids(grid_file, rigid_file):
    raw = iter(grid_file.read_text(encoding='ascii').splitlines())
    rigid = iter(rigid_file.read_text(encoding='ascii').splitlines())
    if int(next(rigid)) != 19:
        raise ValueError("Unexpected number of rigid grids")
    for _ in range(5):
        edges, dim, nn, ng = map(int,next(raw).split())
        free = tuple(map(int,next(raw).split()))
        normals = [tuple(map(int,next(raw).split())) for _ in range(nn)]
        perms = [tuple(map(int,next(raw).split())) for _ in range(ng)]
        for d in (1,2,3):
            k, _ = map(int,next(raw).split())
            data = [tuple(map(int,next(raw).split()))[1:] for _ in range(k)]
            if d == 2:
                planes = {(r[:dim],r[dim:]) for r in data}
        mask, s, lines, blocks, group = map(int,next(rigid).split())
        if (edges,dim,ng) != (mask,6-s,group):
            raise ValueError("Grid or gauge mismatch")
        rays = [tuple(map(int,next(rigid).split())) for _ in range(lines)]
        families = [tuple(map(int,next(rigid).split())) for _ in range(blocks)]
        actions = [tuple(map(int,next(rigid).split())) for _ in range(group)]
        for perm, action in zip(perms, actions):
            for i, src in enumerate(families):
                target = families[action[lines+i]]
                transformed = sorted(sum(1<<perm[k] for k in range(12) if (c>>k)&1)
                                     for c in src[4:4+src[2]])
                if tuple(transformed) != target[4:4+target[2]]:
                    raise ValueError("Family permutation mismatch")
        anchors = []
        remaining = set(planes)
        while remaining:
            plane = min(remaining)
            stabilizer = []
            for j, perm in enumerate(perms):
                image = elementary_basis([act(v,perm,edges,free) for v in plane])
                if image not in planes:
                    raise ValueError("Grid plane list is not closed")
                remaining.discard(image)
                if image == plane:
                    stabilizer.append(j)
            anchors.append((plane,stabilizer))
        yield (edges, dim, nn, ng, lines, blocks, len(anchors))
        yield free
        yield from normals
        yield from rays
        yield from families
        for p, a in zip(perms, actions):
            yield p+a
        for (u,v), stab in anchors:
            yield (*u,*v,len(stab),*stab)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grids",type=Path)
    parser.add_argument("rigid",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    rows = list(grids(args.grids,args.rigid))
    data = "".join(" ".join(map(str,row))+"\n" for row in rows)
    args.output.write_bytes(data.encode('ascii'))
    print("Combined the single-plane inputs for five connected grids")
