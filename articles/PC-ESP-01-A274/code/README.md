# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-274.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Integer and quadratic-field calculations verify eight classical spherical designs and their nonnegative mass tests. Each satisfies the hypotheses of the accompanying analytic transfer argument.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 154D-verify.cjs

- [154D-verify.cjs](154D-verify.cjs) has a [captured transcript](154D-verify.cjs.stdout.txt).

The configurations are previously known. The exact program checks finite cubature and polynomial identities only. The included analytic proof overlaps the general design article.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Zonal coefficients

From the article directory, one level above this directory, run the following with assertions enabled.

    python -B local-tests.py

This calculation uses exact rational arithmetic to check all eight normalized polynomials. Compare with [local-tests.txt](../local-tests.txt) after normalizing line endings.
