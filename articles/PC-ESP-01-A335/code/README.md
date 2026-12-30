# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

One maximal period with at most fifteen occurrences forces a binary covering under the subset restriction. A divisor formula counts multiplicity three for binary families of arbitrary size.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 169-gap.cjs
    node 169-audit.cjs
    node 169B-gap.cjs
    node 169B-scan.cjs
    node 169-count.cjs
    python -B triple-weights.py
    node 167-family.cjs
    node 167-audit.cjs
    node 167-verify.cjs
    node 167-check.cjs
    python -B orbit-check.py

- [169-gap.cjs](169-gap.cjs) must match [169-gap.json](169-gap.json) as parsed JSON.
- [169-audit.cjs](169-audit.cjs) must match [169-audit.json](169-audit.json) as parsed JSON.
- [169B-gap.cjs](169B-gap.cjs) must match [169B-gap.json](169B-gap.json) as parsed JSON.
- [169B-scan.cjs](169B-scan.cjs) must match [169B-scan.json](169B-scan.json) as parsed JSON.
- [169-count.cjs](169-count.cjs) must match [169-count.json](169-count.json) as parsed JSON.
- [triple-weights.py](triple-weights.py) has a [captured transcript](triple-weights.py.stdout.txt).
- [167-family.cjs](167-family.cjs) must match [167-family.json](167-family.json) as parsed JSON.
- Inputs for 167-audit.cjs include [167-family.json](167-family.json).
- [167-audit.cjs](167-audit.cjs) must match [167-audit.json](167-audit.json) as parsed JSON.
- [167-verify.cjs](167-verify.cjs) must match [167-results.json](167-results.json) as parsed JSON.
- Inputs for 167-check.cjs include [167-family.json](167-family.json), [167-results.json](167-results.json).
- [167-check.cjs](167-check.cjs) must match [167-check.json](167-check.json) as parsed JSON.
- [orbit-check.py](orbit-check.py) has a [captured transcript](orbit-check.py.stdout.txt).

The two appendices supply the small-group and complete-orbit proofs. The complementary count and the divisor formula apply without a size limit only within the binary class.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
