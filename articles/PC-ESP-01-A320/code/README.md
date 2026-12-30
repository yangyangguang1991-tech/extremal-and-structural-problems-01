# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-320.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

The first orientation difference has an edge integral expansion retaining weak-edge factors. Three half-mass vertices have a closed leading coefficient.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 160D-verify.cjs
    node 158B-mixture.cjs

- [160D-verify.cjs](160D-verify.cjs) has a [captured transcript](160D-verify.cjs.stdout.txt).
- [158B-mixture.cjs](158B-mixture.cjs) has a [captured transcript](158B-mixture.cjs.stdout.txt).

The direct mixture gives 18 finite checks of the chain formula and shares interval arithmetic with the pair calculation.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
