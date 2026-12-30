# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For each fixed volume below one half the standardized upper integral is strictly unimodal in the gamma shape. The selected ranks pass through every point of any unbounded increasing grid.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B shape-bound.py
    node 157A-verify.cjs
    node 157-verify.cjs
    node 157F-verify.cjs
    node 157G-verify.cjs

- [shape-bound.py](shape-bound.py) has a [captured transcript](shape-bound.py.stdout.txt).
- [157A-verify.cjs](157A-verify.cjs) has a [captured transcript](157A-verify.cjs.stdout.txt).
- [157-verify.cjs](157-verify.cjs) has a [captured transcript](157-verify.cjs.stdout.txt).
- [157F-verify.cjs](157F-verify.cjs) has a [captured transcript](157F-verify.cjs.stdout.txt).
- [157G-verify.cjs](157G-verify.cjs) has a [captured transcript](157G-verify.cjs.stdout.txt).

A directed integer calculation supplies a threshold bound on 2080 shape intervals. The 2198 adjacent-rank tests are independent additional checks.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
