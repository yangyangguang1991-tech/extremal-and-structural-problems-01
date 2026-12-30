# Reproduction

## Additional calculation

The combined record in [independent-output.txt](independent-output.txt) includes the output of [phase-166.py](phase-166.py). Run the programs below in order. Compare the phase computation with the last JSON object in that file and check the search and enumeration data separately.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

For nine sets only the binary covering survives. A three-term phase argument forces a positive second doubling step when both relevant row sums are at most seven sixths.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 166-verify.cjs
    node 166-audit.cjs
    python -B phase-166.py

- [166-verify.cjs](166-verify.cjs) must match [166-results.json](166-results.json) as parsed JSON.
- Inputs for 166-audit.cjs include [166-results.json](166-results.json).
- [166-audit.cjs](166-audit.cjs) must match [166-audit.json](166-audit.json) as parsed JSON.
- The rational shift test phase-166.py reads the [candidate table](166-results.json).
- [phase-166.py](phase-166.py) has a [captured transcript](phase-166.py.stdout.txt).

The sign conclusion follows from keeping both deficits in the first row. The independent shift enumeration uses the smaller threshold of seventeen sixteenths.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
