# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The first quadratic switch is exactly the largest mass below half for which rank one is uniformly optimal at every correlation in the cylinder family.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B shape-bound.py
    node 157A-verify.cjs
    node 157M-verify.cjs
    node 157O-verify.cjs
    node 157Q-tail.cjs
    node 157Q-verify.cjs
    python -B rank-one-cross.py

- [shape-bound.py](shape-bound.py) has a [captured transcript](shape-bound.py.stdout.txt).
- [157A-verify.cjs](157A-verify.cjs) has a [captured transcript](157A-verify.cjs.stdout.txt).
- [157M-verify.cjs](157M-verify.cjs) has a [captured transcript](157M-verify.cjs.stdout.txt).
- [157O-verify.cjs](157O-verify.cjs) has a [captured transcript](157O-verify.cjs.stdout.txt).
- [157Q-tail.cjs](157Q-tail.cjs) has a [captured transcript](157Q-tail.cjs.stdout.txt).
- [157Q-verify.cjs](157Q-verify.cjs) has a [captured transcript](157Q-verify.cjs.stdout.txt).
- [rank-one-cross.py](rank-one-cross.py) has a [captured transcript](rank-one-cross.py.stdout.txt).

The proof includes integer enclosures of the critical shape and first switch, 9552 tail comparisons and two complete sign subdivisions. This is a comparison within the cylinder family.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
