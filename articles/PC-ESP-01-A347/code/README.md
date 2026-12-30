# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Shifted-prime divisors give a superpolynomial lower construction. The common denominator of a nonbinary covering is subexponential in its size.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 172-places.cjs
    node 172-construct.cjs
    node 172-check.cjs
    python -B block-rows.py
    python -B orbit-check.py

- [172-places.cjs](172-places.cjs) must match [172-places.json](172-places.json) as parsed JSON.
- [172-construct.cjs](172-construct.cjs) must match [172-construct.json](172-construct.json) as parsed JSON.
- Inputs for 172-check.cjs include [172-construct.json](172-construct.json).
- [172-check.cjs](172-check.cjs) must match [172-check.json](172-check.json) as parsed JSON.
- [block-rows.py](block-rows.py) has a [captured transcript](block-rows.py.stdout.txt).
- [orbit-check.py](orbit-check.py) has a [captured transcript](orbit-check.py.stdout.txt).

The improved exponent uses the auxiliary-scale comparison in the unconditional proof by Fan and Pollack. The construction lacks the phase and subset restrictions of the covering problem.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
