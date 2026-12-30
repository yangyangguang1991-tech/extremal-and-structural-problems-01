# An explicit high-degree first-deviation bound for polynomial critical points

**PC-ESP-01-016** · Extremal and Structural Problems, Volume I · First edition

Yang-Guang Yang · [ORCID](https://orcid.org/0000-0001-9236-7544) · [Citation](CITATION.cff) · [Repository location](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-016/threshold)

[Read the paper](threshold.md) · [PDF](threshold.pdf) · [LaTeX source](threshold.tex) · [Checksums](SHA256SUMS)

An explicit degree condition gives the first-deviation inequality for the critical points of a polynomial whenever its degree is at least 10 to the power 22. The proof estimates a normalized derivative integral and uses a uniform modulus bound on the unit disk for targets on a linear scale. [Zhang's Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states the all-degree result. This paper uses a separate argument in high degree.

## Check the constants

Use this folder as the working directory. Both programs work offline without third-party packages. They verify the numerical inequalities used in the proof. The reductions from complex polynomials to those inequalities appear in the paper.

With Node.js 18 or later run

```sh
node verify.cjs
```

Compare all lines of standard output with [node.txt](node.txt). The program uses scaled integer bounds for the exponential series and checks the six groups of inequalities with exact integer comparisons.

With Python 3.9 or later run

```sh
python verify.py
```

Compare all lines of standard output with [python.txt](python.txt). The program uses rational arithmetic and repeated squaring. Require exit status zero from both programs. Only line ending differences are immaterial.

## Build the paper

Run the following commands in a TeX distribution with pdfLaTeX, the AMS packages, graphicx, geometry, xcolor, fancyhdr and hyperref.

```sh
pdflatex -no-shell-escape -halt-on-error threshold.tex
pdflatex -no-shell-escape -halt-on-error threshold.tex
```

The PDF is included for offline reading. No other article or unpublished file is required. Local copies of the two source programs are [verify.cjs](verify.cjs) and [verify.py](verify.py).

## Licenses

The paper, explanations and tables use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The two verification programs use the [MIT license](LICENSES/MIT.txt).
