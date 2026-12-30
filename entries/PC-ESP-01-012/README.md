# Eight positive Schmidt amplitudes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-012](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-012/README.md) · [Catalog](../../CATALOG.md)

For which ordered rank-eight spectra does the computational basis realize the optimum in all larger qubit registers, and how many inequivalent optimizing states occur?

## The limit of a scalar comparison for quartic occupations

For the three stated occupation constraints the sufficient product ratio is at least 89.152407365742. This paper determines the limiting ratio for the auxiliary polynomial inequality. Its upper obstruction applies only to that comparison. The exact calculation includes both data files and a separate checker based on column orbits.

[Text](../../articles/PC-ESP-01-A057/ceiling/ceiling.md) · [PDF](../../articles/PC-ESP-01-A057/ceiling/ceiling.pdf) · [TeX](../../articles/PC-ESP-01-A057/ceiling/ceiling.tex) · [Reproduction](../../articles/PC-ESP-01-A057/ceiling/README.md)

## Scope

The [preprint by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) states that the sorted basis attains the minimum at every Schmidt rank through eight, including embeddings in larger qubit registers. The articles here prove sufficient conditions by separate arguments. Their equality and local Clifford orbit results concern the specified families. A formula for the minimum alone does not classify the states attaining it.

## Studies

[W055](../../articles/PC-ESP-01-A055/README.md) · [W057](../../articles/PC-ESP-01-A057/README.md) · [W058](../../studies/W058/README.md) · [W059](../../articles/PC-ESP-01-A059/README.md) · [W060](../../articles/PC-ESP-01-A060/README.md) · [W061](../../articles/PC-ESP-01-A061/README.md) · [W062](../../articles/PC-ESP-01-A062/README.md) · [W063](../../articles/PC-ESP-01-A063/README.md) · [W064](../../articles/PC-ESP-01-A064/README.md) · [W065](../../articles/PC-ESP-01-A065/README.md) · [W066](../../articles/PC-ESP-01-A066/README.md) · [W068](../../articles/PC-ESP-01-A068/README.md) · [W071](../../studies/W071/README.md)

## Articles

- [PC-ESP-01-A055 · Two or three exceptional Schmidt amplitudes in larger qubit registers](../../articles/PC-ESP-01-A055/README.md)  
  Two exceptional positive amplitudes require no ratio bound. A trace test covers three on one side under the stated product condition.
- [PC-ESP-01-A056 · A logarithmic bound for Schmidt rank eight in arbitrary qubit registers](../../articles/PC-ESP-01-A056/README.md)  
  A product ratio through exp(4001/2000) suffices for the sorted matching in arbitrary qubit registers.
- [PC-ESP-01-A057 · Integer dual certificates for quartic and cubic occupation inequalities](../../articles/PC-ESP-01-A057/README.md)  
  A quartic occupation inequality holds through product ratio 89. There is a separate cubic estimate.
- [PC-ESP-01-A058 · Local Clifford orbits of minimizing states at Schmidt rank eight](../../articles/PC-ESP-01-A058/README.md)  
  In the three stated regimes all optimal physical states form one orbit under independent Clifford operations on the two whole registers.
- [PC-ESP-01-A059 · Arithmetic and geometric Schmidt spectra in arbitrary qubit registers](../../articles/PC-ESP-01-A059/README.md)  
  Arithmetic and geometric progressions and a third three-level family admit optimal sorted matchings with a single local Clifford orbit.
- [PC-ESP-01-A060 · Even multiplicities at rank eight and stability under adding a Bell pair](../../articles/PC-ESP-01-A060/README.md)  
  Even multiplicities at rank eight imply optimality in arbitrary registers. Adding one Bell pair preserves the optimized entropy through rank four.
- [PC-ESP-01-A061 · Perturbations of eight Schmidt amplitudes with an unbounded first ratio](../../articles/PC-ESP-01-A061/README.md)  
  Six regions admit independent perturbations. Three allow an unbounded first amplitude ratio. The sum of the largest four perturbations controls the remainder.
- [PC-ESP-01-A062 · A variable eighth amplitude following a fixed arithmetic progression](../../articles/PC-ESP-01-A062/README.md)  
  The last amplitude after the fixed progression from eight down to two can vary over the full positive ordered interval.
- [PC-ESP-01-A063 · Weighted triangles of fourth exterior-power occupations](../../articles/PC-ESP-01-A063/README.md)  
  Two weighted triangle inequalities hold for either convention of selection on an eight-frame.
