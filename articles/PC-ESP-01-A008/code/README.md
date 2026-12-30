# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-008.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Two constructions give exponent one at fixed field size. The polynomial upper bound here is weaker than the constant-factor order estimate in the companion paper.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node weight-exponent.cjs

- [weight-exponent.cjs](weight-exponent.cjs) has a [captured transcript](weight-exponent.cjs.stdout.txt).

Retain the mask for the local zero inputs. The prime used for the second construction must split and exceed the difference norms.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
