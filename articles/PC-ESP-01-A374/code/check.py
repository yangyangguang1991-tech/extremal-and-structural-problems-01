"""Recompute the finite catalogues in an isolated scratch directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
PY = [sys.executable, "-B", "-E", "-X", "utf8"]


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def inputs():
    for line in (ROOT / "inputs.sha256").read_text(encoding="ascii").splitlines():
        value, name = line.split("  ", 1)
        file = (ROOT.parent / name).resolve()
        require(file.is_relative_to(ROOT.parent), "Invalid input path")
        content = file.read_bytes()
        require(hashlib.sha256(content).hexdigest() == value, name)
    print("PASS input digests", flush=True)


def run(folder, args, env=None):
    cp = subprocess.run(args, cwd=folder, stdout=subprocess.PIPE, env=env,
                        text=True, encoding="utf-8", errors="replace")
    if cp.returncode:
        print(cp.stdout)
        cp.check_returncode()
    return cp.stdout


def build(folder, name):
    target = folder / (name + (".exe" if os.name == "nt" else ""))
    for cc in ("g++", "clang++"):
        if shutil.which(cc):
            run(folder, [cc, "-O3", "-std=c++17", name + ".cpp", "-o", str(target)])
            return str(target)
    if os.name != "nt":
        raise RuntimeError("A C++17 compiler is required for the circuit search")
    env = dict(os.environ)
    if not shutil.which("cl"):
        root = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
        choices = sorted(root.glob("Microsoft Visual Studio/*/*/VC/Auxiliary/Build/vcvars64.bat"))
        if choices:
            settings = subprocess.check_output(
                'cmd.exe /d /c call "' + str(choices[-1]) + '" >nul && set',
                encoding="mbcs", errors="replace")
            for line in settings.splitlines():
                k, _, v = line.partition("=")
                if k.upper() in {"LIB", "LIBPATH", "INCLUDE", "PATH"}:
                    env[k.upper()] = v
    cc = shutil.which("cl.exe", path=env.get("PATH")) or "cl.exe"
    run(folder, [cc, "/nologo", "/EHsc", "/std:c++17", "/O2", "/utf-8", name + ".cpp"], env)
    return str(target)


def compare(folder, name):
    require(json.loads((folder / name).read_text(encoding="utf-8-sig")) ==
            json.loads((DATA / name).read_text(encoding="utf-8-sig")), name)


def ternary(tmp):
    folder = tmp / "ternary"
    for job in ("generate", "classify"):
        run(folder, ["node", job + ".js"])
    for job in ("verify", "independent-classify"):
        run(folder, PY + [job + ".py"])
    for name in ("facets.json", "crosswalk.json", "profile-counts.json"):
        compare(folder, name)
    print("PASS 114 ternary classes, two searches and atlas comparison", flush=True)


def binary(tmp):
    folder = tmp / "binary"
    for name in ("primary", "secondary"):
        run(folder, [build(folder, name)])
    for name in ("catalogue_independent", "verify_coefficients"):
        run(folder, PY + [name + ".py"])
    for name in ("profile_counts.json", "coefficients.json"):
        compare(folder, name)
    print("PASS signed minors, label enumeration and binary coefficients", flush=True)


def circuits(tmp, name, generator, filename):
    folder = tmp / name
    run(folder, PY + [generator + ".py"])
    expected = ROOT / name
    require((folder / filename).read_text() == (expected / filename).read_text(), filename)
    out = run(folder, [build(folder, name), filename])
    require(out.splitlines() == (expected / "counts.txt").read_text().splitlines(), name)
    print("PASS " + name + "  " + out.splitlines()[0], flush=True)


def pairs(tmp):
    from ast import literal_eval
    from collections import Counter
    from independent import census, signature
    from itertools import combinations
    output = run(tmp, PY + ["local_rays.py"])
    start = "Pair of sorted contact masks "
    records = [literal_eval(s[len(start):]) for s in output.splitlines() if s.startswith(start)]
    counts = Counter()
    for pair in records:
        masks = [c for family in pair for c in family]
        # Membership vectors for every contact must distinguish the two labels.
        separate = True
        for side, size in [(0, 3), (1, 4)]:
            for a, b in combinations(range(size), 2):
                tests = [(4*a+j, 4*b+j) for j in range(4)] if side == 0 else [
                    (4*i+a, 4*i+b) for i in range(3)]
                if all(((x >> u) ^ (x >> v)) & 1 == 0 for u, v in tests for x in masks):
                    separate = False
        counts[signature(pair, separate)] += 1
    require(len(records) == 5 and counts == {k: v for k, v in census().items() if k[0] == 2},
            "Two-setting profiles")
    from decode import read
    with (DATA / "pairs.txt").open(encoding="ascii") as stream:
        supplied = [(T, blocks) for _, T, blocks, _ in read(stream)]
    require(supplied == [(4095, pair) for pair in records], "Two-setting representatives")
    print(output.strip(), flush=True)
    print(run(tmp, PY + ["decode.py", "data/pairs.txt"]).strip(), flush=True)


def rigid_rows():
    from independent import census
    rows = census()
    predicted = {k: v for k, v in rows.items() if k[0] >= 3 and max(k[2]) == 1}
    actual = {}
    for line in (ROOT / "seven/counts.txt").read_text().splitlines()[3:]:
        a, b, c, n = map(int, line.split())
        actual[7, 0, (1,) * 7, (2,) * a + (3,) * b + (4,) * c, 1] = n
    block = (ROOT / "rigid/counts.txt").read_text().split("copied classes\n")[1]
    for line in block.splitlines():
        s, m, a, b, c, copied, n = map(int, line.split())
        actual[m, s, (1,) * m, (2,) * a + (3,) * b + (4,) * c, 1-copied] = n
    require(predicted == actual, "Rigid profiles disagree with the joint census")
    print("PASS all", len(actual), "rigid rows for three to seven settings")


def rigid(tmp):
    circuits(tmp, "seven", "make_dictionary", "dictionary.txt")
    circuits(tmp, "rigid", "make_rigid", "rigid.txt")


def run_search(tmp, name, output):
    binary_path = build(tmp, name)
    with (tmp / "grids.txt").open("rb") as source, output.open("wb") as dest:
        subprocess.run([binary_path], cwd=tmp, stdin=source, stdout=dest, check=True)


def grids(tmp):
    out = run(tmp, PY + ["three.py"])
    require(out == (ROOT / "grids.txt").read_text(), "Anchor dictionary")
    (tmp / "grids.txt").write_text(out, encoding="ascii", newline="\n")
    print("PASS grid and anchor dictionaries", flush=True)


def triples(tmp):
    output = tmp / "triples.txt"
    run_search(tmp, "three", output)
    require(output.read_text() == (DATA / "triples.txt").read_text(), "Three-setting census")
    print(run(tmp, PY + ["decode.py", str(output)]).strip(), flush=True)


def plane(tmp):
    folder = tmp / "six"
    run(folder, PY + ["make_six.py", "../grids.txt", "../rigid/rigid.txt", "planes.txt"])
    require((folder / "planes.txt").read_text() == (ROOT / "six/planes.txt").read_text(),
            "Plane dictionary")
    out = run(folder, [build(folder, "six"), "planes.txt"])
    require(out == (ROOT / "six/counts.txt").read_text(), "Single-plane census")
    from independent import census
    actual = {}
    for line in out.split("copied classes\n")[1].splitlines():
        h, m, a, b, c, d, copied, n = map(int, line.split())
        key = (m, h, (1,) * (m-1) + (2,), tuple(sorted([2]*a + [3]*b + [4]*c + [d])), 1-copied)
        actual[key] = actual.get(key, 0) + n
    expected = {k: v for k, v in census().items() if k[0] >= 4 and sum(k[2]) == k[0]+1}
    require(expected == actual, "Single-plane profiles")
    print("PASS", sum(actual.values()), "single-plane classes", flush=True)


def higher(tmp):
    from independent import census
    exe = build(tmp, "higher")
    with (tmp / "grids.txt").open("rb") as stream:
        report = subprocess.check_output([exe, "--counts"], cwd=tmp, stdin=stream)
    seen = {}
    for line in report.decode("ascii").splitlines():
        m, holes, digits, *arity, distinct, count = map(int, line.split())
        k = (m, holes, tuple(map(int, str(digits))), tuple(arity), distinct)
        require(k not in seen, "Repeated high-dimensional profile")
        seen[k] = count
    expected = {k: v for k, v in census().items() if k[0] >= 4 and max(k[2]) >= 3}
    require(seen == expected, "Higher-dimensional profiles")
    print("PASS", sum(seen.values()), "higher-dimensional classes", flush=True)


def multiple(tmp):
    import csv
    import io
    from independent import census
    exe = build(tmp, "four")
    with (tmp / "grids.txt").open("rb") as stream:
        report = subprocess.check_output([exe], cwd=tmp, stdin=stream)
    seen = {}
    for row in csv.DictReader(io.StringIO(report.decode("ascii"))):
        dims = tuple(map(int, row["local_dimension_multiset"]))
        arity = tuple(map(int, row["sorted_Bob_arities"].split()))
        k = (int(row["active_settings"]), int(row["holes"]), dims,
             arity, int(row["Alice_distinct"]))
        require(k not in seen, "Duplicate multi-plane profile")
        seen[k] = int(row["classes"])
    expected = {k: v for k, v in census().items()
                if k[0] >= 4 and max(k[2]) == 2 and k[2].count(2) >= 2}
    require(seen == expected, "Multi-plane census")
    print("PASS", sum(seen.values()), "multi-plane classes", flush=True)


def check_tables():
    """Reconcile the main theorem and all mixed-alphabet tables with the CSV."""
    import csv
    import re
    from collections import Counter, defaultdict

    paper = (ROOT.parent / "paper.tex").read_text(encoding="utf-8")
    sizes, by_profile, arities = Counter(), Counter(), defaultdict(set)
    distinct, seen = Counter(), set()
    with (DATA / "arity-dimension-census.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            m, s = int(row["active_settings"]), int(row["holes"])
            d = row["local_dimension_multiset"]
            a = tuple(map(int, row["sorted_Bob_arities"].split()))
            flag, n = int(row["Alice_distinct"]), int(row["classes"])
            key = m, s, d, a, flag
            require(key not in seen and n > 0 and flag in (0, 1), "Invalid census record")
            seen.add(key)
            sizes[m] += n
            arities[m].add(a)
            by_profile[m, s, d] += n
            distinct[m, s, d] += n * flag

    def table(label, width):
        name = r"\label{tab:34" + label + "}"
        require(paper.count(name) == 1, "Expected one table " + label)
        block = paper.split(name)[1].split(r"\end{tabular}")[0]
        for line in block.splitlines():
            if not re.match(r"^\s*(?:\d|Total|&)", line):
                continue
            cells = line.strip().removesuffix(r"\\").replace(",", "").split("&")
            require(len(cells) % width == 0, "Partial census row")
            for j in range(0, len(cells), width):
                part = [x.strip() for x in cells[j:j+width]]
                if any(part):
                    yield part

    printed = {}
    for holes, label, width in [(False, "full", 4), (True, "holes", 5)]:
        for row in table(label, width):
            m, s = int(row[0]), int(row[1]) if holes else 0
            key = m, s, row[-3]
            require(key not in printed and bool(s) == holes, "Duplicate or misplaced profile")
            printed[key] = tuple(map(int, row[-2:]))
    require(printed == {k: (n, distinct[k]) for k, n in by_profile.items()}, "Profile tables")
    expected = []
    for m in range(2, 8):
        a = arities[m]
        t = sum(n for k, n in distinct.items() if k[0] == m)
        expected.append([m, sizes[m], t, max(map(max, a)), max(map(sum, a)), len(a)])
    final = ["Total", sum(sizes.values()), sum(distinct.values()),
             max(x[3] for x in expected), max(x[4] for x in expected), "--"]
    require(list(table("counts", 6)) == [list(map(str, x)) for x in expected + [final]],
            "Arity maxima, counts or profile totals")
    theorem = paper.split(r"\label{thm:mixed}")[1].split(r"\end{theorem}")[0].replace(r"\,", "")
    require(r"\text{Classes}&" + "&".join(str(x[1]) for x in expected) in theorem and
            (r"\(" + str(final[1]) + r"\) classes") in theorem and
            (r"Exactly \(" + str(final[1] - final[2]) + r"\)") in theorem, "Theorem totals")
    require(r"m\le7,\qquad \max_y k_y\le9,\qquad \sum_y k_y\le28." in theorem and
            [max(sizes), final[3], final[4]] == [7, 9, 28], "Sharp bounds")
    require(len(seen) == 1074 and set(sizes) == set(range(2, 8)), "Census coverage")
    print("PASS mixed theorem and three printed census tables", flush=True)


def check_threshold_tables():
    """Recover the three threshold tables from the arity census."""
    import csv
    from collections import Counter
    paper = (ROOT.parent / "paper.tex").read_text(encoding="utf8")
    totals, by_m, strata, copies, strata_copies = [Counter() for _ in range(5)]
    with (ROOT / "catalogue" / "profiles.csv").open(encoding="ascii", newline="") as f:
        for rec in csv.DictReader(f):
            v = int(rec["labels"])
            profile = tuple(map(int, rec["arities"].split("-")))
            m = len(profile)
            s = sum(profile) - m
            n, c = int(rec["classes"]), int(rec["with_copies"])
            totals[v] += n
            copies[v] += c
            by_m[v, m] += n
            if v == 7:
                key = ("7", "2--6", r"\le6", "All") if s < 7 else ("7", "3--7", "7", "All")
            elif m < 5:
                key = "8", "2--4", r"\le7" if s < 8 else "8", "All"
            elif s < 8 and m < 7:
                key = "8", str(m), r"\le7", "All"
            else:
                text = ",".join(str(i) + ("^" + str(j) if j > 1 else "")
                                for i, j in sorted(Counter(profile).items()))
                key = "8", str(m), str(s), text
            strata[key] += n
            strata_copies[key] += c

    def rows(part):
        block = part.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0]
        for line in block.splitlines():
            if "&" in line:
                yield tuple(x.strip().replace("$", "").replace(r"\,", "")
                            for x in line.split(r"\\")[0].split("&"))

    for v in (7, 8):
        expected = (r"\((2," + str(v) + r")\)", f"{totals[v]:,}",
                    f"{totals[v]-copies[v]:,}", f"{copies[v]:,}", f"2--{v}")
        require(expected in list(rows(paper)), "Opening table")
    section = paper.split(r"\subsection{Counts and sharpness for the two larger alphabets}")[1]
    first, second = section.split(r"\begin{tabular}")[1:3]
    expected = {k + (str(n), str(strata_copies[k])) for k, n in strata.items()}
    require(len(expected) == 14 and sorted(rows(first)) == sorted(expected), "Disjoint census")
    expected = [(str(m), str(by_m[7, m]), str(by_m[8, m])) for m in range(2, 9)]
    expected.extend([("Total", str(totals[7]), str(totals[8])),
                     ("Distinct on Alice", *(str(totals[v]-copies[v]) for v in (7, 8)))])
    require(list(rows(second)) == expected, "Counts by active settings")
    print("PASS all seven-label and eight-label rows in three printed tables", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--integrity", action="store_true", help="check only file digests")
    ap.add_argument("--binary-cpp", action="store_true", help="add both threshold searches")
    ap.add_argument("--enumerate", action="store_true", help="run the small binary, ternary and mixed searches and check large records")
    ap.add_argument("--only", choices=["ternary", "binary", "rigid", "three", "plane", "higher", "four", "grids", "records", "orbits"],
                    help="run only this part of the exhaustive computation")
    args = ap.parse_args()
    require(__debug__, "Use Python without optimization")
    inputs()
    if args.integrity:
        return
    check_tables()
    check_threshold_tables()
    for comparison in ("scope.py", "mixed_prior.py"):
        print(run(ROOT, PY + [comparison]).strip(), flush=True)
    which = args.only
    if which and (args.enumerate or args.binary_cpp):
        ap.error("Use --only without --enumerate or --binary-cpp")
    with TemporaryDirectory() as td:
        tmp = Path(td) / "code"
        shutil.copytree(ROOT, tmp)
        if not which or which in ("records", "orbits"):
            print(run(tmp, PY + ["catalogue/read.py", "--summary"]).strip(), flush=True)
        if args.enumerate or which in ("records", "orbits"):
            folder = tmp / "catalogue"
            opts = PY + ["read.py", "--verify", build(folder, "records")]
            if which == "orbits":
                opts += ["--expand", str(folder / "explicit")]
            print(run(folder, opts).strip(), flush=True)
            if which == "orbits":
                tester = build(folder, "check-streams")
                for j in range(1, 13):
                    run(folder, [tester, str(j), str(folder / "explicit" / f"{j:02}.bin")])
                    print("PASS canonical orbits in shard", j, flush=True)
        if not which:
            for name, options in [("independent", ["--regenerate"] if args.enumerate else []),
                                  ("attain", []), ("check_examples", [])]:
                out = run(tmp, PY + [name + ".py"] + options)
                print(out.strip(), flush=True)
            pairs(tmp)
            rigid_rows()
        if which == "binary" or args.binary_cpp:
            binary(tmp)
        if args.enumerate or which:
            jobs = [("grids", grids), ("ternary", ternary), ("rigid", rigid),
                    ("three", triples), ("plane", plane), ("higher", higher), ("four", multiple)]
            for key, job in jobs:
                if not which or which == key:
                    job(tmp)
    inputs()
    print("PASS selected computations")


if __name__ == "__main__":
    main()
