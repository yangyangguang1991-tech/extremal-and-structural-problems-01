# Evidence by file

[Entry](README.md)  /  [Replay instructions](../../REPRODUCING.md)

The run register distinguishes supplied comparison data, captured transcripts and files without a test. Only commands in the [replay register](../../checks.json) are run by the verifier.

| Program or data | Evidence | Scope |
|---|---|---|
| [186-frames.cjs](evidence/186-frames.cjs) | Recorded JSON matched | [Record](outputs/186-frames.cjs.json) / [stdout](outputs/186-frames.cjs.stdout.txt) / one run |
| [186-frames.json](evidence/186-frames.json) | Stored data | Data file |
| [189-check.cjs](evidence/189-check.cjs) | Recorded JSON matched | [Record](outputs/189-check.cjs.json) / [stdout](outputs/189-check.cjs.stdout.txt) / isolated repeat matched |
| [189-check.json](evidence/189-check.json) | Stored data | Data file |
| [189-dual.json](evidence/189-dual.json) | Stored data | Data file |
| [189-gap.json](evidence/189-gap.json) | Stored data | Data file |
| [189-generate.py](evidence/189-generate.py) | Certificate regenerated | [Regeneration records](regeneration.json) / [Optional generator](regenerate.py) |
| [190-dual.json](evidence/190-dual.json) | Stored data | Data file |
| [190-generate.py](evidence/190-generate.py) | Certificate regenerated | [Regeneration records](regeneration.json) / [Optional generator](regenerate.py) |
| [192-check.cjs](evidence/192-check.cjs) | Recorded JSON matched | [Record](outputs/192-check.cjs.json) / [stdout](outputs/192-check.cjs.stdout.txt) / isolated repeat matched |
| [192-check.json](evidence/192-check.json) | Stored data | Data file |
| [192-dual.json](evidence/192-dual.json) | Stored data | Data file |
| [192-generate.py](evidence/192-generate.py) | Certificate regenerated | [Regeneration records](regeneration.json) / [Optional generator](regenerate.py) |
| [193-A.json](evidence/193-A.json) | Stored data | Data file |
| [193-B.json](evidence/193-B.json) | Stored data | Data file |
| [193-L.json](evidence/193-L.json) | Stored data | Data file |
| [193-R.json](evidence/193-R.json) | Stored data | Data file |
| [193-check.cjs](evidence/193-check.cjs) | Recorded JSON matched | [Record](outputs/193-check.cjs.json) / [stdout](outputs/193-check.cjs.stdout.txt) / isolated repeat matched |
| [193-check.json](evidence/193-check.json) | Stored data | Data file |
| [193-generate.py](evidence/193-generate.py) | Certificate regenerated | [Regeneration records](regeneration.json) / [Optional generator](regenerate.py) |
| [193-ratio.cjs](evidence/193-ratio.cjs) | Recorded JSON matched | [Record](outputs/193-ratio.cjs.json) / [stdout](outputs/193-ratio.cjs.stdout.txt) / one run |
| [193-ratio.json](evidence/193-ratio.json) | Stored data | Data file |
| [193-samples.cjs](evidence/193-samples.cjs) | Recorded JSON matched | [Record](outputs/193-samples.cjs.json) / [stdout](outputs/193-samples.cjs.stdout.txt) / one run |
| [193-samples.json](evidence/193-samples.json) | Stored data | Data file |
| [195-check.cjs](evidence/195-check.cjs) | Recorded JSON matched | [Record](outputs/195-check.cjs.json) / [stdout](outputs/195-check.cjs.stdout.txt) / isolated repeat matched |
| [195-check.json](evidence/195-check.json) | Stored data | Data file |
| [195-dual.json](evidence/195-dual.json) | Stored data | Data file |
| [195-generate.py](evidence/195-generate.py) | Certificate regenerated | [Regeneration records](regeneration.json) / [Optional generator](regenerate.py) |

## Regenerating solver certificates

In an isolated Python environment, install highspy==1.16.1 and numpy==2.3.5. The recorded environment used Python 3.12.14. From this entry directory run python regenerate.py, optionally followed by a single listed JSON filename. Each output is built in a temporary directory. Comparison uses parsed JSON and its sorted compact serialization. A different solver basis can yield a different certificate. Exact verification and solver regeneration are separate checks.
