# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

An estimate uniform across half volume reduces the corrected low-correlation objective to cylinders whenever the smaller volume has a fixed positive lower bound.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 157-verify.cjs
    node 157F-verify.cjs
    node 157G-verify.cjs
    python -B shape-bound.py
    node 157J-verify.cjs
    node 157K-verify.cjs

- [157-verify.cjs](157-verify.cjs) has a [captured transcript](157-verify.cjs.stdout.txt).
- [157F-verify.cjs](157F-verify.cjs) has a [captured transcript](157F-verify.cjs.stdout.txt).
- [157G-verify.cjs](157G-verify.cjs) has a [captured transcript](157G-verify.cjs.stdout.txt).
- [shape-bound.py](shape-bound.py) has a [captured transcript](shape-bound.py.stdout.txt).
- [157J-verify.cjs](157J-verify.cjs) has a [captured transcript](157J-verify.cjs.stdout.txt).
- [157K-verify.cjs](157K-verify.cjs) has a [captured transcript](157K-verify.cjs.stdout.txt).

For arbitrary sets the smallness threshold can depend on that lower bound. The integer selection uses a quantitative loss in the variance of the coefficient distribution.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
