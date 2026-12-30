"""Verify the accompanying proof data. Each stage runs in a fresh interpreter."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STAGES = (
    ("comparisons.py", "unrestricted constructions and deletion identity"),
    ("couplings.py", "printed endpoint couplings and all ten deletion models"),
    ("anc/independent_classical.py", "deterministic inequalities and integer flows"),
    ("anc/independent/anchor.py", "printed centers, rows, prices, indices and endpoints"),
    ("anc/support/prices.py", "supporting prices and local transitions"),
    ("anc/support/verify.py", "algebraic root, support, equality and stability"),
    ("anc/independent/reconstruct.py", "independent reconstruction and strict margins"),
)


def integrity():
    inputs = {ROOT / "paper.tex", ROOT / "article.tex", HERE / "requirements.txt"}
    inputs.update(p for p in HERE.rglob("*") if p.suffix in {".py", ".json"} and p.is_file())
    remaining = {p.relative_to(ROOT).as_posix() for p in inputs}
    for row in (HERE / "inputs.sha256").read_text("ascii").splitlines():
        digest, name = row.split("  ", 1)
        if name not in remaining or not (ROOT / name).resolve().is_relative_to(ROOT):
            raise ValueError("Unexpected input " + name)
        remaining.remove(name)
        # Canonical LF for text that Git may have checked out with CRLF.
        data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("Digest mismatch for " + name)
    if remaining:
        raise ValueError("Unlisted inputs " + repr(sorted(remaining)))
    print("PASS source and data digests", len(inputs), flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    ap = argparse.ArgumentParser(description=__doc__)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--integrity", action="store_true", help="check inputs only")
    mode.add_argument("--int64", action="store_true", help="integer reference contractions")
    ap.add_argument("--verbose", action="store_true", help="show intermediate bounds")
    args = ap.parse_args()
    integrity()
    if args.integrity:
        return
    env = os.environ.copy()
    for lib in ("OMP", "MKL", "OPENBLAS", "BLIS", "NUMEXPR"):
        env[lib + "_NUM_THREADS"] = "1"
    for script, claim in STAGES:
        cmd = [sys.executable, "-B", "-X", "utf8", "-u", script]
        if args.int64 and script.endswith("/verify.py"):
            cmd.append("--int64")
        result = subprocess.run(cmd, cwd=HERE, env=env,
                                stdout=None if args.verbose else subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        if result.returncode:
            if result.stdout:
                sys.stderr.buffer.write(result.stdout)
            raise SystemExit("Failed stage " + script)
        print("PASS " + claim, flush=True)
    integrity()
    print("All computations passed under the arithmetic assumptions in Appendices A to D.")


if __name__ == "__main__":
    main()
