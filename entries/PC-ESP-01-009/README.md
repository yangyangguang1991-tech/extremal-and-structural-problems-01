# Which side lengths admit balanced triangles?

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-009](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-009/README.md) · [Catalog](../../CATALOG.md)

For a cyclic group of order $m\ge2$, divisibility $2m\mid n(n+1)$ is necessary for balance at side $n$. The main question is which admissible lengths are exceptional. [Lin, Theorem 1](https://hexagonmath.org/pdf/2612.01894v1#page=1) proves existence for all admissible $n\ge (2^{24}m)^{24}$. [Theorem 8](https://hexagonmath.org/pdf/2612.01894v1#page=53) classifies the cyclic case when $\min(m,n)\le15$.

## Additional papers

- [Periodic extensions of prescribed words in Steinhaus triangles over abelian groups of odd order](../../Papers/Q009/009-Periodic-Extension/paper.pdf) · [Files and reproduction](../../Papers/Q009/009-Periodic-Extension/README.md)
- [Two slopes and two free endpoints in balanced Steinhaus triangles](../../Papers/Q009/009-Two-Slopes/paper.pdf) · [Files and reproduction](../../Papers/Q009/009-Two-Slopes/README.md)

## Endpoint corrections in antisymmetric Steinhaus triangles

For odd orders dividing the successor of a side divisible by three, the paper classifies the two endpoint changes that balance a specified antisymmetric family of rows. The result concerns only this family. Two programs check the prime restriction and the finite census independently.

[Text](corners/corners.md) · [PDF](corners/corners.pdf) · [TeX](corners/corners.tex) · [Reproduction](corners/README.md)

## Balancing triangles with free offsets

With the three slopes fixed, the classification allows arbitrary zero-sum offsets and changes at both endpoints. It does not decide which lengths work for unrestricted initial rows.

[Text](offsets/offsets.md) · [PDF](offsets/offsets.pdf) · [TeX](offsets/offsets.tex) · [Reproduction](offsets/README.md)

## One excess cell

A balanced row need not exist even when the triangular number is divisible by the modulus. For the pairs (15, 5), (21, 6), (14, 7) and (18, 8), the minimum histogram defect is one. There are respectively 88, 24, 1,464 and 1,908 ordered rows at this minimum. The paper also gives the distribution of the difference between the exceptional residues.

[Paper](one-defect/note.pdf) · [TeX](one-defect/note.tex) · [Independent enumerations](one-defect/README.md)

## Scope

Divisibility alone is insufficient. Chappelon records the cases (15, 5) and (21, 6). Lin's electronic supplement includes (14, 7) and (18, 8). The defect-one counts above refine the finite cases. They do not classify all admissible pairs.

The side family starting at 32 in [A028](../../articles/PC-ESP-01-A028/paper.md) and [A029](../../articles/PC-ESP-01-A029/paper.md) uses the same triangles. The two derivations use different recurrences. The table of words in [A026](../../articles/PC-ESP-01-A026/paper.md) gives Lin’s three sequences up to a sign on the first one.

## Studies

[W026](../../articles/PC-ESP-01-A026/README.md) · [W027](../../articles/PC-ESP-01-A027/README.md) · [W028](../../articles/PC-ESP-01-A028/README.md) · [W029](../../articles/PC-ESP-01-A029/README.md) · [W030](../../articles/PC-ESP-01-A030/README.md) · [W031](../../articles/PC-ESP-01-A031/README.md) · [W032](../../articles/PC-ESP-01-A032/README.md) · [W033](../../articles/PC-ESP-01-A033/README.md)

## Articles

- [PC-ESP-01-A026 · Admissible side lengths of balanced Steinhaus triangles modulo six](../../articles/PC-ESP-01-A026/README.md)  
  A finite-difference check of three nested prefix families covers all admissible sides modulo six.
- [PC-ESP-01-A027 · An additional family of side lengths for odd moduli](../../articles/PC-ESP-01-A027/README.md)  
  A cyclic coordinate formula and a complementary-list count give balanced triangles for one congruence class of sides at odd moduli.
- [PC-ESP-01-A028 · An infinite class of balanced triangles modulo eight](../../articles/PC-ESP-01-A028/README.md)  
  Three boundary strips correct a periodic tile for sides congruent to 32 modulo 48 at modulus eight.
- [PC-ESP-01-A029 · Admissible side lengths of balanced Steinhaus triangles modulo eight](../../articles/PC-ESP-01-A029/README.md)  
  Four seed families, two row extensions and two isolated words cover every admissible side modulo eight.
- [PC-ESP-01-A030 · Balanced Steinhaus triangles modulo ten](../../articles/PC-ESP-01-A030/README.md)  
  Twelve progressions of step sixty and the isolated side four give certificates for every admissible side modulo ten.
- [PC-ESP-01-A031 · A common construction of side lengths for balanced Steinhaus triangles](../../articles/PC-ESP-01-A031/README.md)  
  A block argument treats both sides 12km and 12km minus one for arbitrary modulus m, and a shorter step when m is twice an odd number.
- [PC-ESP-01-A032 · Balanced Steinhaus triangles at three odd primes](../../articles/PC-ESP-01-A032/README.md)  
  A direct formula and finite certificates cover every admissible side modulo eleven, thirteen and seventeen. For seventeen, sixteen progressions with endpoint corrections cover all sides congruent to minus one.
- [PC-ESP-01-A033 · Multiplicative subgroups and quadratic extensions in the construction of balanced triangles](../../articles/PC-ESP-01-A033/README.md)  
  Subgroup conditions yield odd-modulus constructions at consecutive lengths. A quadratic trace recurrence and a reflected construction give further examples.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-009

## Supplementary material

- [column-counts.cjs](column-counts.cjs)
- [column-counts.txt](column-counts.txt)
- [independent-026.py](independent-026.py)
- [supplement-026.md](supplement-026.md)
- [supplement-026.pdf](supplement-026.pdf)
- [supplement-026.tex](supplement-026.tex)

## Sources

- [Jonathan Chappelon and Shalom Eliahou. On the problem of Molluzzo for the modulus 4](https://arxiv.org/pdf/1102.2065#page=13)
- [Jonathan Chappelon. Balanced Steinhaus triangles](https://arxiv.org/html/2508.05159v1#S1)
- [Hanfeng Lin. Molluzzo's Problem for Finite Abelian Groups, Hexagon preprint and electronic supplement](https://hexagonmath.org/pdf/2612.01894v1)
- [Jonathan Chappelon. Balanced Steinhaus triangles](https://arxiv.org/html/2508.05159v1#S3.Thm4)
- [Yang-Guang Yang. PC-ESP-01-A029 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A029/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A028 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A028/paper.md)
- [Jonathan Chappelon. Balanced Steinhaus triangles](https://arxiv.org/html/2508.05159v1#S5)
- [Jonathan Chappelon. Balanced Steinhaus triangles](https://arxiv.org/html/2508.05159v1#S11)
- [Jonathan Chappelon. Balanced Steinhaus triangles](https://arxiv.org/html/2508.05159v1#S13)
- [Yang-Guang Yang. PC-ESP-01-A027 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A027/paper.md)
- [Keith Conrad. Gauss and Jacobi sums on finite fields and Z/mZ](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf#page=4)
- [Jonathan Chappelon. A universal sequence of integers generating balanced Steinhaus figures modulo an odd number (arXiv 0908.2516)](https://arxiv.org/pdf/0908.2516#page=25)
- [Jonathan Chappelon. Balanced simplices, Section 1.1 and reference 8](https://arxiv.org/pdf/1402.4912#page=2)
- [Hanfeng Lin. Molluzzo's Problem for Finite Abelian Groups, electronic supplement, Lemma S1 and Theorem S4](https://hexagonmath.org/pdf/2612.01894v1#page=71)
