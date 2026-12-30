# Evidence by file

[Entry](README.md)  /  [Replay instructions](../../REPRODUCING.md)

The run register distinguishes supplied comparison data, captured transcripts and files without a test. Only commands in the [replay register](../../checks.json) are run by the verifier.

| Program or data | Evidence | Scope |
|---|---|---|
| [168-audit.cjs](evidence/168-audit.cjs) | Recorded JSON matched | [Record](outputs/168-audit.cjs.json) / [stdout](outputs/168-audit.cjs.stdout.txt) / one run |
| [168-audit.json](evidence/168-audit.json) | Stored data | Data file |
| [168-orbits.cjs](evidence/168-orbits.cjs) | Recorded JSON matched | [Record](outputs/168-orbits.cjs.json) / [stdout](outputs/168-orbits.cjs.stdout.txt) / one run |
| [168-orbits.json](evidence/168-orbits.json) | Stored data | Data file |
| [168-prefix.cjs](evidence/168-prefix.cjs) | Recorded JSON matched | [Record](outputs/168-prefix.cjs.json) / [stdout](outputs/168-prefix.cjs.stdout.txt) / one run |
| [168-prefix.json](evidence/168-prefix.json) | Stored data | Data file |
| [168-small.cjs](evidence/168-small.cjs) | Recorded JSON matched | [Record](outputs/168-small.cjs.json) / [stdout](outputs/168-small.cjs.stdout.txt) / one run |
| [168-small.json](evidence/168-small.json) | Stored data | Data file |
| [172-check.cjs](evidence/172-check.cjs) | Recorded JSON matched | [Record](outputs/172-check.cjs.json) / [stdout](outputs/172-check.cjs.stdout.txt) / isolated repeat matched |
| [172-check.json](evidence/172-check.json) | Stored data | Data file |
| [172-construct.cjs](evidence/172-construct.cjs) | Recorded JSON matched | [Record](outputs/172-construct.cjs.json) / [stdout](outputs/172-construct.cjs.stdout.txt) / one run |
| [172-construct.json](evidence/172-construct.json) | Stored data | Data file |
| [172-orbits.cjs](evidence/172-orbits.cjs) | Recorded JSON matched | [Record](outputs/172-orbits.cjs.json) / [stdout](outputs/172-orbits.cjs.stdout.txt) / one run |
| [172-orbits.json](evidence/172-orbits.json) | Stored data | Data file |
| [172-places.cjs](evidence/172-places.cjs) | Recorded JSON matched | [Record](outputs/172-places.cjs.json) / [stdout](outputs/172-places.cjs.stdout.txt) / one run |
| [172-places.json](evidence/172-places.json) | Stored data | Data file |
| [173-box.cjs](evidence/173-box.cjs) | Recorded JSON matched | [Record](outputs/173-box.cjs.json) / [stdout](outputs/173-box.cjs.stdout.txt) / one run |
| [173-box.json](evidence/173-box.json) | Stored data | Data file |
| [173-box2.cjs](evidence/173-box2.cjs) | Recorded JSON matched | [Record](outputs/173-box2.cjs.json) / [stdout](outputs/173-box2.cjs.stdout.txt) / one run |
| [173-box2.json](evidence/173-box2.json) | Stored data | Data file |
| [173-fracloose.json](evidence/173-fracloose.json) | Stored data | Data file |
| [173-fracsharp.json](evidence/173-fracsharp.json) | Stored data | Data file |
| [173-fraction.cjs](evidence/173-fraction.cjs) | Recorded JSON matched | [Record](outputs/173-fraction.cjs.json) / [stdout](outputs/173-fraction.cjs.stdout.txt) / [stderr](outputs/173-fraction.cjs.stderr.txt) / one run |
| [173-fraction.json](evidence/173-fraction.json) | Stored data | Data file |
| [173-interval.cjs](evidence/173-interval.cjs) | Completed | [Record](outputs/173-interval.cjs.json) / [stdout](outputs/173-interval.cjs.stdout.txt) / one run |
| [173-loose.jsonl](evidence/173-loose.jsonl) | Regenerated auxiliary data | Data file |
| [173-margin.cs](evidence/173-margin.cs) | Compiled in search | [Search records](search-records.json) |
| [173-margin.jsonl](evidence/173-margin.jsonl) | Stored data | Data file |
| [173-margin.ps1](evidence/173-margin.ps1) | Ordered records compared | [Search records](search-records.json) / [Regeneration](reconstruct.py) |
| [173-midloose.json](evidence/173-midloose.json) | Stored data | Data file |
| [173-midloose2.json](evidence/173-midloose2.json) | Stored data | Data file |
| [173-midsharp.json](evidence/173-midsharp.json) | Stored data | Data file |
| [173-midsharp2.json](evidence/173-midsharp2.json) | Stored data | Data file |
| [173-reverse.cs](evidence/173-reverse.cs) | Compiled in search | [Search records](search-records.json) |
| [173-reverse.jsonl](evidence/173-reverse.jsonl) | Stored data | Data file |
| [173-reverse.ps1](evidence/173-reverse.ps1) | Ordered records compared | [Search records](search-records.json) / [Regeneration](reconstruct.py) |
| [173-review.cjs](evidence/173-review.cjs) | Recorded JSON matched | [Record](outputs/173-review.cjs.json) / [stdout](outputs/173-review.cjs.stdout.txt) / one run |
| [173-review.json](evidence/173-review.json) | Stored data | Data file |
| [173-sharp-review.cjs](evidence/173-sharp-review.cjs) | Recorded JSON matched | [Record](outputs/173-sharp-review.cjs.json) / [stdout](outputs/173-sharp-review.cjs.stdout.txt) / one run |
| [173-sharp-review.json](evidence/173-sharp-review.json) | Stored data | Data file |
| [173-sharp.jsonl](evidence/173-sharp.jsonl) | Stored data | Data file |

## Rebuilding ordered search records

Use Python 3.11 or later and PowerShell 7.7 with pwsh on PATH. From this entry directory use python reconstruct.py --list for case names. Run python reconstruct.py followed by a case name or --all. Each case compiles the listed C# sources in an empty working directory. Progress times on standard error are excluded. The comparison covers the ordered JSON values and the hash of their canonical serialization.
The auxiliary relaxed-threshold file 173-loose.jsonl was regenerated twice. All 1,017 ordered candidate lists agreed with the original data. The supplied source gave different traversal statistics in 427 rows, so this package uses the current reproducible counters. The sharp comparison uses 173-sharp.jsonl instead.
