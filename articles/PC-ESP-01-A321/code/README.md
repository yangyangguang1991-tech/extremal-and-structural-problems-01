# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-321.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

The only nonconstant failure of finite attainment is a matching of positive edges with complementary endpoint masses. At half masses the weak-edge law gives an explicit growth constant.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 160E-verify.cjs
    node 158B-mixture.cjs
    node 158-identities.cjs
    node 158-verify.cjs
    python -B width-cross.py
    node 157M-verify.cjs
    node 158B-verify.cjs

- [160E-verify.cjs](160E-verify.cjs) has a [captured transcript](160E-verify.cjs.stdout.txt).
- [158B-mixture.cjs](158B-mixture.cjs) has a [captured transcript](158B-mixture.cjs.stdout.txt).
- [158-identities.cjs](158-identities.cjs) has a [captured transcript](158-identities.cjs.stdout.txt).
- [158-verify.cjs](158-verify.cjs) has a [captured transcript](158-verify.cjs.stdout.txt).
- [width-cross.py](width-cross.py) has a [captured transcript](width-cross.py.stdout.txt).
- [157M-verify.cjs](157M-verify.cjs) has a [captured transcript](157M-verify.cjs.stdout.txt).
- [158B-verify.cjs](158B-verify.cjs) has a [captured transcript](158B-verify.cjs.stdout.txt).

The chain tests evaluate predicted even dimensions and establish a strict gain there. They do not compute the exact maximizing dimensions.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
