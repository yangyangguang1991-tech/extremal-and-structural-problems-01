# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The test in this directory checks the main argument for the third derivative in degree two through p = 1/640. The [appendix](../taylor-signs.md) extends the result through p = 1/71 and treats every higher odd order. For the two bounds in that proof, run the [exact check](../sign-bounds.py) and compare the [expected values](../sign-bounds.txt).

    python -B ../sign-bounds.py

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B taylor-test.py

- [taylor-test.py](taylor-test.py) has a [captured transcript](taylor-test.py.stdout.txt).

This counters the full-sequence interpretation. The same-parity signs in this example are consistent with the weaker conjecture.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
