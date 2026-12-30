"""Compare all rows for dimension profiles 1122, 1222 and 11122."""
from pathlib import Path
from collections import Counter
import csv
import sys


def read(path, source):
    out = {}
    with path.open(encoding="ascii", newline="") as f:
        r = csv.reader(f)
        if next(r) != ["active_settings", "holes", "local_dimension_multiset",
                       "sorted_Bob_arities", "Alice_distinct", "classes"]:
            raise ValueError("Unexpected columns")
        for m, holes, dims, sizes, distinct, count in r:
            if dims not in ("1122", "1222", "11122") and source:
                continue
            key = int(m), int(holes), dims, tuple(map(int, sizes.split())), int(distinct)
            if key in out or int(count) <= 0:
                raise ValueError(key)
            out[key] = int(count)
    return out


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python compare.py counts.csv arity-dimension-census.csv")
    computed = read(Path(sys.argv[1]), False)
    supplied = read(Path(sys.argv[2]), True)
    if not computed or computed != supplied:
        raise ValueError(sorted(set(computed.items()) ^ set(supplied.items()))[:12])
    sums = Counter()
    for (m, holes, dims, sizes, distinct), n in computed.items():
        sums[holes, dims, distinct] += n
    print("holes dimensions distinct count")
    for k, n in sorted(sums.items()):
        print(*k, n)
    print("PASS", len(computed), "rows and", sum(computed.values()), "classes")


if __name__ == "__main__":
    main()

