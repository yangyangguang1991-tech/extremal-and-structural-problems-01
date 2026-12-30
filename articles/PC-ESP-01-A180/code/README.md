# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -B independent-180.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

For one or two losses, the ordinary and strong minima coincide for pure states. With two losses and at least eight sites, the minimum exceeds floor(N/3) + 1 only at N = 8 and N = 11.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify-99.cjs
    python -B armstrong-designs.py

- [verify-99.cjs](verify-99.cjs) has a [captured transcript](verify-99.cjs.stdout.txt).
- [armstrong-designs.py](armstrong-designs.py) has a [captured transcript](armstrong-designs.py.stdout.txt).

The dimension formulas concern pure states with a common local dimension. The finite length-eleven exclusion uses the accompanying exhaustive enumeration.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
