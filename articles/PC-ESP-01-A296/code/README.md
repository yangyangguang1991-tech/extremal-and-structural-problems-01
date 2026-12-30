# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The optimal continuous scale has linear coefficient 3(1+s)/(5-s) in the normal quantile. The first-order probability and switch expansions are uniform on compact squared-correlation intervals below one.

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

The high-rank expansion covers fixed correlations. The extra conclusion for all sets uses the low-correlation theorem, reproduced in this article.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
