# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Any eleven auxiliary cyclotomic columns are rationally independent. Distinct cycles on the same support admit a decomposition into at least three cycles.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 163-verify.cjs
    node 163-audit.cjs
    node rank-alternate.cjs
    python -B cycle-mass.py
    node 163-verify.cjs 9000 --csv
    node 163-audit.cjs --all

- [Binary rank summary](163-verify.cjs.stderr.txt) for the [prime list](163.csv). The second program samples ranks by default. Use node 163-audit.cjs --all to recheck every prime.
- [163-verify.cjs](163-verify.cjs) writes no standard output in its default mode.
- [163-audit.cjs](163-audit.cjs) has a [captured transcript](163-audit.cjs.stdout.txt).
- [rank-alternate.cjs](rank-alternate.cjs) has a [captured transcript](rank-alternate.cjs.stdout.txt).
- [cycle-mass.py](cycle-mass.py) has a [captured transcript](cycle-mass.py.stdout.txt).
- The extended [prime list](rank9000.csv) and [summary](summary9000.txt) cover 1116 odd primes. The alternate program checks the full range by a second elimination method. The [additional replay](all5000.txt) covers the 668 primes in the shorter table.

Check the thresholds on the three product ranges and the exact sum of cycle weights. This result does not apply directly to eleven individual L-values.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
