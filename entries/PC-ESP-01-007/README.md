# The revised Korevaar conjecture

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-007](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-007/README.md) · [Catalog](../../CATALOG.md)

Is the supremum over all nonnegative heights of the normalized point evaluation constant equal to C_p below exponent two and to p/2 at and above two?

## Height thresholds for point evaluation in Paley-Wiener spaces

Fourteen closed exponent intervals from 1.060 through 1.963 have explicit sufficient lower bounds on the height. The proof and the two interval calculations apply above the tabulated thresholds, including their endpoints. The paper makes no assertion about smaller heights.

[Text](../../articles/PC-ESP-01-A024/thresholds/thresholds.md) · [PDF](../../articles/PC-ESP-01-A024/thresholds/thresholds.pdf) · [TeX](../../articles/PC-ESP-01-A024/thresholds/thresholds.tex) · [Files and instructions](../../articles/PC-ESP-01-A024/thresholds/README.md)

## A large-height expansion for point evaluation in Paley-Wiener spaces

For every fixed expansion order, a finite family of orthogonal moments determines the normalized deficit to that order relative to its leading exponential scale. The estimates hold uniformly on compact subintervals of the positive exponent axis. This does not settle the comparison at all finite heights.

[Text](../../articles/PC-ESP-01-A013/expansion.md) · [PDF](../../articles/PC-ESP-01-A013/expansion.pdf) · [TeX](../../articles/PC-ESP-01-A013/expansion.tex)

## Curvature from the inverse map on a strip

For 1 < p < 2, the curvature gap is greater than 1.0452 times (2 - p) under the stated conformal mapping hypotheses. Section 8 gives the boundary intervals and the finite lower sums. The two calculations use the same analytic bound and different formulas for the harmonic measures.

[Proof](../../articles/PC-ESP-01-A024/strip.md) · [Part XIX](../../Point-evaluation.pdf) · [Rational calculation](../../articles/PC-ESP-01-A024/strip.py) · [Values](../../articles/PC-ESP-01-A024/strip.txt) · [Ball calculation](../../articles/PC-ESP-01-A024/strip-cross.py) · [Values](../../articles/PC-ESP-01-A024/strip-cross.txt)

## A quantitative curvature gap for point evaluation

For exponents between one and two, the curvature gap is greater than (2 - p) / 160. The supplement gives a local height estimate and an explicit common radius on a closed subinterval. Run python -I -B curvature-check.py from the article directory to check the scalar inequalities.

[Text](../../articles/PC-ESP-01-A024/curvature.md) · [PDF](../../articles/PC-ESP-01-A024/curvature.pdf) · [TeX](../../articles/PC-ESP-01-A024/curvature.tex) · [Calculation](../../articles/PC-ESP-01-A024/curvature-check.py) · [Output](../../articles/PC-ESP-01-A024/curvature-check.txt)

## Scope

The strict comparison with height zero is proposed for all positive exponents below two, conditional on the cited analytic inputs. At two the normalized constant is identically one.

The [collected estimates](../../Point-evaluation.pdf) connect the small-exponent proof with the near-two estimates. For $1.06\le p\le1.963$, start with [the interpolation argument](../../articles/PC-ESP-01-A024/bridge.md). The height thresholds by themselves cover only part of that strip. [A014](../../articles/PC-ESP-01-A014/paper.md) treats the upper branch.

[Point evaluation on the imaginary axis](../../Point-evaluation.pdf) · [TeX](../../Point-evaluation.tex)

## A separate comparison on a closed interval

An independent appendix proves strict comparison with the real axis at every positive height for exponents from 1 through 5/4 by using two orthogonal functions. It makes no use of the four integral bounds in the main text.

[Two orthogonal functions for point evaluation in Paley-Wiener spaces](../../articles/PC-ESP-01-A024/two-columns.md) | [PDF](../../articles/PC-ESP-01-A024/two-columns.pdf) | [TeX](../../articles/PC-ESP-01-A024/two-columns.tex)

## Studies

