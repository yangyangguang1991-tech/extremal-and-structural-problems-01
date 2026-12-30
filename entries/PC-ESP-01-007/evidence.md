# Evidence by file

The [numerical tests](numerical-tests.py) compare with [the saved diagnostics](numerical-tests.txt). They are separate from the interval enclosures.

    python -B numerical-tests.py

[Entry](README.md)  /  [Replay instructions](../../REPRODUCING.md)

The run register distinguishes supplied comparison data, captured transcripts and files without a test. Only commands in the [replay register](../../checks.json) are run by the verifier.

| Program or data | Evidence | Scope |
|---|---|---|
| [139A-verify-short.cjs](evidence/139A-verify-short.cjs) | Completed | [Record](outputs/139A-verify-short.cjs.json) / [stdout](outputs/139A-verify-short.cjs.stdout.txt) / one run |
| [149A-projection.cjs](evidence/149A-projection.cjs) | Completed | [Record](outputs/149A-projection.cjs.json) / [stdout](outputs/149A-projection.cjs.stdout.txt) / one run |
| [149A-sinc.cjs](evidence/149A-sinc.cjs) | Completed | [Record](outputs/149A-sinc.cjs.json) / [stdout](outputs/149A-sinc.cjs.stdout.txt) / one run |
| [149B-kernels.json](evidence/149B-kernels.json) | Stored data | Data file |
| [149B-verify.cjs](evidence/149B-verify.cjs) | Completed | [Record](outputs/149B-verify.cjs.json) / [stdout](outputs/149B-verify.cjs.stdout.txt) / isolated repeat matched |
| [149J-verify.cjs](evidence/149J-verify.cjs) | Completed | [Record](outputs/149J-verify.cjs.json) / [stdout](outputs/149J-verify.cjs.stdout.txt) / Original stdout hash matched |
| [149K-verify.cjs](evidence/149K-verify.cjs) | Completed | [Record](outputs/149K-verify.cjs.json) / [stdout](outputs/149K-verify.cjs.stdout.txt) / Original stdout hash matched |
| [215-check.cjs](evidence/215-check.cjs) | Recorded JSON matched | [Record](outputs/215-check.cjs.json) / [stdout](outputs/215-check.cjs.stdout.txt) / one run |
| [215-check.json](evidence/215-check.json) | Stored data | Data file |
| [215-integrals.json](evidence/215-integrals.json) | Stored data | Data file |
| [215-integrals.py](evidence/215-integrals.py) | Recorded JSON matched | [Record](outputs/215-integrals.py.json) / [stdout](outputs/215-integrals.py.stdout.txt) / one run |
