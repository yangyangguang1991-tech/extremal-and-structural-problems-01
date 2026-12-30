# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A weighted comparison of Gram matrix blocks bounds the excess trace by two plus four thirds of the sum of the local linear entropies. This gives the full channel comparison for p at least 4d divided by 4d plus 7.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B swap-test.py

- [swap-test.py](swap-test.py) has a [captured transcript](swap-test.py.stdout.txt).
- The optional [numerical test](tripartite.py) uses NumPy 2.3.5 with Python 3.12.14. Run python tripartite.py separately. The [observed result](tripartite.py.stdout) reports the state count and tolerance. Floating-point tests cannot certify the inequalities.

The general channel problem below this threshold remains undecided by these arguments. The near-product and low-purity criteria hold independently of the threshold.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
