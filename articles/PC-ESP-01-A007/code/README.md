# Reproduction

The height calculation uses the oscillatory second moment in Section 4 to verify the coefficient 1/50. The two interval calculations bound the four sinc integrals. The 47 rational checks also give a weaker coefficient using the coarse bound alone. For the grouped calculation and a second check of the height constants, run python -B grouped-sinc.py and python -B upper-end.py from the article directory.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-007 --program height.py
    python verify.py --replay PC-ESP-01-007 --program 215-integrals.py
    python verify.py --replay PC-ESP-01-007 --program 215-check.cjs
    python verify.py --replay PC-ESP-01-007 --program 216-check.cjs

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [height.py](height.py) with [expected output](height.json)
- [215-integrals.py](215-integrals.py) with [expected output](215-integrals.json)
- [215-check.cjs](215-check.cjs) with [expected output](215-check.json)
- [216-check.cjs](216-check.cjs) with [expected output](216-check.json)
