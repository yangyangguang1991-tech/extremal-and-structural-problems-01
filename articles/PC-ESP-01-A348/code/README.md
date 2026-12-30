# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

At exponential moduli with sufficiently small relative row deficits, four positive lifts exhaust the low-sum possibilities.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 172-orbits.cjs
    node 172-places.cjs
    python -B block-rows.py

- [172-orbits.cjs](172-orbits.cjs) must match [172-orbits.json](172-orbits.json) as parsed JSON.
- [172-places.cjs](172-places.cjs) must match [172-places.json](172-places.json) as parsed JSON.
- [block-rows.py](block-rows.py) has a [captured transcript](block-rows.py.stdout.txt).

The two lifts at the plus modulus have an explicit positive deficit. This asymptotic argument is independent of the separate calculation for all moduli.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
