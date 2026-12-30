# The limit of a scalar comparison for quartic occupations

**PC-ESP-01-A057** · Extremal and Structural Problems, Volume I · First edition

Yang-Guang Yang · [ORCID](https://orcid.org/0000-0001-9236-7544) · [Citation](CITATION.cff) · [Repository location](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A057/ceiling)

[Read the paper](ceiling.md) · [PDF](ceiling.pdf) · [LaTeX source](ceiling.tex) · [Checksums](SHA256SUMS)

The paper determines the exact limiting ratio for one sufficient scalar inequality and encloses it between two consecutive multiples of 10 to the power minus twelve. The upper endpoint does not refute the occupation inequality. The [original comparison](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A057/paper.md) gives the context. All hypotheses, proof data and computational steps needed here are included.

## Exact verification

From this folder run the following command with Python 3.9 or later and assertions enabled.

```sh
python -B -I verify.py
```

Require exit status zero and compare the full standard output with [output.txt](output.txt), allowing for line endings. The [checker](verify.py) uses only the standard library and the supplied [quartic and cubic dual data](187-dual.json) and [paired dual data](187-pairs.json). It verifies the inequalities by averaging over four-set coordinates. The data come from the accompanying article. The calculation uses exact arithmetic throughout. The upper test checks a failure of the auxiliary polynomial comparison only.

## PDF

Use pdfLaTeX with the standard AMS packages, graphicx, geometry, xcolor, fancyhdr and hyperref. Run the command twice.

```sh
pdflatex -no-shell-escape -halt-on-error ceiling.tex
```

## Licenses

The paper and tables use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The verification program uses the [MIT license](LICENSES/MIT.txt).
