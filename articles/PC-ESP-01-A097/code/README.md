# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Swap sectors give a three-site output comparison at high noise and negative contraction. Additional qubit eigenvalue bounds give the full parameter range for local ranks at most two.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B swap-test.py

- [swap-test.py](swap-test.py) has a [captured transcript](swap-test.py.stdout.txt).
- The optional [numerical test](tripartite.py) uses NumPy 2.3.5 with Python 3.12.14. Run python tripartite.py separately. The [observed result](tripartite.py.stdout) reports the state count and tolerance. Floating-point tests cannot certify the inequalities.

The two-copy and qubit channel results overlap Eriksson and the compatible marginal theorem of Song and Chen. The first-layer comparison at arbitrary length only covers specified prefixes.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
