# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The largest modulus with one missing doubling successor grows as four to the power n/3 up to constants. The upper coefficient is 42.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 171-sharp.cjs
    python -B chain-constants.py

- [171-sharp.cjs](171-sharp.cjs) must match [171-sharp.json](171-sharp.json) as parsed JSON.
- [chain-constants.py](chain-constants.py) has a [captured transcript](chain-constants.py.stdout.txt).

The construction contains a full orbit. It does not give a lower bound for the variant forbidding all full orbits.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
