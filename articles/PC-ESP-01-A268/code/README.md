# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Moving weights in both the quadratic and quartic flux estimates give a six-dimensional area ratio strictly below 1.42 from classical sharp Sobolev inequalities.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B moving-bounds.py
    node 152F-verify.cjs

- [moving-bounds.py](moving-bounds.py) has a [captured transcript](moving-bounds.py.stdout.txt).
- [152F-verify.cjs](152F-verify.cjs) has a [captured transcript](152F-verify.cjs.stdout.txt).

The bound is for the conformal setting. The separate one-list estimate of 1.607 is included for comparison.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Refined estimate

Under the same geometric hypotheses the refined estimate is $r<1.40334$.

Run these commands from the article directory, one level above this code directory.

    python -m pip install python-flint==0.9.0
    python -B local-tests.py

This script uses assertions. It compares the full beta moments with the proof margins and separately certifies the interval bounds using exact fractions. Compare the output with [local-tests.txt](../local-tests.txt) after normalizing line endings.
