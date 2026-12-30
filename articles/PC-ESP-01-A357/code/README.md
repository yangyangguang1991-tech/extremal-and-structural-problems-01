# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The original exponent sum bound holds through 4096. Isolated cycles with the stated budget are classified at all moduli.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
    node 174-dense.cjs
    node 174-compare.cjs
    node 174-orbit.cjs

- [Search regeneration](reconstruct.py) uses Python 3.11 and PowerShell 7.7 with pwsh on PATH. The [case list](search-records.json) names the C# inputs, PowerShell front ends, data and output hashes. Each run uses a fresh directory. Compare ordered records and canonical JSON digests. Timing messages are excluded. A single task name may be used in place of --all. Run these searches separately from the ordinary replay tests.
- [Standard error](174-dense.cjs.stderr.txt) for 174-dense.cjs.
- [174-dense.cjs](174-dense.cjs) must match [174-dense.json](174-dense.json) as parsed JSON.
- Inputs for 174-compare.cjs include [173-interval.cjs](173-interval.cjs), [174-dense.json](174-dense.json), [174-desc.jsonl](174-desc.jsonl).
- [174-compare.cjs](174-compare.cjs) must match [174-compare.json](174-compare.json) as parsed JSON.
- [174-orbit.cjs](174-orbit.cjs) must match [174-orbit.json](174-orbit.json) as parsed JSON.

Two decreasing searches overlap only through 1024. The orbit enumeration uses a separate recurrence.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
