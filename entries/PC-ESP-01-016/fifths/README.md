# A direct variance bound through exponent four fifths

**PC-ESP-01-016** · Extremal and Structural Problems, Volume I · First edition

Yang-Guang Yang · [ORCID](https://orcid.org/0000-0001-9236-7544) · [Citation](CITATION.cff) · [Repository location](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-016/fifths)

[Read the paper](fifths.md) · [PDF](fifths.pdf) · [LaTeX source](fifths.tex) · [Checksums](SHA256SUMS)

The argument uses a product inequality of Malamud and a variance correction for the elementary symmetric means at a putative exceptional zero. It proves a direct sharp bound for exponents through four fifths. The general first-deviation theorem stated by [Zhang](https://hexagonmath.org/pdf/2612.04066v1#page=2) already implies this conclusion as a corollary. Section 1 explains the distinction. Section 11 proves a quantitative concentration estimate that includes the endpoint.

## Reproduce the finite proof

Use this folder as the working directory. Both programs are self-contained. Each derives the bounds from its own formulas and uses no data files. No network connection or package installation is needed once the runtimes are available.

With Node.js 18 or later run

```sh
node verify.cjs
```

Compare standard output with [node.txt](node.txt). The first three lines give the circle parameters and the least positive integer coefficient. Each block contains 13 degree lines with the five statistics specified in Section 9. The second block begins after the concentration scale is printed. The final integer is divided by 10 to the power 16.

With Python 3.9 or later, with assertions enabled, run

```sh
python verify.py
```

Compare standard output with [python.txt](python.txt). Each circle must have zero real roots in the auxiliary equation. Both the unit-scale and concentration-scale degree lines count excluded squares, bounded squares and tested intervals. The two programs use different subdivisions, rounding rules, circle tests and upper bounds. Their counts differ by design. A failed inequality, an uncovered square at the depth limit or an invalid calculation raises an error. For either command require exit status zero and compare all lines, allowing only platform line endings.

## Build the paper

Run the following commands in a TeX distribution with pdfLaTeX, the AMS packages, graphicx, geometry, xcolor, fancyhdr and hyperref.

```sh
pdflatex -no-shell-escape -halt-on-error fifths.tex
pdflatex -no-shell-escape -halt-on-error fifths.tex
```

The PDF is included for offline reading. No other article or unpublished file is required. Local copies of the two source programs are [verify.cjs](verify.cjs) and [verify.py](verify.py).

## Licenses

The paper, explanations and tables use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The two verification programs use the [MIT license](LICENSES/MIT.txt).