[W007](../../articles/PC-ESP-01-A007/README.md) · [W013](../../articles/PC-ESP-01-A013/README.md) · [W014](../../articles/PC-ESP-01-A014/README.md) · [W015](../../articles/PC-ESP-01-A015/README.md) · [W016](../../articles/PC-ESP-01-A016/README.md) · [W018](../../articles/PC-ESP-01-A018/README.md) · [W023](../../studies/W023/README.md) · [W024](../../articles/PC-ESP-01-A024/README.md)

## Articles

- [PC-ESP-01-A007 · A quantitative imaginary-axis bound near exponent two](../../articles/PC-ESP-01-A007/README.md)  
  For 1.99 <= p < 2 the normalized evaluation deficit is at least (2-p) min((pi y)^2, 1)/50 on the logarithmic scale.
- [PC-ESP-01-A013 · Imaginary-axis point evaluation and the first correction at large height](../../articles/PC-ESP-01-A013/README.md)  
  A two-sided asymptotic gives the first correction to the Hardy limit for each fixed positive exponent. Integer tests also cover endpoint exponents and large heights.
- [PC-ESP-01-A014 · The sharp all-height evaluation bound for Paley-Wiener exponents at least two](../../articles/PC-ESP-01-A014/README.md)  
  For every exponent above two the normalized constant is strictly below p/2 at every finite height and tends to p/2. The Hilbert case has equality at every height.
- [PC-ESP-01-A015 · Second variation of imaginary-axis point evaluation and motion of the extremizers](../../articles/PC-ESP-01-A015/README.md)  
  An exact second variation yields strict local decrease for every exponent below two. For exponents between one and two the extremizers have a first-order expansion in Lp.
- [PC-ESP-01-A016 · All heights in a left neighborhood of exponent two](../../articles/PC-ESP-01-A016/README.md)  
  A dual correction and a derivative gap give a strict all-height bound below two for dual excess at most 1.6 times ten to the power minus eight.
- [PC-ESP-01-A017 · A conformal dual estimate for evaluation on the imaginary axis](../../articles/PC-ESP-01-A017/README.md)  
  A comparison at a single complex point gives a conformal deficit of at least one thirtieth times the squared scaled height through 1.07. For exponents at most 1/20 only heights below 7 divided by pi require further comparison.
- [PC-ESP-01-A018 · A uniform strict bound for small exponents and small scaled heights](../../articles/PC-ESP-01-A018/README.md)  
  A singular first variation and an average over real projections give a uniform strict bound up to exponent 1/8 and scaled height 0.0015.
- [PC-ESP-01-A019 · Small-exponent moment estimates and angles of zeros](../../articles/PC-ESP-01-A019/README.md)  
  A rearrangement and a comparison of individual zero angles give a uniform local bound for exponents through 1/8 and scaled heights through 0.28.
- [PC-ESP-01-A020 · Two trial estimates and the all-height comparison up to exponent 1/18](../../articles/PC-ESP-01-A020/README.md)  
  Midpoint trial functions and a local angle bound give strict comparison at every positive height for exponents through 1/18. A separate argument uses domination by one Poisson density.
- [PC-ESP-01-A021 · Convexity of the phase density and the all-height bound up to exponent 1/8](../../articles/PC-ESP-01-A021/README.md)  
  Complete monotonicity gives a convex exterior phase density. A reverse entropy bound gives a trial coefficient of 0.152 and all-height comparison through exponent 1/8.
- [PC-ESP-01-A022 · An exterior Holder inequality and the all-height bound up to exponent 1/6](../../articles/PC-ESP-01-A022/README.md)  
  Restricting the Holder inequality to the exterior controls the imaginary component and proves the height comparison through exponent 1/6.
- [PC-ESP-01-A023 · Analytic moments and the all-height comparison up to exponent 2/9](../../articles/PC-ESP-01-A023/README.md)  
  A tilted analytic moment gives the real trial coefficient 0.1502 and the exterior comparison yields a unique maximizing height zero for all exponents up to 2/9.
