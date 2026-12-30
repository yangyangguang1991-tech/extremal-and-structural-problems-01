# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A binomial external field gives a logarithmic order error for large moduli and a coefficient within order one over the squared modulus of the Gaussian constant on the rescaled grid.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B grid-support.py
    python -B gaussian-grid.py

- [grid-support.py](grid-support.py) has a [captured transcript](grid-support.py.stdout.txt).
- [gaussian-grid.py](gaussian-grid.py) has a [captured transcript](gaussian-grid.py.stdout.txt).

The theorem needs both scale parameters sufficiently large. General full-lattice moment criteria precede these calculations. The included finite examples use exact rational weights.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
