# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-307.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

The second singular value grows by at least the smallest multiplier, strictly for a nonconstant multiplier under the stated conditions.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 157V-verify.cjs

- [157V-verify.cjs](157V-verify.cjs) has a [captured transcript](157V-verify.cjs.stdout.txt).

The comparison uses positivity up to order two and log-supermodularity of the multiplier. The integer tests illustrate the proof.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
