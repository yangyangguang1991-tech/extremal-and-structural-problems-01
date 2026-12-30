# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For every modulus through 8192, the positive sum in Conjecture 5.1 is at least the modulus. The study also classifies all equality cases.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
    node 180-compare.cjs
    node 180-brute.cjs
    python -B inclusive-check.py
    node inclusive-brute.cjs

- [Search regeneration](reconstruct.py) uses Python 3.11 and PowerShell 7.7 with pwsh on PATH. The [case list](search-records.json) names the C# inputs, PowerShell front ends, data and output hashes. Each run uses a fresh directory. Compare ordered records and canonical JSON digests. Timing messages are excluded. A single task name may be used in place of --all. Run these searches separately from the ordinary replay tests.
- Inputs for 180-compare.cjs include [174-desc.jsonl](174-desc.jsonl), [180-four.jsonl](180-four.jsonl), [180-one.jsonl](180-one.jsonl), [180-rest.jsonl](180-rest.jsonl).
- [180-compare.cjs](180-compare.cjs) must match [180-compare.json](180-compare.json) as parsed JSON.
- Inputs for 180-brute.cjs include [180-four.jsonl](180-four.jsonl), [180-one.jsonl](180-one.jsonl), [180-rest.jsonl](180-rest.jsonl).
- [180-brute.cjs](180-brute.cjs) must match [180-brute.json](180-brute.json) as parsed JSON.
- The inclusive computation requires PowerShell 7.7 with pwsh on PATH. Python compiles the embedded C# in a fresh directory. Allow several minutes.
- [inclusive-check.py](inclusive-check.py) has a [captured transcript](inclusive-check.py.stdout.txt).
- The independent enumeration through 80 reads the [inclusive search output](inclusive-check.py.stdout.txt) and checks the full survivor list.
- [inclusive-brute.cjs](inclusive-brute.cjs) has a [captured transcript](inclusive-brute.cjs.stdout.txt).

The joint search uses a strict budget. Equality is covered by a separate inclusive run. The unaided enumeration stops at 80.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
