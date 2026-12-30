# Two bounds for the length exponent of maximum weight spectrum codes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A008

**Result.** For each fixed prime power $q$, the minimum length $N_q(k)$ of a $k$-dimensional linear code with $(q^k-1)/(q-1)$ distinct nonzero Hamming weights satisfies

$$
\frac{q^k-1}{q-1}\le N_q(k)\le C_q k^{q-1}q^k,\qquad
\lim_{k\to\infty}\frac{\log_q N_q(k)}{k}=1 .
$$

Scalar multiples have equal weight, so the stated number of weights is maximal. The lower bound just counts the possible positive integer weights. We give two proofs of the exponent, one elementary and one with a polynomial loss.

## A local realization identity

On $d$ coordinates index the rows and columns of $B$ by projective messages and projective columns. Its entry is one if the dot product is nonzero and zero otherwise. Nonnegative integer column multiplicities $z$ contribute the weight vector $Bz$. With $J$ the all-ones matrix,

$$
B{\bf1}=q^{d-1}{\bf1},\qquad
BB^\top=q^{d-2}(I+(q-1)J).
$$

The off-diagonal count follows from surjectivity of a pair of independent linear forms. There are $(q-1)^2q^{d-2}$ vectors giving two nonzero values, and each projective point accounts for $q-1$ vectors. The diagonal count is the row sum. At $d=1$ use $B=(1)$ directly.

For a nonnegative integer label vector $f$ take $z=qB^\top f$. Its weight at a nonzero message is $q^{d-1}(f+c{\bf1})$ with $c=(q-1)\sum f$. At the zero message the weight is zero, with no shift. Also $B(qB^\top-(q-1)J)=q^{d-1}I$. Thus modulo any prime $\ell>q$ one can realize arbitrary projective labels by taking the representatives of $B^{-1}f$ between zero and $\ell-1$. Either construction works on a coordinate subset by zero extension.

## Elementary block construction

Set $b=\lceil k^{2/3}\rceil$, $m=\lceil k/b\rceil$, $D=q^{2b-1}$. Partition the coordinates into $m$ nonempty blocks of sizes $d_i\le b$, indexed from zero. For a message record the mask $U=\sum_i2^i1_{x_i\ne0}$ and the following mixed-radix digits.

- In each block record the projective class of its nonzero part, with a distinct label for each class and zero for an empty block. Use radix $q^{d_i}$.
- For each pair of nonzero blocks record the ratio of their leading nonzero coordinates with an injective labeling in radix $q$. Set this digit to zero when a block vanishes.

Fixing the first nonzero leading coordinate to one, the mask, individual classes and ratios recover the whole message up to a scalar. Write $H=\sum w_j f_j$ for the mixed-radix part, with each $w_j$ equal to the product of preceding radices. Their total product is $R=q^{k+\binom m2}$. Each digit is projectively invariant and vanishes on its local zero input.

For block $i$ take every projective column $2^iD/q^{d_i-1}$ times. This supplies the mask weight $DU$ and full rank. For digit $j$ on $d\le2b$ coordinates scale the first realization above by $2^m w_jD/q^{d-1}$. These factors are integers. If $I_j$ indicates that the local message is nonzero, the resulting weight is

$$
W(x)/D=U+2^m\left(H+\sum_j w_jc_j I_j\right).
$$

Reduction modulo $2^m$ gives the mask and hence every $I_j$. Subtract the shifts to recover $H$. Distinct projective messages have distinct weights.

Each digit uses fewer than $q^{2b}$ projective columns, each initial multiplicity at most $q^{1+2b+b}$, and the scaling factor is at most $2^mRD$. There are $O(m^2)$ digits. The mask costs at most $m2^mDq^b$ columns. Since $m^2=O(k^{2/3})$, this gives $q^{k+O_q(k^{2/3})}$, already proving the limit.

## Reducing the loss

For $q=2$ repeat the coordinate vectors with multiplicities $2^i$ for $0\le i<k$. Suppose $q=p^a>2$, $s=q-1$, $K=\mathbb Q(\zeta_s)$, $d=\varphi(s)$, $\mathcal O=\mathbb Z[\zeta_s]$. Reduction sending $\zeta_s$ to a generator of $\mathbb F_q^\times$ gives a prime ideal $\mathfrak p$ of norm $q$ since this generator has order $s$ prime to $p$. Let $u$ be the multiplicative lift taking zero to zero and other elements to the corresponding roots of unity.

Choose coefficients satisfying the following for every embedding and $0\le i<k$.

$$
c_i\in\mathfrak p^i\setminus\mathfrak p^{i+1},\qquad |\sigma(c_i)|\le C_q q^{i/d}.
$$

 To see existence, put $B_i=\lceil q^{(i+1)/d}\rceil$. The elements with power-basis coefficients in $[0,B_i]$ outnumber the $q^{i+1}$ residues modulo $\mathfrak p^{i+1}$. A nonzero difference $\beta$ in this ideal has all conjugates bounded by $dB_i$. Take any $y\in\mathfrak p^i\setminus\mathfrak p^{i+1}$, expand $y/\beta=\sum r_j\zeta_s^j$ over the power basis and subtract $\beta\sum\lfloor r_j\rfloor\zeta_s^j$ from $y$. The result has the desired residue and all conjugates at most $d^2B_i$.

The sum $S(x)=\sum_i c_i u(x_i)$ is injective. At the first differing coordinate $i$ the difference is nonzero modulo $\mathfrak p^{i+1}$, and all later terms vanish there. A geometric sum over each embedding bounds the nonzero integer norm of $S(x)-S(y)$ in absolute value by $A_q q^k$. By the prime number theorem for fixed arithmetic progressions, choose $\ell\equiv1\pmod s$ prime with $\ell>\max(q,A_q q^k)$ and $\ell=O_q(q^k)$. An interval from the lower endpoint to twice it suffices eventually. Increase the constant for small $k$. Since $\ell$ splits completely in $K$, reduction at any prime over it gives an injection $\bar S$ into $\mathbb F_\ell$, as a collision would make the norm divisible by $\ell$.

The function $F(x)=\bar S(x)^s$ distinguishes projective messages. The reduction of the $s$th roots of unity gives all $s$ distinct roots in $\mathbb F_\ell$, as $\ell$ is prime to $s$. Equality of two nonzero powers therefore means the encoded values differ by a reduced $u(\lambda)$. Equivariance of $S$ and injectivity give proportionality. Also $F$ vanishes only at zero.

In the expansion of $F$ there are at most $k^s$ ordered products. Each depends on at most $s$ coordinates, vanishes on its local zero input and is projectively invariant by homogeneity of degree $s$ in the lifts. Realizing each term modulo $\ell$ and concatenating yields a code with $W(x)\equiv F(x)\pmod\ell$. The kernel is trivial and all projective weights differ. Its length is at most $k^s(\ell-1)(q^s-1)/(q-1)$. This proves the polynomial bound.

## Context and verification

[Cohen and Tolhuizen, Section 5](https://arxiv.org/abs/1806.05427) pose the exponent question. Compare [Li, Li and Luo, Corollary 4.10 and Problem 5.3](https://arxiv.org/abs/2610.42006). For the arithmetic inputs see [cyclotomic splitting](https://openmaths.org/courses/NT-ANT/cyclotomic-fields.html) and [Kedlaya's notes on primes in progressions](https://kskedlaya.org/ant/chapter-5.html). The constants are for fixed $q$. The companion program tests the elementary block construction. It does not test the asymptotic prime theorem.
