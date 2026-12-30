# Reproduction

## Additional calculation

The combined record in [independent-output.txt](independent-output.txt) includes the output of [phase-164.py](phase-164.py). Run the programs below in order. Compare the phase computation with the last JSON object in that file and check the search and enumeration data separately.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

A finite search classifies constant coverings by six or seven rational Beatty sets. A rational test of shift differences eliminates the nonbinary lists separately.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 164-verify.cjs
    node 164-audit.cjs
    python -B phase-164.py

- [164-verify.cjs](164-verify.cjs) must match [164-results.json](164-results.json) as parsed JSON.
- [Standard error](164-audit.cjs.stderr.txt) for 164-audit.cjs.
- Inputs for 164-audit.cjs include [164-results.json](164-results.json).
- [164-audit.cjs](164-audit.cjs) has a [captured transcript](164-audit.cjs.stdout.txt).
- The rational shift test phase-164.py reads the [candidate table](164-results.json).
- [phase-164.py](phase-164.py) has a [captured transcript](phase-164.py.stdout.txt).

The two enumerations share the maximal period bounds. Projected collisions in the second shift search are checked in full.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