- [PC-ESP-01-A064 · Rank-eight stabilizer entropy with four equal leading or trailing amplitudes](../../articles/PC-ESP-01-A064/README.md)  
  Four equal leading or trailing amplitudes suffice for rank-eight optimality, with one orbit of physical optimizers.
- [PC-ESP-01-A065 · Occupation in the fourth exterior power and distance to a stabilizer code](../../articles/PC-ESP-01-A065/README.md)  
  Pauli fourth moments bound a normalized exterior occupation, with an improved odd-rank coefficient. A local estimate for distance to a stabilizer code has a continuous equality family.
- [PC-ESP-01-A066 · A common direction for exterior products in dimension five](../../articles/PC-ESP-01-A066/README.md)  
  Two large exterior occupations in dimension five share a direction up to a loss of at most (2 + sqrt(3)/2)q for q at most 1/8.
- [PC-ESP-01-A067 · One larger and two smaller Schmidt amplitudes at rank eight](../../articles/PC-ESP-01-A067/README.md)  
  The sorted rank-eight matching is optimal for one larger and two smaller amplitudes without a ratio bound.
- [PC-ESP-01-A068 · Occupation and squared traces at two fixed positions in dimension five](../../articles/PC-ESP-01-A068/README.md)  
  For two fixed vectors and a five-plane, the weighted sum of the trace and the trace of the square is bounded by 14. A common direction also controls the cross terms.
- [PC-ESP-01-A069 · Two analytic ranges for two larger Schmidt amplitudes and one smaller amplitude](../../articles/PC-ESP-01-A069/README.md)  
  For two larger amplitudes and one smaller amplitude the minimum of the three ratios can be at most 11/8 or at least 5 in the analytic proof.
- [PC-ESP-01-A070 · Odd-dimensional occupation at two positions and the Pauli deficit](../../articles/PC-ESP-01-A070/README.md)  
  An odd-dimensional skew compression forces a crossing occupation. With a stabilizer position the sum is at most half the dimension rounded down.
- [PC-ESP-01-A071 · Rank-eight nonlocal stabilizer entropy with five equal amplitudes](../../articles/PC-ESP-01-A071/README.md)  
  Five coincident positive Schmidt amplitudes suffice at rank eight in arbitrary qubit registers. All physical optimizers form one local Clifford orbit.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-012

## Supplementary material

- [regenerate.py](regenerate.py)
- [regeneration.json](regeneration.json)

## Sources

- [Open Quantum Problems. E27, computational-basis optimality of nonlocal stabilizer entropy](https://openquantumproblems.com/p/E27)
- [Daegeon Kang. Computational-basis optimality of nonlocal stabilizer entropy for two three-qubit registers](https://github.com/d3741141-arch/e27-stabilizer-entropy)
- [Aryan Singh, project direction. Computational-basis optimality of nonlocal stabilizer entropy for rank-seven spectra and two exceptional amplitudes](https://research.shunyaekam.com/papers/schmidt-rank-seven/)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=3)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=9)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=34)
- [Yang-Guang Yang. PC-ESP-01-A071 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A071/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A065 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A065/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A057 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A057/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A055 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A055/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A056 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A056/paper.md)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=28)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=23)
- [Lv Zhang, Tian-Ren Jin and Heng Fan. Persistent nonlocal magic revivals from entanglement-spectrum broadening](https://arxiv.org/pdf/2611.38179#page=22)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=4)
- [Yang-Guang Yang. PC-ESP-01-A060 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A060/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A058 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A058/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A059 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A059/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A064 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A064/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A063 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A063/paper.md)
- [Simone Cepollaro, Gianluca Cuffaro, Matthew B. Weiss, Stefano Cusumano, Alioscia Hamma, Seth Lloyd. Stabilizer Entropy of Subspaces (arXiv 2512.23013)](https://arxiv.org/abs/2512.23013)
- [Gianluca Esposito, Michele Viscardi, Alioscia Hamma. Stabilizer entropy is trustworthy for mixed states (arXiv 2606.29443)](https://arxiv.org/abs/2606.29443)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=29)
- [Yang-Guang Yang. PC-ESP-01-A066 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A066/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A069 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A069/paper.md)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=30)
- [Yang-Guang Yang. PC-ESP-01-A067 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A067/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A068 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A068/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A070 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A070/paper.md)
- [Russell Lyons. Determinantal probability measures](https://arxiv.org/abs/math/0204325)
- [Saturnboots. Computational-basis optimality of nonlocal stabilizer entropy at Schmidt rank at most eight](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf)
