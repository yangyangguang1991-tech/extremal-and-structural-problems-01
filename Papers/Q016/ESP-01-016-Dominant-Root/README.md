# A first-deviation bound with an explicit gap for polynomials with a dominant root

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Extremal and Structural Problems, Volume I · ESP-01 · Question 016 · First edition

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)

## Scope

For $n\ge64$, Sections 9 through 12 allow the largest share $L$ to be exactly one half. If $1/2\le L<1$, each root whose distance from the center is at most $11T/20$ has a critical point at distance strictly less than $9T/(10n)$. Here $T$ is the sum of the root distances from the center. A root farther than $11T/20$ has a critical point at distance strictly less than $(1+L)T/(2n)$. At a minimizing center this implies $E<2\varepsilon$ whenever $0<\varepsilon\le1/10$ and $h\ge(1-\varepsilon)\sigma_1$.

Fix a center and divide all distances by the sum of the distances of the roots from it. For degree $n$ at least eight put $u=\sqrt{n-4}$. If the farthest root accounts for at least $1/2+1/(2u)$ of that sum, the paper gives separate bounds for the nearest critical point of that root and of every other root. The bounds yield a stability estimate at a minimizing center under the same hypothesis. Degrees four through seven have a separate sufficient condition. The case of zero total distance is immediate.

Sections 7 and 8 also cover $n\ge8$ with $L\ge1/2+3/(2n)$, where $L$ is the largest share of the total distance and $E=1-L>0$. The normalized critical distance at the farthest root is below $1-E/2$. At every other root it is below $1-2/n^2$, with the stronger upper bound $1-1/n$ when $L\ge1/2+2/n$. Here the normalization multiplies the distance by $n$ and divides by the total distance.

[Eriksson (Theorem 6.1(i))](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/ARR-2026-6G4VMGFC1Z9SVA3M-v1.pdf#page=13) gives a distance bound for outliers relative to a repeated root. Here the center may be any point, and the concentration condition allows all roots to be distinct.

[Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states an unrestricted first-deviation inequality. The proof here uses a restricted hypothesis and obtains explicit margins. It does not use the unrestricted theorem. The [related article on smaller exponents](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-016/fifths/fifths.md) and the other references in Section 6 give context. The proof and local checks require no companion material.

## Reproduction

Run the following in this directory with CPython 3.11 or newer and assertions enabled. The checker uses the standard library.

    python -B verify.py

Compare all lines with [expected.txt](expected.txt). The test computes rational differences at degrees five through eleven and checks the constants in the general estimate. The coefficient tests through degree 100 and the 1,000 additional degree checks illustrate the algebra. The final comparisons check the scalar bounds for the half-mass case at degree 64. The proof for all larger degrees is in the paper.

Run the following twice with a TeX Live installation including Latin Modern to typeset the article.

    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex

PDF bytes can vary between TeX installations. The [manifest](SHA256SUMS) gives SHA-256 checksums of all other distributed files.

## Use and attribution

The text is available under [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The verification code is available under the [MIT License](LICENSES/MIT.txt). Please cite the paper by title and author. The [Problems and Conjectures portal](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science) provides the collection context.
