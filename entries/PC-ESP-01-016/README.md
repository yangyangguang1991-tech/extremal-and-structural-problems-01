# Borcea's first variance bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-016](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-016/README.md) · [Catalog](../../CATALOG.md)

[Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states the first-deviation bound $h\le\sigma_1$ for every complex polynomial of degree at least two. These articles give independent arguments under specified hypotheses, explicit bounds and stability estimates.

## Additional papers

- [A first-deviation bound with an explicit gap for polynomials with a dominant root](../../Papers/Q016/ESP-01-016-Dominant-Root/paper.pdf) · [Files and reproduction](../../Papers/Q016/ESP-01-016-Dominant-Root/README.md)

For degree $n\ge64$, let $T>0$ be the sum of distances of the roots from a fixed center and $L$ the largest distance divided by $T$. When $1/2\le L<1$, each root at distance at most $11T/20$ from the center has a critical point within $9T/(10n)$, with strict inequality. For a root farther away the strict bound is $(1+L)T/(2n)$. See [Sections 9 through 12](../../Papers/Q016/ESP-01-016-Dominant-Root/paper.pdf#page=7).

## A direct variance bound through exponent four fifths

An independent route to the sharp subunit estimate through exponent 4/5 uses Malamud's product inequality, a variance correction and two finite checks in degrees 4 through 16. The first-deviation theorem stated by Zhang implies a wider range. The paper proves the equality cases for its own bound. Section 11 gives a concentration estimate for small deficits, including at exponent 4/5.

[Text](fifths/fifths.md) · [PDF](fifths/fifths.pdf) · [TeX](fifths/fifths.tex) · [Reproduction](fifths/README.md)

## An explicit degree threshold for the first deviation

The argument gives the first-deviation inequality for every degree $n\ge 10^{22}$. It uses a uniform bound on a family of polynomials in the closed unit disk. The threshold is sufficient and is not claimed to be sharp.

[Text](threshold/threshold.md) · [PDF](threshold/threshold.pdf) · [TeX](threshold/threshold.tex) · [Reproduction](threshold/README.md)

## Scope

Here $h$ is the greatest distance from a root to the nearest critical point, and $\sigma_1$ is the minimum mean distance of the roots to a center, counting multiplicities. The quadratic bound uses a different measure of spread. For $0<p<1$ the sharp factor $n^{1/p-1}$ follows from the first-deviation theorem by subadditivity. [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) give the polynomial attaining that factor.

The evidence label refers to the results proved in this volume. The all-degree first-deviation statement is attributed to Zhang. Statements that use it as a hypothesis are identified separately. The direct estimates include [high degree](../../articles/PC-ESP-01-A077/paper.md) and [up to four outliers](../../articles/PC-ESP-01-A080/paper.md).

## Two thirds and the full subunit range

For every degree a direct argument gives the sharp subunit bound for all exponents through $2/3$. It includes the equality cases and a concentration estimate below that endpoint. The deduction for all exponents below one uses Zhang’s first-deviation theorem as an external input.

[Full text](two-thirds.md) | [PDF](two-thirds.pdf) | [LaTeX source](two-thirds.tex) | [Rational checks](two-thirds.py) | [Expected output](two-thirds.txt)

## Studies

[W077](../../articles/PC-ESP-01-A077/README.md) · [W078](../../articles/PC-ESP-01-A078/README.md) · [W079](../../articles/PC-ESP-01-A079/README.md) · [W080](../../articles/PC-ESP-01-A080/README.md)

## Articles

- [PC-ESP-01-A077 · The first variance bound in high degree](../../articles/PC-ESP-01-A077/README.md)  
  An asymptotic product argument gives the mean deviation bound for all sufficiently high degrees, without identifying a threshold.
- [PC-ESP-01-A078 · An explicit all-degree estimate for the first variance](../../articles/PC-ESP-01-A078/README.md)  
  The normalized product estimate yields a strict factor of three halves and an explicit factor tending to one.
- [PC-ESP-01-A079 · A repeated-root argument for the first variance bound](../../articles/PC-ESP-01-A079/README.md)  
  A disk argument and moment identity treat a root of multiplicity at least n minus three for n at least six, including equality.
- [PC-ESP-01-A080 · The first variance bound with at most four outliers](../../articles/PC-ESP-01-A080/README.md)  
  For n at least eight and at most four outlying roots, the argument treats the mean deviation bound and its equality case.

## Earlier work on repeated roots

[Eriksson (Theorem 5.1)](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/ARR-2026-6G4VMGFC1Z9SVA3M-v1.pdf#page=10) treats polynomials with at most three distinct roots. His [Theorem 6.1(i)](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/ARR-2026-6G4VMGFC1Z9SVA3M-v1.pdf#page=13) uses beta integrals and Grace apolarity to obtain a bound proportional to the distance from the target to a repeated center. Articles A079 and A080 use the sum of the root distances to that center and treat up to four and five distinct positions, respectively. They prove the equality cases under their multiplicity hypotheses.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-016

## Supplementary material

- Sharp subunit bounds conditional on the first-deviation theorem · [Text](supplement-078.md) · [PDF](supplement-078.pdf) · [TeX](supplement-078.tex)
- Direct proof through exponent one half · [Text](variance-half.md) · [PDF](variance-half.pdf) · [TeX](variance-half.tex)

## Sources

- [Lluis Eriksson. Sharp Phase Transitions, Universal Logarithmic Bounds, and Exact Structural Resolutions of Borcea's L1-Variance Conjecture (AIRR ARR-2026-6G4VMGFC1Z9SVA3M)](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/)
- [Ludovick Bouthat, Shaun Fallat. A proof of Borcea's quadratic variance conjecture (arXiv 2610.12499)](https://arxiv.org/abs/2610.12499)
- [Young-Bin Choe, James G. Oxley, Alan D. Sokal, David G. Wagner. Homogeneous multivariate polynomials with the half-plane property (arXiv math/0202034)](https://arxiv.org/pdf/math/0202034#page=16)
- [Dmitry Khavinson, Rajesh Pereira, Mihai Putinar, Edward B. Saff, Serguei Shimorin. Borcea's variance conjectures on the critical points of polynomials (arXiv 1010.5167)](https://arxiv.org/abs/1010.5167) · [Published chapter](https://www.math.vanderbilt.edu/saffeb/texts/231.pdf#page=4)
- [Teng Zhang. Borcea's variance conjecture for complex polynomials (Hexagon 2612.04066)](https://hexagonmath.org/2612.04066v1)
- [S. M. Malamud. Inverse spectral problem for normal matrices and a generalization of the Gauss-Lucas theorem (arXiv math/0304158)](https://arxiv.org/pdf/math/0304158#page=19)
