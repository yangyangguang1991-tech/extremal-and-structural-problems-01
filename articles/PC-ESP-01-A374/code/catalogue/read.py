"""Read or verify the labelled (2,7) and (2,8) Bell facet catalogues."""
import argparse
import base64
import csv
import hashlib
import io
import json
import lzma
import math
from pathlib import Path
import subprocess
import tempfile
from collections import Counter

HERE = Path(__file__).resolve().parent
FILES = json.loads((HERE / "manifest.json").read_text("ascii"))
TOTAL = {7: (63704, 3321), 8: (22270302, 411899)}
BY_M = {7: [3, 44, 1751, 14806, 31175, 15925],
        8: [4, 200, 41540, 1079483, 6235447, 10359901, 4553727]}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def contents(record):
    f = HERE / (record["name"] + ".b64")
    encoded = b"".join(f.read_bytes().splitlines())
    data = lzma.decompress(base64.b64decode(encoded, validate=True))
    require(len(data) == record["bytes"], f)
    require(hashlib.sha256(data).hexdigest() == record["sha256"], f)
    return data


def blocks(data, v):
    pos = 0
    while pos < len(data):
        m, k = data[pos:pos + 2]
        pos += 2
        arity = list(data[pos:pos + m])
        pos += m
        s = sum(arity) - m
        lists = []
        for b in arity:
            lists.append([0, *data[pos:pos + b - 1]])
            pos += b - 1
        n = int.from_bytes(data[pos:pos + 4], "little")
        pos += 4
        width = v if s == v else m * v
        require(n > 0 and pos + n * width <= len(data), "Invalid block")
        yield k, lists, s, n, width, pos
        pos += n * width


def decode(data, v, index):
    for k, lists, s, n, width, start in blocks(data, v):
        if index > n:
            index -= n
            continue
        pos = start + (index - 1) * width
        b = data[pos:pos + width]
        m = len(lists)
        if s == v:
            rows = []
            for x in b:
                vals = []
                for levels in reversed(lists):
                    x, t = divmod(x, len(levels))
                    vals.append(levels[t])
                require(x == 0, "Mixed-radix index")
                rows.append(vals[::-1])
        else:
            rows = [list(b[i:i + m]) for i in range(0, len(b), m)]
        require(all(sum(z) == k for z in rows), "Row sum")
        return k, lists, rows
    raise ValueError("Missing index")


def inequality(v, index):
    require(1 <= index <= TOTAL[v][0], "Index outside catalogue")
    i = index
    for rec in FILES:
        if rec["labels"] != v:
            continue
        if i > rec["count"]:
            i -= rec["count"]
            continue
        k, theta, rows = decode(contents(rec), v, i)
        break
    else:
        raise ValueError("Missing block")
    tight = 0
    for row in rows:
        tight += math.prod(sum(t >= x for t in levels) for x, levels in zip(row, theta))
        tight += math.prod(sum(t <= x for t in levels) for x, levels in zip(row, theta))
    weights = [[[max(0, x - t) for t in levels]
                for x, levels in zip(row, theta)] for row in rows]
    s = sum(len(a) - 1 for a in theta)
    return dict(labels=v, index=index, shard=rec["name"], level=k,
                thresholds=theta, rows=rows, deterministic_words=2*v*math.prod(map(len, theta)),
                tight_words=tight, tight_rank=(v+1)*(s+1)-1,
                coefficients=dict(binary_one_marginal=-k, binary_one_bob=theta,
                                  label_bob=weights, orientation=">= 0"))


def summary():
    totals = Counter()
    profiles = {}
    by_m = Counter()
    copies = Counter()
    seen_files = set()
    for rec in FILES:
        require(rec["name"] not in seen_files, "Repeated file")
        seen_files.add(rec["name"])
        totals[rec["labels"]] += rec["count"]
    require(len(FILES) == 12 and set(totals) == set(TOTAL), "Manifest coverage")
    with (HERE / "profiles.csv").open(encoding="ascii", newline="") as f:
        for v, profile, n, c, gaps, both, words, tight in list(csv.reader(f))[1:]:
            key = int(v), profile
            require(key not in profiles and key[0] in TOTAL, "Profile repeated or out of range")
            vals = list(map(int, (n, c, gaps, both, words, tight)))
            n, c, gaps, both, words, tight = vals
            v = key[0]
            bs = list(map(int, profile.split("-")))
            require(2 <= len(bs) <= v and bs == sorted(bs) and 2 <= bs[0] <= bs[-1] <= 5,
                    "Output counts")
            require(sum(bs) - len(bs) <= v and n > 0 and max(0, gaps+c-n) <= both <= min(c, gaps) <= max(c, gaps) <= n, key)
            require(words == n * 2 * v * math.prod(bs) and 0 < tight < words, key)
            profiles[key] = vals
            by_m[v, len(bs)] += n
            copies[v] += c
    for v, (n, c) in TOTAL.items():
        counts = [by_m[v, m] for m in range(2, v+1)]
        require(counts == BY_M[v] and sum(counts) == n == totals[v] and c == copies[v], v)
        stats = [sum(x[j] for (w, _), x in profiles.items() if w == v) for j in range(2, 6)]
        expected = {7: [4903, 234, 83204156, 9996447],
                    8: [1580419, 31830, 64868606192, 5746052490]}
        require(stats == expected[v], "Aggregate statistics")
    return profiles


def check(exe, expand, profiles):
    if expand:
        expand.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        packed = Path(temp) / "packed"
        actual = {}
        for number, rec in enumerate(FILES, 1):
            packed.write_bytes(contents(rec))
            cmd = [str(exe.resolve()), "expand" if expand else "check",
                   str(rec["labels"]), str(rec["count"]), str(packed)]
            if expand:
                cmd.append(str((expand / f"{number:02}.bin").resolve()))
            log = subprocess.check_output(cmd, encoding="ascii")
            for v, profile, *counts in csv.reader(io.StringIO(log)):
                key = int(v), profile
                require(key not in actual, "Profile in multiple streams")
                actual[key] = list(map(int, counts))
            print("PASS", rec["name"], rec["count"], flush=True)
        require(actual == profiles, "Full histogram mismatch")
    print("PASS all 22,334,006 records and their profile statistics")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--summary", action="store_true")
    mode.add_argument("--labels", type=int, choices=[7, 8])
    mode.add_argument("--verify", type=Path, metavar="EXECUTABLE")
    parser.add_argument("--index", type=int, help="One-based index within a fixed alphabet")
    parser.add_argument("--expand", type=Path, help="Also write explicit keys to a directory")
    args = parser.parse_args()
    if (args.expand and not args.verify) or (args.index is None) != (args.labels is None):
        parser.error("Use --expand with --verify, and supply --labels and --index together")
    profiles = summary()
    if args.labels:
        print(json.dumps(inequality(args.labels, args.index), indent=2))
    elif args.verify:
        check(args.verify, args.expand, profiles)
    else:
        print("PASS profiles for 63,704 seven-label and 22,270,302 eight-label classes")


if __name__ == "__main__":
    main()
