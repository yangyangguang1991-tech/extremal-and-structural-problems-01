# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-269.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

A centered sharp Sobolev input and six lists of coefficients yield a six-dimensional area ratio strictly below 1.298.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B centered-bounds.py
    node 152G-verify.cjs

- [centered-bounds.py](centered-bounds.py) has a [captured transcript](centered-bounds.py.stdout.txt).
- [152G-verify.cjs](152G-verify.cjs) has a [captured transcript](152G-verify.cjs.stdout.txt).

The stronger estimate assumes Theorem 1.1 of the Wei, Yan and Ye preprint. The exact calculations independently recompute the weighted moments in two polynomial bases.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Refined estimate

Assuming the sharp centered inequality of Wei, Yan and Ye, the refined estimate is $r<1.29788$.

Run these commands from the article directory, one level above this code directory.

    python -m pip install python-flint==0.9.0
    python -B local-tests.py

This script uses assertions. It compares the full beta moments with the proof margins and separately certifies the interval bounds using exact fractions. Compare the output with [local-tests.txt](../local-tests.txt) after normalizing line endings.
