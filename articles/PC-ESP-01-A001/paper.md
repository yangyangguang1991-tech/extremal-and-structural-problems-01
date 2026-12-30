# The minimum length of a maximum weight spectrum code over a fixed field

Yang-Guang Yang  /  [PC-ESP-01-A001](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## Abstract

A linear code of dimension $k$ over $\mathbb F_q$ has at most $(q^k-1)/(q-1)$ different nonzero weights. For every fixed prime power $q$ we construct a code attaining that number with length at most $C_q q^k$. The constant is independent of dimension. The construction represents a short label by a collection of columns whose actual weight is recoverable from the label. It then combines the labels using integer radices and recovers the relative scales of the message blocks.

## 1. The problem

A message $a\in\mathbb F_q^k$ gives the word $aG$, where $G$ is a generator matrix of rank $k$. Its Hamming weight counts nonzero coordinates. Multiplication by a nonzero scalar preserves that count. Write

$$
 \theta_d=1+q+\cdots+q^{d-1},\qquad
 N_q(k)=\min\{n:\text{a linear }[n,k]_q\text{ code has }\theta_k\text{ nonzero weights}\}.
$$

Cohen and Tolhuizen [1, Section 5] ask about the exponential rate. This also treats the hyperplane case of the question about projective systems in Li, Li and Luo [2, Problem 5.3]. The multiplicity on a hyperplane is the length minus the corresponding word weight when all columns are nonzero. Zero columns can always be deleted.

**Theorem.** For every prime power $q$ there is a finite $C_q$ such that for every $k\ge1$

$$
 \theta_k\le N_q(k)\le C_q q^k.
$$

In particular $k^{-1}\log_q N_q(k)$ tends to one.

The lower bound counts the available positive integer weights. For $q=2$, give the coordinate columns multiplicities $1,2,\ldots,2^{k-1}$ in powers of two. The nonempty subset sums are precisely $1,\ldots,2^k-1$. In what follows $q\ge3$.

## 2. Encoding a local label

On a prescribed set of $d$ coordinates choose a label $f$ constant on each nonzero projective class, with $f(0)=0$ and all other labels in $\{1,\ldots,R-1\}$. Require $\gcd(q,R)=1$. Labels may coincide.

**Lemma.** At most $2Rq^{2d}$ columns supported on these coordinates realize a weight $W$ such that $W\bmod R$ determines $f$ and $f$ in turn determines the exact integer $W$.

**Proof.** Take one representative of each projective message and column and form the integer matrix $B_{a,u}=\mathbf1_{\{a\cdot u\ne0\}}$. The all-ones vector and matrix are denoted by $\mathbf1$ and $J$. We have

$$
 B\mathbf1=q^{d-1}\mathbf1,\qquad
 BB^\top=q^{d-2}(I+(q-1)J).
$$

For two different rows the forms are independent, so there are $(q-1)^2q^{d-2}$ vectors where both are nonzero. Dividing by $q-1$ counts projective columns. The diagonal entry is $q^{d-1}$. In dimension one $B=(1)$ and both identities still hold.

Regard the labels of nonzero classes as a column vector. Set $S=\sum_a f(a)$ and choose $0\le c<R$ so that $C=(q-1)S+c$ is divisible by $R$. Give the projective columns multiplicities

$$
 z=qB^\top f+c\mathbf1.
$$

These are nonnegative integers. For each nonzero message $W=q^{d-1}(f+C)$ by the two identities, whereas the zero message contributes zero. Multiply the residue by the inverse of $q^{d-1}$ modulo $R$ to read the label. It determines the actual weight by these formulas. Finally the column count is $q^d S+c\theta_d\le2Rq^{2d}$, as required.

**Composition.** For labels in a chosen order multiply every multiplicity of group $j$ by $\prod_{i<j}R_i$. Read the lowest label, subtract its entire weight, divide by its radix, and continue. The radices need only be coprime to $q$. If label $j$ uses $e_j$ coordinates, its cost is at most

$$
 2q^{2e_j}\prod_{i\le j}R_i. \tag{1}
$$

## 3. Recording the scales

Starting with $r_1=k$, take consecutive blocks of lengths $d_i=\lceil r_i/5\rceil$ and put $r_{i+1}=r_i-d_i$ until no coordinates remain. Write $m$ for the number of blocks. The inequality $r_{i+1}\le4r_i/5$ gives $m=O(\log(k+1))$, also when restarted at any later block.

First suppose $m>8$. Keep the first eight blocks as single groups and put all subsequent blocks into a ninth group $T$. Its dimension is at most $(4/5)^8k<k/5$. Every group has at most $\lceil k/5\rceil$ coordinates. For a nonzero block or group its leading value is its first nonzero coordinate. Fix a bijection from $\mathbb F_q^\times$ to the digits $0,\ldots,q-2$. Encode these labels in the following order.

1. **Tail.** The zero tail has label zero. Otherwise form a base-$(q-1)$ integer with one digit for each tail block. For each nonzero block encode its leading value divided by the leading value of $T$. Use digit zero for zero blocks. Add one to this integer. Choose the least radix greater than $(q-1)^{m-8}$ congruent to one modulo $q$.
2. **Pairs.** For each of the 36 unordered pairs of groups fix an order. Use label zero when both vanish and one when only one vanishes. If both are nonzero, encode the ratio of their leading values and add two. Use radix $q+1$.
3. **Blocks.** In their original order, encode each nonzero block by its projective class numbered from one to $\theta_{d_i}$ and use zero for the zero block. The radix $R_i'=\theta_{d_i}+q$ is congruent to one modulo $q$.

Each label is a function of a local projective class as required by the lemma. The block labels give the zero pattern and each block normalized to leading value one. The pair labels give relative scales among all nonzero groups. If there is just one nonzero group no such ratio is needed. The tail digits supply every missing scale within $T$. A zero digit causes no ambiguity because the block labels have already identified the vanishing blocks.

Thus the weights distinguish nonzero messages up to a common nonzero scalar. A nonzero message always has a positive block label and hence positive weight. This also proves that the matrix has full rank. When $m\le8$, only finitely many dimensions arise. Apply the lemma once with all projective classes labeled distinctly and enlarge the constant to cover them.

## 4. Cost of the construction

The product $P_0$ of the first 37 radices is $O_q((q-1)^m)$, polynomially bounded in $k$ at fixed $q$. Each of these labels uses at most $2\lceil k/5\rceil$ coordinates. By (1) their total cost is at most $74P_0q^{4\lceil k/5\rceil}=O_q(q^k)$.

Put $P=P_0\prod_i R_i'$. The exact factorization

$$
 R_i'=\frac{q^{d_i}}{q-1}\left(1+(q(q-1)-1)q^{-d_i}\right)
$$

shows how the tail cost is absorbed. Each positive block length occurs at most five times because the $r_i$ decrease strictly. Hence $\sum_i q^{-d_i}\le 5/(q-1)$. Using $1+x\le e^x$ gives $P=O_q(q^k)$.

We must still pay for realizing each label. If $h=m-i$ blocks follow block $i$, their radices have product at least $q^{r_i-d_i-h}$, since $R_j'\ge q^{d_j-1}$. The cost from (1) for this block is therefore at most

$$
 2Pq^{3d_i-r_i+h}\le 2Pq^{3-2r_i/5+h}.
$$

Here $h=O(\log(r_i+1))$ by restarting the geometric decrease. After division by $P$, the sum over all blocks is bounded by a constant times the convergent series $\sum_{r\ge1}(r+1)^{c_q}q^{-2r/5}$ for a fixed $c_q$. This proves the theorem.

## 5. Limits of the conclusion

The argument does not identify an optimal leading constant for $q>2$ or show that $N_q(k)/q^k$ converges. The constants depend on the field. The accompanying finite tests construct local multiplicities and decode small examples, including an extension field. They check the arithmetic separately from the uniform summability argument.

## References

1. Gerard D. Cohen and Ludo Tolhuizen, [Maximum weight spectrum codes with reduced length](https://arxiv.org/pdf/1806.05427#page=5), Section 5.
2. Shitao Li, Yang Li and Gaojun Luo, [Extremal character spectra of finite projective systems](https://arxiv.org/pdf/2610.42006#page=24), Problem 5.3.
