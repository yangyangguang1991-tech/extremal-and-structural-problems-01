# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-209.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

For all odd moduli the maximum order omitting a specified class differs from n times one minus the half-angle sine by at most order n^(1/3) log^(2/3)(2n). A polytope describes noncritical limit laws.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify-121.cjs

- [verify-121.cjs](verify-121.cjs) has a [captured transcript](verify-121.cjs.stdout.txt).

Exact exclusion uses interpolation. Vanishing limiting mass by itself is insufficient. The optimal remainder for omission is open.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
