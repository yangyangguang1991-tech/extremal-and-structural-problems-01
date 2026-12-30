# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The direct branch reduces to three signed lists excluded by a cyclotomic congruence. The inverse branch at sixteen has no survivor.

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

The default single-vertex replay checks 1940 moduli with the cap sixteen. The archived component tables cover 990 of them. The cycle branch has a separate cap of eighteen.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
