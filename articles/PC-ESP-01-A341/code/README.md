# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A vanishing denominator sum through twenty terms forces a nonempty zero-sum subset. A maximal reduced period occurring at most twenty times forces the binary covering.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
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
    node 171-words.cjs
    node 171-wordcheck.cjs
    node 171-thin.cjs
    node 171-end.cjs 171-cycles.jsonl 171-rerun.jsonl
    node 171-count.cjs
    node 171-sharp.cjs
    node 171-review.cjs
    python -B independent-subsets.py
    python -B chain-constants.py

- [Search regeneration](reconstruct.py) uses Python 3.11 and PowerShell 7.7 with pwsh on PATH. The [case list](search-records.json) names the C# inputs, PowerShell front ends, data and output hashes. Each run uses a fresh directory. Compare ordered records and canonical JSON digests. Timing messages are excluded. A single task name may be used in place of --all. Run these searches separately from the ordinary replay tests.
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
- [Standard error](171-words.cjs.stderr.txt) for 171-words.cjs.
- The ordered output of 171-words.cjs must agree with [171-roots.jsonl](171-roots.jsonl). The [summary](171-words.json) is on standard error.
- [171-words.cjs](171-words.cjs) has a [captured transcript](171-words.cjs.stdout.txt).
- Inputs for 171-wordcheck.cjs include [171-roots.jsonl](171-roots.jsonl), [171-words.json](171-words.json).
- [171-wordcheck.cjs](171-wordcheck.cjs) must match [171-wordcheck.json](171-wordcheck.json) as parsed JSON.
- [Standard error](171-thin.cjs.stderr.txt) for 171-thin.cjs.
- Inputs for 171-thin.cjs include [171-roots.jsonl](171-roots.jsonl).
- The ordered output of 171-thin.cjs must agree with [171-seeds.jsonl](171-seeds.jsonl). The [summary](171-thin.json) is on standard error.
- [171-thin.cjs](171-thin.cjs) has a [captured transcript](171-thin.cjs.stdout.txt).
- Inputs for 171-end.cjs include [171-cycles.jsonl](171-cycles.jsonl), [171-rerun.jsonl](171-rerun.jsonl).
- [171-end.cjs](171-end.cjs) must match [171-end.json](171-end.json) as parsed JSON.
- [171-count.cjs](171-count.cjs) must match [171-count.json](171-count.json) as parsed JSON.
- [171-sharp.cjs](171-sharp.cjs) must match [171-sharp.json](171-sharp.json) as parsed JSON.
- Inputs for 171-review.cjs include [171-count.cjs](171-count.cjs), [171-count.json](171-count.json), [171-cycles.jsonl](171-cycles.jsonl), [171-end.cjs](171-end.cjs), [171-end.json](171-end.json), [171-gap.json](171-gap.json), [171-main.jsonl](171-main.jsonl), [171-rerun.jsonl](171-rerun.jsonl), [171-roots.jsonl](171-roots.jsonl), [171-seeds.jsonl](171-seeds.jsonl), [171-selftest.jsonl](171-selftest.jsonl), [171-sharp.cjs](171-sharp.cjs), [171-sharp.json](171-sharp.json), [171-thin.json](171-thin.json), [171-wide.jsonl](171-wide.jsonl), [171-wordcheck.json](171-wordcheck.json), [171-words.json](171-words.json).
- [171-review.cjs](171-review.cjs) must match [171-review.json](171-review.json) as parsed JSON.
- The separate coefficient check uses the [cycle leaves](171-cycles.jsonl).
- [independent-subsets.py](independent-subsets.py) has a [captured transcript](independent-subsets.py.stdout.txt).
- [chain-constants.py](chain-constants.py) has a [captured transcript](chain-constants.py.stdout.txt).

Computer-assisted proof including the smaller cases. Distinguish the multiple covering result from the prior work on partitions. The unrestricted size remains outside the proof.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
