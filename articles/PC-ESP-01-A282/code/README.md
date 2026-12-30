# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Sharp density estimates in two geometries imply a uniform squared L1 coefficient of 0.273, with ten dimension ranges certified by integer interval arithmetic.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 155G-verify.cjs
    node binary-check.cjs

- [155G-verify.cjs](155G-verify.cjs) has a [captured transcript](155G-verify.cjs.stdout.txt).
- [binary-check.cjs](binary-check.cjs) has a [captured transcript](binary-check.cjs.stdout.txt).

The table supplies lower bounds. Sharpness concerns the relative-entropy and kernel-energy statements.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Additional exact calculation

This calculation verifies the sharper table by exact subdivision in the Bernstein basis. It also checks the row bounds.

Run this command from the article directory, one level above this code directory, with standard Python and assertions enabled.

    python -B local-tests.py

Compare the result with [local-tests.txt](../local-tests.txt) after normalizing line endings.
