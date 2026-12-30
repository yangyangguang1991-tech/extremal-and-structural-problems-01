# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

An integer check covers 14953 continuous intervals and a separate search covers 2045 even moduli.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
    node even-gap.cjs
    node even-small.cjs
    node 175-even.cjs
    node 175-check.cjs
    node 175-small-check.cjs

- [Search regeneration](reconstruct.py) uses Python 3.11 and PowerShell 7.7 with pwsh on PATH. The [case list](search-records.json) names the C# inputs, PowerShell front ends, data and output hashes. Each run uses a fresh directory. Compare ordered records and canonical JSON digests. Timing messages are excluded. A single task name may be used in place of --all. Run these searches separately from the ordinary replay tests.
- [even-gap.cjs](even-gap.cjs) has a [captured transcript](even-gap.cjs.stdout.txt).
- [even-small.cjs](even-small.cjs) has a [captured transcript](even-small.cjs.stdout.txt).
- [Standard error](175-even.cjs.stderr.txt) for 175-even.cjs.
- [175-even.cjs](175-even.cjs) must match [175-even.json](175-even.json) as parsed JSON.
- Inputs for 175-check.cjs include [175-even.json](175-even.json).
- [175-check.cjs](175-check.cjs) must match [175-check.json](175-check.json) as parsed JSON.
- [Standard error](175-small-check.cjs.stderr.txt) for 175-small-check.cjs.
- Inputs for 175-small-check.cjs include [175-small.jsonl](175-small.jsonl).
- [175-small-check.cjs](175-small-check.cjs) must match [175-small-check.json](175-small-check.json) as parsed JSON.

The additional 11931 intervals and the two other small searches establish the weaker 0.97 sine threshold only.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
