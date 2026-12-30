# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The direct implication and the binary covering classification hold through sixteen terms, with additional cases through eighteen.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 170-gap.cjs
    node 170-limit.cjs
    node 170-cycles.cjs
    node 170-base.cjs
    node 170-orbits.cjs
    node 170-tiny.cjs
    node 169-count.cjs
    node 170-count.cjs
    node 170-review.cjs
    node 167-family.cjs
    node 167-audit.cjs
    node 167-verify.cjs
    node 167-check.cjs
    python -B orbit-check.py
    node 169-gap.cjs
    node 169-audit.cjs
    node 169B-gap.cjs
    node 169B-scan.cjs

- [Standard error](170-gap.cjs.stderr.txt) for 170-gap.cjs.
- [170-gap.cjs](170-gap.cjs) must match [170-gap.json](170-gap.json) as parsed JSON.
- [Standard error](170-limit.cjs.stderr.txt) for 170-limit.cjs.
- [170-limit.cjs](170-limit.cjs) must match [170-limit.json](170-limit.json) as parsed JSON.
- [170-cycles.cjs](170-cycles.cjs) must match [170-cycles.json](170-cycles.json) as parsed JSON.
- Inputs for 170-base.cjs include [170-base1.json](170-base1.json), [170-base2.json](170-base2.json).
- [170-base.cjs](170-base.cjs) has a [captured transcript](170-base.cjs.stdout.txt).
- [170-orbits.cjs](170-orbits.cjs) must match [170-orbits.json](170-orbits.json) as parsed JSON.
- [170-tiny.cjs](170-tiny.cjs) must match [170-tiny.json](170-tiny.json) as parsed JSON.
- [169-count.cjs](169-count.cjs) must match [169-count.json](169-count.json) as parsed JSON.
- [170-count.cjs](170-count.cjs) must match [170-count.json](170-count.json) as parsed JSON.
- Inputs for 170-review.cjs include [169-count.json](169-count.json), [170-base1.json](170-base1.json), [170-base2.json](170-base2.json), [170-count.json](170-count.json), [170-cycles.json](170-cycles.json), [170-gap.json](170-gap.json), [170-limit.json](170-limit.json), [170-orbits.json](170-orbits.json), [170-tiny.json](170-tiny.json).
- [170-review.cjs](170-review.cjs) must match [170-review.json](170-review.json) as parsed JSON.
- [167-family.cjs](167-family.cjs) must match [167-family.json](167-family.json) as parsed JSON.
- Inputs for 167-audit.cjs include [167-family.json](167-family.json).
- [167-audit.cjs](167-audit.cjs) must match [167-audit.json](167-audit.json) as parsed JSON.
- [167-verify.cjs](167-verify.cjs) must match [167-results.json](167-results.json) as parsed JSON.
- Inputs for 167-check.cjs include [167-family.json](167-family.json), [167-results.json](167-results.json).
- [167-check.cjs](167-check.cjs) must match [167-check.json](167-check.json) as parsed JSON.
- [orbit-check.py](orbit-check.py) has a [captured transcript](orbit-check.py.stdout.txt).
- [169-gap.cjs](169-gap.cjs) must match [169-gap.json](169-gap.json) as parsed JSON.
- [169-audit.cjs](169-audit.cjs) must match [169-audit.json](169-audit.json) as parsed JSON.
- [169B-gap.cjs](169B-gap.cjs) must match [169B-gap.json](169B-gap.json) as parsed JSON.
- [169B-scan.cjs](169B-scan.cjs) must match [169B-scan.json](169B-scan.json) as parsed JSON.

Includes the shorter classification, the full-orbit proof and the finite calculations. The independent object in the covering statement is a maximal period group.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
