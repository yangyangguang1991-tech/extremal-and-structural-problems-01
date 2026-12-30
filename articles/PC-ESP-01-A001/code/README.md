# Reproduction

The example program checks selected encodings. The exponential order follows from the full construction and its cost estimate.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-001 --program weight-blocks.cjs

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [weight-blocks.cjs](weight-blocks.cjs) with the SHA-256 digest in [checks.json](../../../checks.json)
