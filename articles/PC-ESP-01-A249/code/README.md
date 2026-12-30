# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Starting at the maximal radius is possible with affine phases at six sites and from eight upward. Five sites are obstructed. Analytic paths exist at five and seven. Cyclic seven-site paths with a common center fail for arbitrary initial angles.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 150C-verify.cjs
    python -B cyclic-center.py

- [150C-verify.cjs](150C-verify.cjs) has a [captured transcript](150C-verify.cjs.stdout.txt).
- [cyclic-center.py](cyclic-center.py) has a [captured transcript](cyclic-center.py.stdout.txt).

The group, common eigenbasis and cosine law are fixed. The cyclic obstruction uses exact Hermitian certificates and leaves the unrestricted seven-site case open.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
