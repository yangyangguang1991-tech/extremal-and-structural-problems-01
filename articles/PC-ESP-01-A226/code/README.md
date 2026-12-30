# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-226.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

A finite Chebyshev phase and a quadratic residual estimate enclose the limiting constant between 1.14190602524176547 and 1.14190602524176549.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify-137.cjs

- [verify-137.cjs](verify-137.cjs) has a [captured transcript](verify-137.cjs.stdout.txt).

The phase is a trial polynomial. The proof includes quadrature and arithmetic errors separately from the comparison theorem.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
