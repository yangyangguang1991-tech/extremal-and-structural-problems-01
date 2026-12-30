# Reciprocal sine rows and missing doubling successors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-059](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-059/README.md) · [Catalog](../../CATALOG.md)

For distinct unit classes modulo sign, when can every normalized reciprocal sine row sum be at least one under a bound on the sum of the least positive representatives?

## Scope

Under the original large-modulus and sum assumptions only the usual binary set and the known signed counterexample occur. Without the sum condition a missing double imposes two modulus bounds.

For least representatives with total at most $1.01q$, [A349](../../articles/PC-ESP-01-A349/paper.md) and [A350](../../articles/PC-ESP-01-A350/paper.md) classify all sets with minimum off-diagonal row at least $0.967$. At threshold one only the minus family remains. Taking the ordinary representatives gives two choices under the original budget.

## Studies

[W343](../../studies/W343/README.md) · [W345](../../articles/PC-ESP-01-A345/README.md) · [W346](../../articles/PC-ESP-01-A346/README.md) · [W347](../../studies/W347/README.md) · [W348](../../articles/PC-ESP-01-A348/README.md) · [W350](../../articles/PC-ESP-01-A350/README.md) · [W351](../../studies/W351/README.md)

## Articles

- [PC-ESP-01-A343 · A Fibonacci bound and the two numerator sets in the reciprocal sine problem](../../articles/PC-ESP-01-A343/README.md)  
  Under the original large-modulus and sum assumptions only the usual binary set and the known signed counterexample occur. Without the sum condition a missing double imposes two modulus bounds.
- [PC-ESP-01-A344 · Two integer searches for a missing doubling successor](../../articles/PC-ESP-01-A344/README.md)  
  Two finite searches and the analytic recurrence exclude a missing double above the proposed exponential threshold.
- [PC-ESP-01-A345 · Subexponential moduli and the small-error growth rate without doubling cycles](../../articles/PC-ESP-01-A345/README.md)  
  Without a complete doubling cycle the modulus grows subexponentially at threshold one. At error eta the lower and upper exponential rates both have leading term two divided by the base-three logarithm of the reciprocal error.
- [PC-ESP-01-A346 · Multiplicative dependence from congruences and weighted prime heights](../../articles/PC-ESP-01-A346/README.md)  
  A weighted height bound and simultaneous congruences imply multiplicative dependence for sufficiently large moduli.
- [PC-ESP-01-A347 · Lower bounds without a doubling cycle and denominators of constant covers](../../articles/PC-ESP-01-A347/README.md)  
  Shifted-prime divisors give a superpolynomial lower construction. The common denominator of a nonbinary covering is subexponential in its size.
- [PC-ESP-01-A348 · Four approximate reciprocal sine configurations under a numerator sum bound](../../articles/PC-ESP-01-A348/README.md)  
  At exponential moduli with sufficiently small relative row deficits, four positive lifts exhaust the low-sum possibilities.
- [PC-ESP-01-A349 · Reciprocal sine inequalities at all moduli with a one-percent margin](../../articles/PC-ESP-01-A349/README.md)  
  For all moduli with representative sum at most 1.01 times the modulus, a minimum row of 0.967 permits two orbit families and two sets at eleven.
- [PC-ESP-01-A350 · Two finite searches for reciprocal sine rows with a numerator budget](../../articles/PC-ESP-01-A350/README.md)  
  Two complete lists through modulus 2047 agree after interval testing. Both middle-range bounds exclude 997666 pairs.
- [PC-ESP-01-A351 · Scaling by units in cancellation identities and constant coverings](../../articles/PC-ESP-01-A351/README.md)  
  A scaled inverse sum bound determines the phases in the cancellation equation and the shifts of a constant cover.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-059

## Supplementary material

- [reconstruct.py](reconstruct.py)
- [search-records.json](search-records.json)

## Sources

- [Ron Graham and Kevin O'Bryant. A discrete Fourier kernel and Fraenkel's tiling conjecture](https://arxiv.org/pdf/math/0407306#page=23)
- [trureturing. A refutation of the ordinary residue-set interpretation of Graham and O'Bryant's Conjecture 5.2](https://www.trureturing.org/research/graham-obryant-inverse-sine-conjecture52-refutation/)
- [Ron Graham and Kevin O'Bryant. A discrete Fourier kernel and Fraenkel's tiling conjecture](https://arxiv.org/pdf/math/0407306#page=7)
- [Ron Graham and Kevin O'Bryant. A discrete Fourier kernel and Fraenkel's tiling conjecture](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20)
- [Ron Graham and Kevin O'Bryant. A discrete Fourier kernel and Fraenkel's tiling conjecture](https://arxiv.org/pdf/math/0407306#page=19)
- [Hu Tan and Ying Zhang. A proof of Fraenkel's conjecture](https://arxiv.org/abs/2609.01570)
- [Yang-Guang Yang. PC-ESP-01-A349 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A349/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A344 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A344/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A333 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A333/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A343 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A343/paper.md)
- [Ron Graham and Kevin O'Bryant. A discrete Fourier kernel and Fraenkel's tiling conjecture](https://arxiv.org/pdf/math/0407306#page=22)
- [Leonard M. Adleman, Carl Pomerance and Robert S. Rumely. On distinguishing prime numbers from composite numbers](https://math.dartmouth.edu/~carlp/PDF/paper37.pdf#page=24)
- [J. Pelikan, J. Pintz and E. Szemeredi. On the running time of the Adleman-Pomerance-Rumely primality test](https://publi.math.unideb.hu/paper/603/download/10_5486_PMD_2000_2339.pdf#page=2)
- [Kai (Steve) Fan and Paul Pollack. The maximal order of the shifted-prime divisor function](https://arxiv.org/pdf/2510.14167#page=7)
- [Kai (Steve) Fan and Paul Pollack. The maximal order of the shifted-prime divisor function](https://arxiv.org/pdf/2510.14167#page=8)
- [Pietro Corvaja and Umberto Zannier. A lower bound for the height of a rational function at S-unit points](https://arxiv.org/abs/math/0311030)
- [Zheng Xiao. Greatest common divisors for polynomials in almost units and applications to linear recurrence sequences](https://arxiv.org/abs/2110.01751)
- [Zheng Xiao. Greatest common divisors for polynomials in almost units and applications to linear recurrence sequences](https://arxiv.org/pdf/2110.01751#page=8)
- [Jan-Hendrik Evertse. The p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1)
- [Yang-Guang Yang. PC-ESP-01-A340 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A340/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A346 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A346/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A347 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A347/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A345 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A345/paper.md)
- [Leonard M. Adleman, Carl Pomerance and Robert S. Rumely. On distinguishing prime numbers from composite numbers](https://math.dartmouth.edu/~carlp/PDF/paper37.pdf#page=22)
- [J. Pelikan, J. Pintz and E. Szemeredi. On the running time of the Adleman-Pomerance-Rumely primality test](https://publi.math.unideb.hu/paper/603/download/10_5486_PMD_2000_2339.pdf#page=1)
- [Ron Graham and Kevin O'Bryant. A discrete Fourier kernel and Fraenkel's tiling conjecture](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=21)
- [Hu Tan and Ying Zhang. A proof of Fraenkel's conjecture](https://arxiv.org/pdf/2609.01570v2#page=10)
- [Yang-Guang Yang. PC-ESP-01-A350 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A350/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A351 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A351/paper.md)
- [Hu Tan and Ying Zhang. A proof of Fraenkel's conjecture](https://arxiv.org/pdf/2609.01570#page=10)
