# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Near complementary volumes the optimal rank has bounded absolute error relative to the leading formula. Neighboring switches are ordered and have negative derivative in squared correlation.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 158-identities.cjs
    node 158-verify.cjs
    python -B width-cross.py
    node 157M-verify.cjs
    node 158B-verify.cjs

- [158-identities.cjs](158-identities.cjs) has a [captured transcript](158-identities.cjs.stdout.txt).
- [158-verify.cjs](158-verify.cjs) has a [captured transcript](158-verify.cjs.stdout.txt).
- [width-cross.py](width-cross.py) has a [captured transcript](width-cross.py.stdout.txt).
- [157M-verify.cjs](157M-verify.cjs) has a [captured transcript](157M-verify.cjs.stdout.txt).
- [158B-verify.cjs](158B-verify.cjs) has a [captured transcript](158B-verify.cjs.stdout.txt).

The asymptotics are uniform on compact normal quantile ranges with squared correlation bounded away from one. The proofs of the prerequisite comparisons are included.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
