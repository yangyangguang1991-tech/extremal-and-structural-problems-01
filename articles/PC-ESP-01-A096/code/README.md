# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

An exact test determines when a recursive coloring avoids the prescribed sums. A polynomial density argument identifies the first three asymptotic terms of the forcing length for each of three restrictions.

Run the following additional check from this directory.

    python -B ../local-tests.py

The [local checker](../local-tests.py) tests the coefficient formulas and distinguishes the three restrictions using exact sumsets. It builds violations directly from the recursive words when the test fails. The [results](../local-tests.txt) record 30 full comparisons for three through five colors and 9,860 constructed violations counted by parameter and choice of criterion. Each Boolean entry records whether a solution occurs, in the order of the three restrictions in the paper.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B schur-grid.py

- [schur-grid.py](schur-grid.py) has a [captured transcript](schur-grid.py.stdout.txt).

A tail index can become a converted summand. The proof must retain the correction term throughout the descent. In the upper bound the three cell translations in a row must agree.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
