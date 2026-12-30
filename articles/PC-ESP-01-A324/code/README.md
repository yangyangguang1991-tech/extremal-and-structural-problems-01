# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B minor.py 161B.csv 1

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

A block decomposition and modular rank certificates address rational independence for all moduli from 3 through 8192.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 161B-verify.cjs
    python -B audit-table.py

- [Aggregate counts](161B-verify.cjs.stderr.txt) are sent to standard error. The [parameter table](161B.csv) is checked separately.
- [161B-verify.cjs](161B-verify.cjs) writes no standard output in its default mode.
- [audit-table.py](audit-table.py) has a [captured transcript](audit-table.py.stdout.txt).

A stored rank is a claim. Full rank follows from the matrix run. A rank drop at a single auxiliary prime would be inconclusive.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
