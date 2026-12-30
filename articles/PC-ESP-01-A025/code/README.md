# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -B independent-025.py
    python -B check-gf16.py

Each program prints part of the combined record in [independent-output.txt](independent-output.txt). Compare the nonempty lines for each calculation separately.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

For fixed vector dimension the optimal total weights have orders q^k for hyperplanes and q^(3(k-2)) for projective lines.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 08.cjs

- [08.cjs](08.cjs) has a [captured transcript](08.cjs.stdout.txt).

The auxiliary weights must be subtracted as full integers before division. The pointwise reduction in the last layer serves a different purpose.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
