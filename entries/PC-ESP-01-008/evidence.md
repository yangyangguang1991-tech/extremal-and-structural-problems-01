# Computation files

The following command reproduces the complete [polynomial separation output](polynomial-log.txt), including the binary case with 3,309,747 subspaces.

    python -B check-polynomial.py --large

Use the listed programs in this directory with assertions enabled. Output comparisons normalize line endings.

| Program | Expected output |
|---|---|
| [check-affine.py](check-affine.py) | [affine-log.txt](affine-log.txt) |
| [check-chart.py](check-chart.py) | [chart-log.txt](chart-log.txt) |
| [check-deterministic.py](check-deterministic.py) | [deterministic-log.txt](deterministic-log.txt) |
| [check-group.py](check-group.py) | [group-log.txt](group-log.txt) |
| [check-paired.py](check-paired.py) | [paired-log.txt](paired-log.txt) |
| [check-polynomial.py](check-polynomial.py) with --large | [polynomial-log.txt](polynomial-log.txt) |
| [check-sharp.py](check-sharp.py) | [sharp-log.txt](sharp-log.txt) |
| [check-shorter.py](check-shorter.py) | [shorter-log.txt](shorter-log.txt) |
| [check-strata.py](check-strata.py) | [strata-log.txt](strata-log.txt) |
| [check-transfer.py](check-transfer.py) | [transfer-log.txt](transfer-log.txt) |
| [point-slices.py](point-slices.py) | [point-slices.txt](point-slices.txt) |
| [test-curve.py](test-curve.py) | [test-curve.txt](test-curve.txt) |

[Question](README.md) · [Reproduction](../../REPRODUCING.md)

- [PC-ESP-01-A025 · Separating projective weights in fixed dimension over growing fields](../../articles/PC-ESP-01-A025/code/README.md)

## Scope of the separation tests

Run the following command in this directory and compare its output with [sharp-log.txt](sharp-log.txt).

    python -B check-sharp.py

For the [fixed-dimension construction](sharp.md) the script checks 1,935 translated block sums, 19,056 angular cases and 8,960 interpolation cases. It also checks basis extension on small slices and examines 25,301 pivot patterns. The two candidate positions can each be obstructed when used on their own. The choice depends on whether the first coordinate is a pivot.

These finite tests check parts of the decoding argument. Existence of simultaneous right sides for arbitrarily large fields, the constants in the asymptotic estimates and the deductions for general dimensions require the mathematical argument. The script does not construct a minimal weight for a given numerical instance.
