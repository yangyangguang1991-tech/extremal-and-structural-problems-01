# Derivative extremizers and Taylor signs

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-043](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-043/README.md) · [Catalog](../../CATALOG.md)

For extremizers of derivative evaluation, do all nonzero Taylor coefficients alternate in sign? What happens if one keeps only orders of the same parity as the derivative? We consider trigonometric polynomials and entire functions separately.

## Scope

For third-derivative extremizers of degree two, the first three derivatives are nonzero and fail to alternate in sign whenever 0 < p <= 1/71. The appendix gives explicit intervals for all higher odd orders of differentiation. The odd-order Taylor coefficients do alternate in each case.

[Degree-two theorem](../../articles/PC-ESP-01-A221/taylor-signs.md) | [PDF](../../articles/PC-ESP-01-A221/taylor-signs.pdf) | [Source](../../articles/PC-ESP-01-A221/taylor-signs.tex) | [Exact check](../../articles/PC-ESP-01-A221/sign-bounds.py) | [Output](../../articles/PC-ESP-01-A221/sign-bounds.txt)

## Odd derivatives in degrees through forty

Fix an odd derivative order and a degree at most forty. At sufficiently small positive exponents every lower odd derivative of an extremizer has the prescribed strict sign. The exponent threshold can depend on both parameters. A separate estimate applies in any degree when the two largest frequencies meet the stated bound.

[Proof](../../articles/PC-ESP-01-A224/odd-intervals.md) | [Typeset proof](../../articles/PC-ESP-01-A224/odd-intervals.pdf) | [LaTeX](../../articles/PC-ESP-01-A224/odd-intervals.tex) | [Integer certificate](../../articles/PC-ESP-01-A224/odd-intervals.py) | [Expected results](../../articles/PC-ESP-01-A224/odd-intervals.csv)

## Studies

[W221](../../articles/PC-ESP-01-A221/README.md) · [W223](../../articles/PC-ESP-01-A223/README.md) · [W224](../../studies/W224/README.md)

## Articles

- [PC-ESP-01-A221 · A counterexample to alternating Taylor coefficients of extremal trigonometric polynomials](../../articles/PC-ESP-01-A221/README.md)  
  For third-derivative extremizers of degree two, the first three derivatives are nonzero and fail to alternate in sign whenever 0 < p <= 1/71. The appendix gives explicit intervals for all higher odd orders of differentiation. The odd-order Taylor coefficients do alternate in each case.
- [PC-ESP-01-A222 · Simple real zeros and Taylor signs for derivative extremizers in the convex range](../../articles/PC-ESP-01-A222/README.md)  
  In the convex finite range a sign-change argument and a limit of periodic extremizers give simplicity of the zeros and strict Taylor signs for all orders of the appropriate parity.
- [PC-ESP-01-A223 · A Gaussian limit at small exponents and a failure of Taylor sign alternation](../../articles/PC-ESP-01-A223/README.md)  
  A common variational profile fixes the curvature of a Gaussian derivative limit. For every fixed odd order at least three, three consecutive nonzero Taylor coefficients fail to alternate for sufficiently small positive exponents.
- [PC-ESP-01-A224 · Parity, signs and endpoint stability for Bernstein-Nikolskii extremizers](../../articles/PC-ESP-01-A224/README.md)  
  For the restricted parity tests the endpoint neighborhood can be uniform over degrees at fixed order, or over orders at fixed degree. Several small-exponent regimes follow by different limiting arguments.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-043

## Sources

- [Dmitry Gorbachev. Sharp Bernstein-Nikolskii inequalities for polynomials and entire functions of exponential type](https://arxiv.org/pdf/2609.32072#page=37)
- [Dmitry Gorbachev. Sharp Bernstein-Nikolskii inequalities for polynomials and entire functions of exponential type](https://arxiv.org/pdf/2609.32072#page=16)
- [D. V. Gorbachev and I. A. Martyanov. Letter to the Editor, Chebyshevskii Sbornik 21, 336-338](https://www.mathnet.ru/eng/cheb946)
- [D. V. Gorbachev and I. A. Martyanov. Nikolskii-Bernstein constants for trigonometric polynomials and entire functions of exponential type, Chebyshevskii Sbornik 20, 143-153](https://www.mathnet.ru/eng/cheb804)
- [Yang-Guang Yang. PC-ESP-01-A222 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A222/paper.md)
- [D. V. Gorbachev and I. A. Martyanov. Nikolskii-Bernstein constants for trigonometric polynomials and entire functions of exponential type, Chebyshevskii Sbornik 20, 143-153](https://www.mathnet.ru/links/883e14cef6235df8589608441a54242b/cheb804.pdf)
- [D. V. Gorbachev and I. A. Martyanov. Letter to the Editor, Chebyshevskii Sbornik 21, 336-338](https://www.mathnet.ru/php/getFT.phtml?jrnid=cheb&option_lang=eng&paperid=946&what=fullt#page=3)
- [Dmitry Gorbachev. Sharp Bernstein-Nikolskii inequalities for polynomials and entire functions of exponential type](https://arxiv.org/pdf/2609.32072#page=15)
- [Yang-Guang Yang. PC-ESP-01-A221 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A221/paper.md)
- [D. V. Gorbachev and I. A. Martyanov. Nikolskii-Bernstein constants for trigonometric polynomials and entire functions of exponential type, Chebyshevskii Sbornik 20, 143-153](https://www.mathnet.ru/links/883e14cef6235df8589608441a54242b/cheb804.pdf#page=6)
- [Dmitry Gorbachev. Sharp Bernstein-Nikolskii inequalities for polynomials and entire functions of exponential type](https://arxiv.org/pdf/2609.32072#page=9)
- [Ole Fredrik Brevig, Andres Chirre, Joaquim Ortega-Cerda and Kristian Seip. Point evaluation in Paley-Wiener spaces](https://arxiv.org/pdf/2210.13922#page=4)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/abs/2612.21879)
- [D. V. Gorbachev and I. A. Martyanov. Interrelation between Nikolskii-Bernstein constants for trigonometric polynomials and entire functions of exponential type](https://doi.org/10.22405/2226-8383-2019-20-3-143-153)
- [Dmitry Gorbachev. Sharp Bernstein-Nikolskii inequalities for polynomials and entire functions of exponential type](https://arxiv.org/pdf/2609.32072)
- [Andras Kroo and Edward B. Saff. On polynomials of minimal Lq-deviation, 0 < q < 1](https://www.math.vanderbilt.edu/saffeb/texts/88.pdf)
- [William C. Waterhouse. The absolute-value estimate for symmetric multilinear forms](https://www.sciencedirect.com/science/article/pii/002437959090284J)
- [Andras Kroo and Edward B. Saff. On polynomials of minimal Lq-deviation, 0 < q < 1](https://www.math.vanderbilt.edu/saffeb/texts/88.pdf#page=2)
- [Dmitry Gorbachev. Sharp Bernstein-Nikolskii inequalities for polynomials and entire functions of exponential type](https://arxiv.org/pdf/2609.32072#page=6)
- [Yang-Guang Yang. PC-ESP-01-A223 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A223/paper.md)
- [D. V. Gorbachev and I. A. Martyanov. Interrelation between Nikolskii-Bernstein constants for trigonometric polynomials and entire functions of exponential type](https://www.mathnet.ru/php/archive.phtml?jrnid=cheb&option_lang=eng&paperid=804&wshow=paper)
