# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-294.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

In a compact interval strictly below half volume the optimal rank is clipped by dimension and changes across analytic curves. The leading speed has relative error of order one over rank.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B shape-bound.py
    node 157H-verify.cjs
    node 157-verify.cjs
    node 157F-verify.cjs
    node 157G-verify.cjs

- [shape-bound.py](shape-bound.py) has a [captured transcript](shape-bound.py.stdout.txt).
- [157H-verify.cjs](157H-verify.cjs) has a [captured transcript](157H-verify.cjs.stdout.txt).
- [157-verify.cjs](157-verify.cjs) has a [captured transcript](157-verify.cjs.stdout.txt).
- [157F-verify.cjs](157F-verify.cjs) has a [captured transcript](157F-verify.cjs.stdout.txt).
- [157G-verify.cjs](157G-verify.cjs) has a [captured transcript](157G-verify.cjs.stdout.txt).

The speed is a derivative in squared correlation at zero. The ten explicit brackets do not provide a universal correlation threshold.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
