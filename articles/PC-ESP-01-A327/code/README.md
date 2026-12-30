# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B minor.py 162.csv 1

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Two reductions and a quartic pair give independence for three classes of prime squares and a general lower bound. An additional rank calculation covers odd primes through 1000.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 162-verify.cjs
    node 162-audit.cjs

- [Prime table](162.csv) and [rank totals](162-verify.cjs.stderr.txt). The recorded CSV uses CRLF. Compare rows independent of line endings.
- [162-verify.cjs](162-verify.cjs) has a [captured transcript](162-verify.cjs.stdout.txt).
- [162-audit.cjs](162-audit.cjs) has a [captured transcript](162-audit.cjs.stdout.txt).

Individual nonzero reductions need not be jointly independent. The second extra column uses exactly two factors of two in the predecessor of the prime.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
