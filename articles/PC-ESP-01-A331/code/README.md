# Reproduction

## Additional calculation

The combined record in [independent-output.txt](independent-output.txt) includes the output of [phase-165.py](phase-165.py). Run the programs below in order. Compare the phase computation with the last JSON object in that file and check the search and enumeration data separately.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Six numerator orbits survive the preliminary search at eight sets. A sharper trigonometric bound excludes all five nonbinary orbits.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 165-verify.cjs
    node 165-audit.cjs
    python -B phase-165.py

- [165-verify.cjs](165-verify.cjs) must match [165-results.json](165-results.json) as parsed JSON.
- Inputs for 165-audit.cjs include [165-results.json](165-results.json).
- [165-audit.cjs](165-audit.cjs) must match [165-audit.json](165-audit.json) as parsed JSON.
- The rational shift test phase-165.py reads the [candidate table](165-results.json).
- [phase-165.py](phase-165.py) has a [captured transcript](phase-165.py.stdout.txt).

Unit scaling can change the multiplicity. The two-cycle case requires enumeration of both components.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
