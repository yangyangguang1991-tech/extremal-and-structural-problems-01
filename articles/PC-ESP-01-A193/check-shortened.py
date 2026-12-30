"""Verify both copies of the shortened-code table and the direct search report."""
import argparse
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
code = root / "code"
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--run", action="store_true", help="Regenerate the enumeration using Node.js")
opt = ap.parse_args()
text = (code / "support-eight.cjs.stdout.txt").read_text(encoding="utf-8-sig")
if opt.run:
    run = subprocess.run(["node", "support-eight.cjs"], cwd=code, capture_output=True,
                         check=True, text=True, encoding="utf-8")
    if run.stderr:
        raise ValueError(run.stderr)
    generated = run.stdout
    # Node versions can format the final object differently.
    if generated.splitlines()[:11] != text.splitlines()[:11]:
        raise ValueError("New slice counts differ")
    text = generated
if text.splitlines()[0] != "five 426":
    raise ValueError("Five-coordinate count")
columns = [tuple(map(int, row.split())) for row in text.splitlines()[1:11]]
if any(len(x) != 3 for x in columns) or [x[0] for x in columns] != list(range(7, 17)):
    raise ValueError("Sizes or number of columns")
for name in ["paper.md", "paper.tex"]:
    raw = (root / name).read_text(encoding="utf-8-sig")
    for label, numbers in zip(["size", "all", "kept"], zip(*columns)):
        pattern = r"\\text\{" + label + r"\}" + "".join(r"\s*&\s*"+str(x) for x in numbers) + r"\s*(?:\\\\|\\end\{array\})"
        if len(re.findall(pattern, raw)) != 1:
            raise ValueError((name, label, numbers))
print("Shortened classes", sum(c[1] for c in columns), "retained", sum(c[2] for c in columns))
print("All ten sizes agree in the search report, Markdown and TeX.")
