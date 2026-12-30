# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For all moduli with representative sum at most 1.01 times the modulus, a minimum row of 0.967 permits two orbit families and two sets at eleven.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B reconstruct.py --list
    python -B reconstruct.py --all
    node 173-fraction.cjs --sharp
    node 173-box.cjs --sharp
    node 173-box2.cjs --sharp
    node 173-interval.cjs
    node 173-sharp-review.cjs
    python -B budget-constants.py

- [Search regeneration](reconstruct.py) uses Python 3.11 and PowerShell 7.7 with pwsh on PATH. The [case list](search-records.json) names the C# inputs, PowerShell front ends, data and output hashes. Each run uses a fresh directory. Compare ordered records and canonical JSON digests. Timing messages are excluded. A single task name may be used in place of --all. Run these searches separately from the ordinary replay tests.
- Use the --sharp option for 173-fraction.cjs to check the 0.967 threshold.
- [Standard error](173-fraction.cjs.stderr.txt) for 173-fraction.cjs.
- [173-fraction.cjs](173-fraction.cjs) must match [173-fracsharp.json](173-fracsharp.json) as parsed JSON.
- Use the --sharp option for 173-box.cjs to check the 0.967 threshold.
- [173-box.cjs](173-box.cjs) must match [173-midsharp.json](173-midsharp.json) as parsed JSON.
- Use the --sharp option for 173-box2.cjs to check the 0.967 threshold.
- [173-box2.cjs](173-box2.cjs) must match [173-midsharp2.json](173-midsharp2.json) as parsed JSON.
- [173-interval.cjs](173-interval.cjs) has a [captured transcript](173-interval.cjs.stdout.txt).
- Inputs for 173-sharp-review.cjs include [173-fracsharp.json](173-fracsharp.json), [173-interval.cjs](173-interval.cjs), [173-midsharp.json](173-midsharp.json), [173-midsharp2.json](173-midsharp2.json), [173-sharp.jsonl](173-sharp.jsonl).
- [173-sharp-review.cjs](173-sharp-review.cjs) must match [173-sharp-review.json](173-sharp-review.json) as parsed JSON.
- [budget-constants.py](budget-constants.py) has a [captured transcript](budget-constants.py.stdout.txt).

Credits the published sign counterexample and the subcritical method of Tan and Zhang. The optimality concerns the exceptional minimum outside the families, not the sum allowance.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
