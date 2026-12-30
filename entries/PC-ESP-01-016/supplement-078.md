# Sharp subunit variance bounds from the first variance inequality

## Input and claim

For a polynomial $P$ of degree $n\ge2$ let $z_i$ be its zeros with multiplicity. Let $h$ be the greatest distance from a zero to the nearest zero of $P'$. Write

$$
 \sigma_p=\min_{c\in\mathbb C}
 \left(\frac1n\sum_{i=1}^n |z_i-c|^p\right)^{1/p}.
$$

The external input is $h\le\sigma_1$, stated by [Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2). That preprint minimizes the mean distance over the complex plane, with multiplicities, exactly as above. We use its statement as a hypothesis. We give no independent verification of the full preprint.

For $0<p<1$, this input gives the sharp constant in every degree,

$$
 h\le n^{1/p-1}\sigma_p .
$$

If the zeros do not all coincide, equality occurs exactly when $n-1$ zeros coincide and the remaining one is distinct. For $n=2$ this includes every pair of distinct zeros. A concentration estimate below also quantifies near equality.

## Proof

A minimizing center $c$ exists by continuity and coercivity. Set $d_i=|z_i-c|$ and $S=\sum d_i^p$. If $S=0$ all zeros coincide and both sides vanish. Otherwise write $w_i=d_i^p/S$ and $a=\max_i w_i$. Then

$$
 \frac{h}{n^{1/p-1}\sigma_p}
 \le \frac{\sigma_1}{S^{1/p}/n}
 \le \sum_i w_i^{1/p}
 \le a^{1/p-1}\le1.
$$

The second inequality evaluates the first deviation at $c$. The third uses $w_i^{1/p}\le w_i a^{1/p-1}$. Equality requires $a=1$, so precisely one distance is nonzero.

For the converse an affine change reduces the polynomial, up to a constant, to the example $P(z)=z(z-1)^{n-1}$ in [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) and [Zhang, Remark 1.3](https://hexagonmath.org/pdf/2612.04066v1#page=2). Its derivative is $(z-1)^{n-2}(nz-1)$. The zero at the origin has nearest critical point $1/n$, and the other zero is critical for $n>2$. For $n=2$ both distances are $1/2$. Since $|c|^p+|1-c|^p\ge1$, the value $S=1$ attained at $c=1$ is minimal. This proves the lower bound directly.

## Stability and a refinement

Suppose $h\ge(1-\epsilon)n^{1/p-1}\sigma_p$, where $0\le\epsilon<1$ and $S>0$. For every minimizing center discard an index $j$ of greatest distance. Then

$$
 \sum_{i\ne j}|z_i-c|^p
 \le S\left(1-(1-\epsilon)^{p/(1-p)}\right).
$$

In particular the remaining $n-1$ roots lie in a disk whose radius is the right side raised to $1/p$. The diameter of that cluster is at most twice this radius. No uniqueness of the minimizing center is used.

A tighter bound at a prescribed largest mass is obtained by setting $s=\lfloor1/a\rfloor$. Then

$$
 \sum_i w_i^{1/p}
 \le s a^{1/p}+(1-sa)^{1/p}.
$$

Indeed, for two entries strictly between zero and $a$, transfer mass from the smaller to the larger until one reaches an endpoint. Convexity of the power makes the sum nondecreasing. Finitely many transfers leave at most one intermediate entry, proving the bound. This optimization is over mass vectors. It need not describe every realizable configuration of zeros.

The first-variance theorem remains attributed to Zhang. The elementary estimates and restricted multiplicity arguments in this volume are separate. The subunit conclusion is conditional on the stated first-variance input in every degree where no separate proof is used.
