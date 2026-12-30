# A two-probability bound for flat Schmidt spectra

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Extremal and Structural Problems, Volume I](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01) · [PC-ESP-01-A043](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A043)

[Article](overlap.md) · [PDF](overlap.pdf) · [TeX](overlap.tex) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)

For matched computational-basis states with a flat nonzero Schmidt spectrum, the ratio of the maximum stabilizer purity over local frames to the matched purity is at most $83/50$. The bound does not decide whether a ratio strictly greater than one is possible. It does not apply to general nonuniform spectra.

## Reproduce the result

Run either of the following commands in this directory. The programs use only built-in modules. They take no arguments, require no network connection and read no precomputed tables. The expected text files are provided for comparison. Python 3.12 and Node.js 24 support the required operations.

    python -B Flat-overlap.py
    node Flat-cross.cjs

* [The Python program](Flat-overlap.py) counts cubes by affine faces and uses uniformly spaced probability intervals. Its [output](Flat-overlap.txt) includes the earlier estimate, direct low-rank counts and the improved ratio on 195 rank intervals.
* [The JavaScript program](Flat-cross.cjs) uses a five-state prefix count and adaptive bisection for the two probabilities. Its [output](Flat-cross.txt) gives 38 prices, 8242 probability intervals at maximum depth 16 and 222 rank intervals at maximum depth 15. The target ratio is enforced by the integer comparison in the rank routine.

Each calculation proves the finite inequalities using exact integers. A failed comparison or an unresolved subdivision raises an error. Neither calculation checks the analytic reduction. Section 2 of the article proves the additional constraint on measurement probabilities, and Section 3 derives the numerator bound.

To rebuild the PDF with TeX Live, run this command twice.

    pdflatex -no-shell-escape -halt-on-error overlap.tex

## Attribution

This article strengthens a bound in [A043](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A043/paper.md). It states the hypotheses, derives the analytic estimates and gives the counting recurrences needed to read the proof independently. See [Sierant](https://arxiv.org/abs/2609.13106) for the spectral formulation and [the E27 literature guide](https://openquantumproblems.com/p/E27) for related work.

Original prose, mathematics and data are licensed under [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original software is licensed under the [MIT License](LICENSES/MIT.txt).
