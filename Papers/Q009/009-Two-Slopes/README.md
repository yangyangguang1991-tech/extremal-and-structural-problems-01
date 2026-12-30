# Two slopes and two free endpoints in balanced Steinhaus triangles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · ESP-01 · Question 009

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Citation](CITATION.cff)

## Scope

Start with the six-parameter word in Section 1. Assume the side is divisible by three and the odd modulus divides the side plus one. For every odd modulus greater than one, the two-slope family admits exactly seven normalized classes in total. Two independent moment calculations exclude prime factors above 31. Two finite searches handle smaller primes. Four are at modulus five and three at modulus seven. The lift calculation excludes every composite built from those two primes. This is a restriction on the displayed family. It does not classify arbitrary top rows.

For a short example, start with `244011131` modulo five. Add adjacent entries modulo five to form each new row. The resulting 45 cells contain each residue nine times.

## Reproduction

The four JavaScript programs need only Node.js. They were run with Node.js 24.12.0. From this directory run

    node histogram.cjs
    node adjacent.cjs
    node lifts.cjs
    node moments.cjs

Compare the complete outputs with [histogram.txt](histogram.txt), [adjacent.txt](adjacent.txt), [lifts.txt](lifts.txt) and [moments.txt](moments.txt), allowing for platform line endings.

- [histogram.cjs](histogram.cjs) evaluates the cell formula, groups cells by sign, index and boundary position, and normalizes the second nonzero slope first. The last field in a class record is -1 when every permissible length in that class works.
- [adjacent.cjs](adjacent.cjs) normalizes the first slope first. It computes every row by adjacent addition at two lengths for every candidate. Its sum constraint uses the calculated sum of the triangle before corrections. Both programs check their entire survivor lists against the table in the paper.
- [lifts.cjs](lifts.cjs) builds the actual corrected words at the two small primes, including both slopes zero. It verifies survivors at two further lengths. It constructs every candidate lift at 25, 49 and 35 by direct addition.

The first three programs enumerate only prime factors through 31. The two-length calculation uses sides below 372. Counts, products of counts, indices and the arithmetic for lifting are exactly representable integers in the ranges used. The histogram program tests quotients of integers only for exact integrality. A nonintegral quotient differs from any integer by at least the reciprocal of the absolute denominator, whose size here is below 140,000. All nonintegral candidates are therefore separated from the rounding threshold.

### Large prime factors

[moments.cjs](moments.cjs) interpolates the cell formula on fourteen nodes, constructs the four matrices in Section 6 and verifies all required integer determinants. Two different orders provide candidate minors. The integer checks establish their validity. Exact elimination at 139 and 67 covers the exceptional characteristics.

The second calculation uses Python 3.11 and python-flint 0.9.0. Run it with assertions enabled.

    python -B independent.py

Compare the output to [independent.txt](independent.txt), allowing for line endings. [independent.py](independent.py) computes cells by addition from the top row, changes the interpolation nodes, and verifies rational identities across every column. Each block ends with a residual denominator of one. Neither large-prime program reads the output of the other.

### Typesetting

Build the paper with pdfLaTeX twice from this folder. The LaTeX source uses Latin Modern, the AMS mathematics packages and standard TeX Live or MiKTeX packages. No other manuscript is required. The source and scripts are included, and the [SHA-256 manifest](SHA256SUMS) covers every other file.

## Background and rights

The comparison with the two-slope construction is discussed in [Hanfeng Lin, supplement S1.2](https://hexagonmath.org/pdf/2612.01894v1#page=68). Related material belongs to the [Problems and Conjectures collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science). The proof and documentation use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The programs use the [MIT License](LICENSES/MIT.txt).
