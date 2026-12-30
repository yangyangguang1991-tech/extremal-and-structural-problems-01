# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Common remaining positions give a weighted exclusion for the additional cases at seventeen through twenty terms.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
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

The new seventeen- and eighteen-term search treats a missing pair below modulus 1950. The cases at nineteen and twenty include the cycle search. The terminal coefficient check is separate from the enumeration.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
