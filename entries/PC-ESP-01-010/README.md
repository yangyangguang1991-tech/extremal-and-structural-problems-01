# Pauli majorization beyond order two

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-010](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-010/README.md) · [Catalog](../../CATALOG.md)

For two constant blocks of Schmidt probabilities, each of length a power of two and both of the same length, which local embeddings minimize stabilizer Rényi entropy at every positive order?

## Scope

Write the two probabilities as $\lambda/L$ and $\mu/L$, each occurring $L$ times, where $\lambda+\mu=1$. Set $u=(\lambda-\mu)^2$ and $v=4\lambda\mu$. For any local qubit registers of dimensions at least $2L$, the matched computational basis minimizes the entropy. Its value is

$$
\frac{1}{1-\alpha}\log_2\frac{1+u^\alpha+v^\alpha}{2}
$$

for finite $\alpha>0$ other than one. At one it is half the binary entropy of $v$. The prefix and threshold arguments prove the same minimum. The direct single-qubit argument covers $\alpha\ge1/2$. The equality criterion in [A037](../../articles/PC-ESP-01-A037/paper.md) applies to each finite positive order. The result concerns these two blocks. It leaves the general spectrum in [E27](https://openquantumproblems.com/p/E27) open.

## Studies

[W034](../../articles/PC-ESP-01-A034/README.md) · [W035](../../articles/PC-ESP-01-A035/README.md) · [W036](../../articles/PC-ESP-01-A036/README.md) · [W037](../../articles/PC-ESP-01-A037/README.md)

## Articles

- [PC-ESP-01-A034 · Pauli majorization for two constant blocks of equal Schmidt multiplicity](../../articles/PC-ESP-01-A034/README.md)  
  A fidelity bound on every Pauli prefix proves matched-basis optimality for two equal multiplicities that are powers of two.
- [PC-ESP-01-A035 · Nonlocal stabilizer Renyi entropy when one party holds a single qubit](../../articles/PC-ESP-01-A035/README.md)  
  A direct two-variable curvature proof handles one single-qubit register and all orders at least one half.
- [PC-ESP-01-A036 · Two equal-length spectral blocks under arbitrary local embeddings](../../articles/PC-ESP-01-A036/README.md)  
  Two positive-part inequalities imply all the prefix bounds for two equal blocks. This is another proof of the same optimum.
- [PC-ESP-01-A037 · Nonlocal stabilizer entropy of all positive orders for two equal-length blocks](../../articles/PC-ESP-01-A037/README.md)  
  The full prefix proof gives a criterion for equality in terms of a two-dimensional stabilizer subspace.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-010

## Sources

- [Lorenzo Leone, Salvatore F. E. Oliviero and Alioscia Hamma. Stabilizer Rényi Entropy](https://arxiv.org/pdf/2106.12587#page=1)
- [Dongheng Qian and Jing Wang. Quantum non-local nonstabilizerness](https://arxiv.org/pdf/2502.06393#page=3)
- [Fabio Franchini and Salvatore Marco Giampaolo. Schmidt-Gauge Non-Local Magic: Representation, Optimality, and Mathematical Properties](https://arxiv.org/pdf/2608.02745#page=6)
- [Piotr Sierant. Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/pdf/2609.13106#page=3)
- [Piotr Sierant. Exact quantification of nonlocal magic](https://arxiv.org/pdf/2608.28563#page=3)
- [Michele Viscardi, Lorenzo Leone and Alioscia Hamma. Non-local Magic: closed-form solution and equivalence with magic of purification](https://arxiv.org/pdf/2609.04119#page=5)
- [Alexander S. Donahue. Nonlocal Magic Spectral Frontier, Part III](https://github.com/0thernes/nonlocal-magic-spectral-frontier)
- [Jaime Nistal. Computational-basis ordering of Schmidt spectra: an exact Rényi-index dichotomy](https://conjectures.nist.al/papers/schmidt-reference-renyi/paper.pdf#page=2)
- [Open Quantum Problems. E27, Computational-basis optimality of nonlocal stabilizer entropy](https://openquantumproblems.com/p/E27)
- [Lei-Yi-Nan Liu and Jian Cui. Entanglement, anti-flatness, and nonlocal nonstabilizerness: a unified perspective from entanglement spectrum](https://arxiv.org/pdf/2609.01993#page=1)
