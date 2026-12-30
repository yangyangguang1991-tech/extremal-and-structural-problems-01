"""Rebuild all retained one-sided Bell facets for Alice (2,7) and (2,8)."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

SRC = Path(__file__).resolve().parent
REF = json.loads((SRC / "reference.json").read_text(encoding="ascii"))
STAGES = {
    "seven-low": ["seven-planes.txt", "lower.retained.keys"],
    "seven-full": ["mixed.keys", "binary.keys"],
    "eight-low": ["low-retained-v8.txt"],
    "extend-five": ["extend-five.keys"],
    "extend-six": ["extend-six.keys"],
    "extend-seven": ["extend-seven.keys"],
    "22225": ["four-five.keys"],
    "222224": ["five-four.keys"],
    "22234": ["ternary-four.keys"],
    "22333": ["three-ternary.bin"],
    "222233": ["two-ternary.bin"],
    "2222223": ["six.weights", "six-binary.bin"],
    "22222222": ["eight-planes.txt", "eight-basis.keys"],
}
PARENTS = {
    "extend-five": ["seven-low", "seven-full"],
    "extend-six": ["seven-low", "seven-full"],
    "extend-seven": ["seven-full"],
}


def verify(out, name):
    data = (out / name).read_bytes()
    if not name.endswith(".bin"):
        data = data.replace(b"\r\n", b"\n")
    digest = hashlib.sha256(data).hexdigest()
    if digest != REF[name]["sha256"] or len(data) != REF[name]["bytes"]:
        raise ValueError(f"Mismatch for {name}. Observed SHA-256 {digest}")
    print(f"Verified {name} ({REF[name]['records']:,} records)", flush=True)


def extract(stream, marker, stop, dest):
    with stream.open(encoding="ascii") as source:
        for line in source:
            if line.strip() == "BEGIN_" + marker:
                break
        else:
            raise ValueError("Missing start of " + marker)
        with dest.open("w", encoding="ascii", newline="\n") as sink:
            for line in source:
                if line.strip() == stop:
                    break
                sink.write(line)
            else:
                raise ValueError("Missing end of " + marker)


def generate(stage, args, out):
    def run(label, command, stdout=None, stdin=None):
        print("Running", label, flush=True)
        start = time.monotonic()
        with (out / (label + ".log")).open("wb") as log:
            src = (out / stdin).open("rb") if stdin else None
            dst = (out / stdout).open("wb") if stdout else log
            try:
                subprocess.run(command, check=True, cwd=out, stdin=src,
                               stdout=dst, stderr=log, env={**os.environ, "EMIT": "1"})
            finally:
                if dst is not log:
                    dst.close()
                if src is not None:
                    src.close()
        print(f"Finished {label} in {time.monotonic()-start:.2f} s", flush=True)

    def native(name, *params, stdout=None, stdin=None):
        exe = out / (name + (".exe" if os.name == "nt" else ""))
        flags = ["-O3", "-std=c++17"]
        run(name + "-build", [shutil.which(args.cxx) or args.cxx, *flags,
                              SRC / (name + ".cpp"), "-o", exe])
        run(name, [exe, *params], stdout, stdin)

    def script(name, *params):
        result = name + ".out"
        run(name, [shutil.which(args.node) or args.node, "--max-old-space-size=3072",
                   SRC / (name + ".js"), *params], result)
        return out / result

    if stage == "seven-low":
        native("low-seven")
        result = script("seven-lower", "seven-planes.txt")
        extract(result, "RETAINED", "END_KEYS", out / "lower.retained.keys")
    elif stage == "seven-full":
        result = script("seven-full")
        extract(result, "MIXED", "BEGIN_BINARY", out / "mixed.keys")
        extract(result, "BINARY", "END_KEYS", out / "binary.keys")
    elif stage == "eight-low":
        native("low-eight")
    elif stage in ("extend-five", "extend-six"):
        m = "5" if stage == "extend-five" else "6"
        run(stage, [sys.executable, "-B", SRC / "extend.py", m], stage + ".keys")
    elif stage == "extend-seven":
        native(stage, "extension", ".", "extend-seven.keys")
    elif stage == "22225":
        run(stage, [sys.executable, "-B", SRC / "four-binary.py"], "four-five.keys")
    elif stage == "222224":
        native("five-binary")
    elif stage == "22234":
        native("ternary-four", stdout="ternary-four.keys")
    elif stage == "22333":
        native("three-ternary", stdout="three-ternary.bin")
    elif stage == "222233":
        native("two-ternary", "primary", "0", "all", "compact", stdout="two-ternary.bin")
    elif stage == "2222223":
        native("six-weights", stdout="six.weights")
        native("six-binary", "six.weights", "six-binary.bin")
    elif stage == "22222222":
        source = script("eight-planes")
        planes = json.loads(source.read_text(encoding="ascii"))["output"]
        with (out / "eight-planes.txt").open("w", encoding="ascii", newline="\n") as f:
            for i, row in enumerate(planes):
                print(i, *row, file=f)
        native("eight-basis", stdin="eight-planes.txt", stdout="eight-basis.keys")
    else:
        raise ValueError(stage)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Dedicated working directory")
    parser.add_argument("--stage", choices=STAGES, action="append",
                        help="Select one or more searches. The default runs all.")
    parser.add_argument("--cxx", default="g++", help="C++17 compiler (g++ or clang++)")
    parser.add_argument("--node", default="node", help="Node.js command")
    check = parser.add_mutually_exclusive_group()
    check.add_argument("--resume", action="store_true", help="Skip validated stages")
    check.add_argument("--verify", action="store_true", help="Only check output digests")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Python assertions must be enabled")
    if set(REF) != {name for files in STAGES.values() for name in files}:
        raise RuntimeError("Incomplete reference manifest")
    out = args.out.resolve()
    if out == SRC:
        parser.error("Use a separate output directory")
    out.mkdir(exist_ok=True, parents=True)
    done = set()

    def execute(stage):
        if stage in done:
            return
        for dep in PARENTS.get(stage, []):
            execute(dep)
        if args.resume:
            try:
                for name in STAGES[stage]:
                    verify(out, name)
                done.add(stage)
                return
            except (FileNotFoundError, ValueError):
                pass
        if not args.verify:
            generate(stage, args, out)
        for name in STAGES[stage]:
            verify(out, name)
        done.add(stage)

    for stage in args.stage or STAGES:
        execute(stage)


if __name__ == "__main__":
    main()
