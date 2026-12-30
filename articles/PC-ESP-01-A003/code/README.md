# Reproduction

The test counts small caps exactly and interpolates on residue classes for dimensions two through four and periods two through five. It cannot verify the placement lemma.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-003 --program check.py

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [check.py](check.py) with [expected output](expected.json)
