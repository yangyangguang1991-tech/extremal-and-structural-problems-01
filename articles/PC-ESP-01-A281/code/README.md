# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The Onofri stability ratio in energy distance has a nontrivial minimizer in each real and CR model. At large distance the difference between squared distance and deficit has sharp logarithmic order.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 155F-verify.cjs

- [155F-verify.cjs](155F-verify.cjs) has a [captured transcript](155F-verify.cjs.stdout.txt).

The sharp centered coefficient and the unrestricted distance quotient have distinct denominators. The exact minimum is undetermined.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Additional exact calculation

This calculation starts with the moment formulas and checks the coefficient signs in both binomial and monomial bases.

Run this command from the article directory, one level above this code directory, with standard Python and assertions enabled.

    python -B local-tests.py

Compare the result with [local-tests.txt](../local-tests.txt) after normalizing line endings.
