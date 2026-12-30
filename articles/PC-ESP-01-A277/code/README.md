# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A centered entropy relaxation attains its maximum. A trace of the stability inequalities excludes a neighborhood of the scalar moment matrix for nonconstant stable densities. A separate antipodal bound gives a quantitative gap for arbitrary odd components when the even part is at most 4.5 in dimension three or 5.5 in dimension four.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 155B-verify.cjs
    node 155A-verify.cjs
    python -B antipodal.py
    python -B cap-threshold.py

- The [antipodal supplement](../cap-threshold.md) strengthens the bounds. Build its [TeX source](../cap-threshold.tex) twice with pdfLaTeX from the article directory. The final Python command checks all scalar margins using exact fractions.
- [155B-verify.cjs](155B-verify.cjs) has a [captured transcript](155B-verify.cjs.stdout.txt).
- [155A-verify.cjs](155A-verify.cjs) has a [captured transcript](155A-verify.cjs.stdout.txt).
- [antipodal.py](antipodal.py) has a [captured transcript](antipodal.py.stdout.txt).
- [cap-threshold.py](cap-threshold.py) has a [captured transcript](cap-threshold.py.stdout.txt).

The relaxation gives an upper bound for the exponential problem. Its positivity alone would not answer the original question.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Larger exclusion intervals

The Node.js trace comparison uses 2/5 in both dimensions. To verify the sharper trace bounds, run the following from the article directory with assertions enabled.

    python -B local-tests.py

This second calculation also checks the concentration levels by a different zonal formula and the antipodal margins. Compare with [local-tests.txt](../local-tests.txt) after normalizing line endings.