- [PC-ESP-01-A024 · Four weighted sinc integrals and an all-height bound from exponent 1.985](../../articles/PC-ESP-01-A024/README.md)  
  Four weighted integral enclosures and refined weights give the all-height comparison from exponent 1.985 through 2, with deficit coefficient 0.003.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-007

## Supplementary material

- [numerical-tests.py](numerical-tests.py)
- [numerical-tests.txt](numerical-tests.txt)

## Sources

- [Ole Fredrik Brevig, Andres Chirre, Joaquim Ortega-Cerda and Kristian Seip. Point evaluation in Paley-Wiener spaces](https://arxiv.org/pdf/2210.13922#page=57)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/pdf/2612.21879#page=4)
- [NIST Digital Library of Mathematical Functions. Section 5.15, Polygamma Functions](https://dlmf.nist.gov/5.15)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/abs/2612.21879)
- [Yang-Guang Yang. PC-ESP-01-A014 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A014/paper.md)
- [Ole Fredrik Brevig, Andres Chirre, Joaquim Ortega-Cerda and Kristian Seip. Point evaluation in Paley-Wiener spaces. Journal d'Analyse Mathematique](https://link.springer.com/article/10.1007/s11854-024-0338-z)
- [Joaquim Ortega-Cerda. Some Fourier Extremal Problems, ICM lecture](https://epubs.siam.org/doi/full/10.1137/25M1804261)
- [Sarah May Instanes. An Optimization Problem and Point-Evaluation in Paley-Wiener Spaces](https://link.springer.com/article/10.1007/s00365-026-09777-0)
- [Yang-Guang Yang. PC-ESP-01-A013 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A013/paper.md)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/pdf/2612.21879#page=2)
- [Ole Fredrik Brevig, Andres Chirre, Joaquim Ortega-Cerda and Kristian Seip. Point evaluation in Paley-Wiener spaces](https://arxiv.org/pdf/2210.13922#page=4)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/pdf/2612.21879#page=11)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/pdf/2612.21879#page=16)
- [Joaquim Ortega-Cerda, Danylo Radchenko and Kristian Seip. Paley-Wiener extremals via conformal maps](https://arxiv.org/pdf/2612.21879#page=7)
- [Yang-Guang Yang. PC-ESP-01-A245 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A245/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A233 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A007 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A007/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A024 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/paper.md)
- [Ole Fredrik Brevig, Andres Chirre, Joaquim Ortega-Cerda and Kristian Seip. Point evaluation in Paley-Wiener spaces](https://arxiv.org/abs/2210.13922)
- [Andriy Bondarenko, Joaquim Ortega-Cerda and Kristian Seip. The zeros of point evaluation extremals in Paley-Wiener spaces](https://arxiv.org/abs/2610.19132)
- [NIST Digital Library of Mathematical Functions. Spheroidal differential equation, Section 30.2](https://dlmf.nist.gov/30.2#i)
- [NIST Digital Library of Mathematical Functions. Spheroidal eigenvalues, Section 30.3](https://dlmf.nist.gov/30.3#i)
- [NIST Digital Library of Mathematical Functions. Spheroidal functions of the first kind, Section 30.4](https://dlmf.nist.gov/30.4#ii)
- [Abderrazek Karoui and Ahmed Souabni. Weighted finite Fourier transform operator, uniform approximations of the eigenfunctions, eigenvalues decay and behaviour](https://arxiv.org/abs/1512.02614)
- [EMS Press. Caratheodory sets and conformal maps, Chapter 2](https://content.ems.press/assets/public/full-texts/books/291/chapters/online-pdf/978-3-98547-572-8-chapter-5792.pdf)
- [Alexandre Eremenko and Peter Yuditskii. Uniform approximation of sgn(x) by polynomials and entire functions](https://arxiv.org/pdf/math/0604324#page=3)
- [Yang-Guang Yang. PC-ESP-01-A023 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A023/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A229 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A229/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A225 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A225/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A019 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A019/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A017 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A017/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A022 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A022/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A021 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A021/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A016 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A016/paper.md)
