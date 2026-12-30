# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A direct formula and finite certificates cover every admissible side modulo eleven, thirteen and seventeen. For seventeen, sixteen progressions with endpoint corrections cover all sides congruent to minus one.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node triangle-primes.cjs

- [triangle-primes.cjs](triangle-primes.cjs) has a [captured transcript](triangle-primes.cjs.stdout.txt).

Lin's Theorem S4 covers eleven and thirteen. His Theorem S1 gives the direct formula. For seventeen the paper modifies the periodic construction in Lemma S1 at both ends and proves its extension by finite differences.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Checking the sixteen progressions at seventeen

From this code directory, run the following command with the standard library and assertions enabled.

    python -B ../local-tests.py

The [Python program](../local-tests.py) reads no files. It represents residues ten through sixteen by A through G. Each row of the table contains the progression index, the four slopes, the sixteen offsets and the two left corrections. At the right end subtract those corrections in reverse order. The last sixteen lines of the [expected output](../local-tests.txt) list the modulus, the first side and the common multiplicities for the first four sides in each progression. The first three suffice by the recurrence in the paper.

The code first verifies the constructions at eleven and thirteen using binomial coefficients. At seventeen it checks the period starting at row two and the conditions for the single-side proof. It tests every residue count by ordinary adjacent sums.
