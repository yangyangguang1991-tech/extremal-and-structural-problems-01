# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-297.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Thirty direct enclosures of the half-volume score have positive deficits. At rank 8192 the five normalized ratios lie strictly between one and 1.00012.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 157L-verify.cjs

- [157L-verify.cjs](157L-verify.cjs) has a [captured transcript](157L-verify.cjs.stdout.txt).

This finite check uses the classical Kibble mixture. It does not prove the asymptotic coefficient or a statement about arbitrary sets.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
