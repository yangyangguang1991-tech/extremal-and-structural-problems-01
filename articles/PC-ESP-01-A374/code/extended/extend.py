"""Lift the retained seven-label keys at five or six active settings."""
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path
import sys


def unpack(key):
    blocks = []
    p = 2
    for _ in range(key[0]):
        r = key[p]
        p += 1
        blocks.append((0, *key[p:p+r]))
        p += r
    return key[:p], tuple(blocks)


def legal_rows(k, blocks):
    """All exact rows and all rows interior to precisely one threshold gap."""
    rows = {x for x in product(*blocks) if sum(x) == k}
    for j, block in enumerate(blocks):
        for x in product(*(blocks[:j] + blocks[j+1:])):
            residual = k - sum(x)
            if 0 < residual < block[-1] and residual not in block:
                rows.add(x[:j] + (residual,) + x[j:])
    return sorted(rows)


def stabilizer(k, blocks, index):
    """Permutations of legal row indices preserving the normalized plane."""
    for reverse in (False, True):
        if reverse and sum(t[-1] for t in blocks) != 2*k:
            continue
        reflected = tuple(tuple(t[-1]-u for u in reversed(t))
                          for t in blocks) if reverse else blocks
        for order in permutations(range(len(blocks))):
            if tuple(reflected[i] for i in order) != blocks:
                continue
            yield tuple(index[tuple(blocks[i][-1]-x[i] if reverse else x[i]
                                    for i in order)] for x in index)


def lift(prefix, parents):
    m, k = prefix[:2]
    _, blocks = unpack(prefix)
    rows = legal_rows(k, blocks)
    index = {x: i for i, x in enumerate(rows)}
    actions = tuple(set(stabilizer(k, blocks, index)))
    seen = set()
    for parent in parents:
        ids = tuple(index[parent[j:j+m]] for j in range(0, 7*m, m))
        assert ids == min(tuple(sorted(op[i] for i in ids)) for op in actions)
        for extra in range(len(rows)):
            key = tuple(sorted(ids + (extra,)))
            if key in seen:
                continue
            orbit = {tuple(sorted(op[i] for i in key)) for op in actions}
            seen.update(orbit)
            yield min(orbit), rows


def main(m):
    if m not in (5, 6):
        raise ValueError("Use 5 or 6 active settings")
    groups = defaultdict(set)
    for name in ("lower.retained.keys", "mixed.keys"):
        with Path(name).open(encoding="ascii") as data:
            for line in data:
                key = tuple(map(int, line.split()))
                if key[0] != m:
                    continue
                prefix, _ = unpack(key)
                p = len(prefix)
                assert key[p] == 7 and len(key) == p+1+7*m
                groups[prefix].add(key[p+1:])
    for prefix, parents in sorted(groups.items()):
        start = " ".join(map(str, (*prefix, 8))) + " "
        for selection, rows in sorted(lift(prefix, parents)):
            print(start + " ".join(str(x) for i in selection for x in rows[i]) + " ")


if __name__ == "__main__":
    main(int(sys.argv[1]))
