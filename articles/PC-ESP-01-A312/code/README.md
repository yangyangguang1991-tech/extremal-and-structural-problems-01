# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The derivative of the scaled equal-tail width has sharp constant one over shapes at least one and a sharp median-dependent constant at shape one half.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 158-identities.cjs
    node 158-verify.cjs
    python -B width-cross.py

- [158-identities.cjs](158-identities.cjs) has a [captured transcript](158-identities.cjs.stdout.txt).
- [158-verify.cjs](158-verify.cjs) has a [captured transcript](158-verify.cjs.stdout.txt).
- [width-cross.py](width-cross.py) has a [captured transcript](width-cross.py.stdout.txt).

Two separate integer or rational polynomial checks support the curvature argument. The intermediate real shapes between one half and one are excluded.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
