# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For odd multiples of fifteen the unit-budget row test alone forces the ordinary minus orbit. The positive exponent sum and its equality cases hold for all multiples of fifteen.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
    node 176-interval.cjs '[["classes",43,16,1100,470,972,15],["classes",19,7,470,370,972,15],["classes",2,4,370,263,972,15],["classes",2,3,263,247,972,15],["hole",2,3,247,0,982,15]]'
    node 176-check.cjs
    node 176-small.cjs
    node even-gap.cjs
    node even-small.cjs

- [Search regeneration](reconstruct.py) uses Python 3.11 and PowerShell 7.7 with pwsh on PATH. The [case list](search-records.json) names the C# inputs, PowerShell front ends, data and output hashes. Each run uses a fresh directory. Compare ordered records and canonical JSON digests. Timing messages are excluded. A single task name may be used in place of --all. Run these searches separately from the ordinary replay tests.
- [Standard error](176-interval.cjs.stderr.txt) for 176-interval.cjs.
- [176-interval.cjs](176-interval.cjs) must match [176-fifteen.json](176-fifteen.json) as parsed JSON.
- Inputs for 176-check.cjs include [176-fifteen.json](176-fifteen.json).
- [176-check.cjs](176-check.cjs) must match [176-check.json](176-check.json) as parsed JSON.
- Inputs for 176-small.cjs include [174-desc.jsonl](174-desc.jsonl).
- [176-small.cjs](176-small.cjs) must match [176-small.json](176-small.json) as parsed JSON.
- [even-gap.cjs](even-gap.cjs) has a [captured transcript](even-gap.cjs.stdout.txt).
- [even-small.cjs](even-small.cjs) has a [captured transcript](even-small.cjs.stdout.txt).

The even case uses the separate five-percent gap. Only the odd classification works directly from the stated interval tables.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
