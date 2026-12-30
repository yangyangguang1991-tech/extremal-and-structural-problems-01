# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -B independent-257.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Ordinary words subject to the deletion and pairwise distance tests have exact maxima 2, 10 and 2^(r-1)-r(r-2)+1 for ring lengths five, six and at least seven respectively.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node admissible-words.cjs
    node 151CE-verify.cjs

- [admissible-words.cjs](admissible-words.cjs) has a [captured transcript](admissible-words.cjs.stdout.txt).
- [151CE-verify.cjs](151CE-verify.cjs) has a [captured transcript](151CE-verify.cjs.stdout.txt).

The matching argument concerns a constrained binary code. Only upper bounds follow for general polytopes.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
