# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B minor.py 163.csv 1
    python -B interval9000.py

Compare the first command with the first line of [independent-output.txt](independent-output.txt). The second command reads [rank9000.csv](rank9000.csv) and must print the three integers 1116, 2337452 and 8999 in that order.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

A binary test covers all odd prime squares with prime at most 9000. The size of a support in an auxiliary relation grows at least logarithmically.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 163-verify.cjs
    node 163-audit.cjs
    node rank-alternate.cjs
    node 163-verify.cjs 9000 --csv
    node 163-audit.cjs --all

- [Binary rank summary](163-verify.cjs.stderr.txt) for the [prime list](163.csv). The second program samples ranks by default. Use node 163-audit.cjs --all to recheck every prime.
- [163-verify.cjs](163-verify.cjs) writes no standard output in its default mode.
- [163-audit.cjs](163-audit.cjs) has a [captured transcript](163-audit.cjs.stdout.txt).
- [rank-alternate.cjs](rank-alternate.cjs) has a [captured transcript](rank-alternate.cjs.stdout.txt).
- The extended [prime list](rank9000.csv) and [summary](summary9000.txt) cover 1116 odd primes. The alternate program checks the full range by a second elimination method. The [additional replay](all5000.txt) covers the 668 primes in the shorter table.

The passage to character coordinates may change support. Only the application to exact partitions uses the preprint of Tan and Zhang.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
