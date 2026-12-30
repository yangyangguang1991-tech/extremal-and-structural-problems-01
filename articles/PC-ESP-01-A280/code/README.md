# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Redistribution across hemispheres gives a negative entropy gap at absolute directional moment at least 0.958 in dimension three or 0.987 in dimension four.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 155E-verify.cjs
    python -B hemisphere.py

- [155E-verify.cjs](155E-verify.cjs) has a [captured transcript](155E-verify.cjs.stdout.txt).
- [hemisphere.py](hemisphere.py) has a [captured transcript](hemisphere.py.stdout.txt).

Intermediate moments remain possible. The finite calculations verify the spectral level and endpoint errors.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Additional exact calculation

The rational calculation uses both the degree-two correction and an extended sum of even degrees through 400.

Run this command from the article directory, one level above this code directory, with standard Python and assertions enabled.

    python -B local-tests.py

Compare the result with [local-tests.txt](../local-tests.txt) after normalizing line endings.
