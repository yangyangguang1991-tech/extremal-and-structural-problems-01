# Cotangent matrices and an unconditional dimension bound in Baker's problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A323

By [Kandhil and Rath, Theorems 3 and 5](https://arxiv.org/pdf/2212.00358#page=6), the nonprincipal even values are independent over the algebraic numbers and their rational span meets the span of the odd values only in zero. The even-character independence is due to [M. Ram Murty and V. Kumar Murty, Corollary 7](https://doi.org/10.1016/j.jnt.2011.04.003). The separation of the two spans is Theorem 5 of the cited survey. Thus $d(q)=d_-(q)+N-1$. Here $q\ge3$, $N=\varphi(q)/2$, and $d_-(q)$ and $d(q)$ denote the rational dimensions of the spans of $L(1,\chi)$ for odd and for all nonprincipal characters modulo $q$, respectively.

**Claim.** With $R$ and $w_n$ as below, one has

$$
 \frac{d_-(q)}{N}\ \ge\ \frac1{\sum_{n\in R}w_n^2}
 >\frac1{\zeta(2)\prod_{p\mid q}(1-p^{-2})}\ge\frac6{\pi^2}.
$$

In particular the lower limit of $d(q)/(\varphi(q)-1)$ is at least $1/2+3/\pi^2$. We give a refinement by averaging all rows with the same leading coordinate. The finite estimate can be used without a limiting argument.

## Cotangent rows

Set $G=(\mathbb Z/q\mathbb Z)^\times$, $M=\varphi(q)=2N$, $m=\operatorname{lcm}(q,M)$ and $U=(\mathbb Z/m\mathbb Z)^\times$. Use $\zeta_a=\exp(2\pi i/a)$. For an odd character the symmetric partial fractions for the cotangent give

$$
 \alpha_\chi=\frac{L(1,\chi)}{2\pi i}
   =\frac{1}{4q}\sum_{a\in G}\chi(a)
               \frac{\zeta_q^a+1}{\zeta_q^a-1}\in\mathbb Q(\zeta_m).
$$

Indeed the fraction is $\cot(\pi a/q)/i$ and the terms at positive and negative integers contribute equally. The symmetric series agrees with twice the convergent positive sum. For a rational relation with coefficients $c_\chi$ write $F=\sum_\chi c_\chi\chi$. Apply the automorphism raising $\zeta_m$ to $s\in U$ to the relation among the $\alpha_\chi$, substitute $sa$ for $a$ and pair opposite units. Then

$$
 \sum_{n\in R}w_nF((n/s)^s)=0,\qquad
 R=\{1\le n<q/2:(n,q)=1\},\qquad
 w_n=\frac{\cot(\pi n/q)}{\cot(\pi/q)}.
$$

Here $w_1=1$ and $0<w_n\le1/n$ by monotonicity of $t\cot t$ on $(0,\pi/2)$. The odd characters form a complex basis of the odd functions by orthogonality. Independent rational relations remain independent over $\mathbb C$ as coefficient vectors, by a nonzero rational minor. Their images therefore give $N-d_-(q)$ independent odd solutions of the displayed system. Arbitrary complex coefficients need not be fixed by the automorphisms.

## Fibers of the leading coordinate

For $x\in G$ draw $s$ uniformly among the units in $U$ with $s^{-s}=x\bmod q$. To justify this choice, process the primes $p\mid m$ in increasing order, writing $e=v_p(q)$, $f=v_p(m)$. If $e=0$, choose a uniform unit modulo $p^f$. Otherwise determine $s$ modulo $p^j$ for $j=1,\ldots,e$ in turn. Its exponent modulo $\varphi(p^j)=(p-1)p^{j-1}$ is already known from smaller primes and the previous digit. Since this exponent is a unit modulo the group order, the power is invertible and determines the base uniquely. At group order one the base is automatic. Uniqueness ensures compatibility. Choose the remaining lift to $p^f$ uniformly.

The number of choices at each free step is independent of $x$ and of earlier choices. Thus every fiber is nonempty, all fibers have the same size, and this sampling is uniform. The same counts hold for $s\mapsto(n/s)^s$ for every unit $n$, since knowing $n/s$ determines $s$.

## Rank and a variance improvement

Use $F(r)$ for $r\in R$ as the unknowns. For each $r$, choose $x$ uniformly from $r,-r$, then choose $s$ from its fiber. Multiply the equation by $+1$ if $x=r$ and by $-1$ otherwise. Replace $F(-a)$ by $-F(a)$ for $a\in R$. Let $V_r$ be this random row of coefficients. Its $r$th entry is always one. Indeed $n\mapsto x n^s$ bijects pairs of opposite units. All other coordinates are a signed permutation of the remaining weights. Put

$$
 D=\sum_{n\in R}w_n^2,\qquad
 E=\frac1N\sum_{r\in R}\mathbb E\|V_r-\mathbb E V_r\|^2 .
$$

The matrix $A$ with rows $\mathbb EV_r$ annihilates every relation above. Thus $\operatorname{rank} A\le d_-(q)$. Its trace is $N$ and its squared Frobenius norm is $N(D-E)$. For the orthogonal projection $P$ onto its image, $PA=A$. The matrix Cauchy inequality gives

$$
 |\operatorname{tr}A|^2\le \|P\|_{\rm F}^2\|A\|_{\rm F}^2
             =\operatorname{rank}(A)\|A\|_{\rm F}^2,\qquad
 \frac{d_-(q)}N\ge\frac1{D-E}.
$$

In particular $0\le E\le D-1$. For odd $q$, one can delete from $D$ every summand with $n^2\equiv-1\bmod q$. To see this, fix $x$ and such an $n$. Its order is four, so $4\mid M$. In the sampling at the prime two, $s$ is uniform modulo four. The destinations $xn^s$ are $xn$ and $-xn$ with equal probability. These always project to the same column, and no other label can occupy it in any row with this $x$. Thus the column entry averages to zero and its entire squared weight is saved. This also works for both signs of $x$. Distinct labels satisfying the condition give distinct columns. For $q=5$ the refinement gives $D-E=1$.

## Evaluating the denominator

Differentiating the cotangent expansion gives $(\pi/q)^2\csc^2(\pi a/q)=\sum_{k\equiv a\bmod q}k^{-2}$, with both signs allowed. On summing over $R$, exactly one representative of each opposite pair of integers coprime to $q$ contributes. Subtracting $N$ yields

$$
 D\cot^2(\pi/q)=\frac{q^2}{6}\prod_{p\mid q}(1-p^{-2})-N.
$$

Alternatively $D<\sum_{n\ge1,\ (n,q)=1} n^{-2}$ by finiteness and the weight bound. This proves the claim. The reciprocal of the latter infinite sum is $\prod_{p\nmid q}(1-p^{-2})\ge1-\sum_{p\nmid q}p^{-2}$. Thus $d_-(q)/N>1-1/Y$ when $q$ contains all primes through an integer $Y\ge2$, by the integral bound on the tail. This last observation alone gives no convergence for powers of a single prime. No particular subset of independent characters is specified by a rank bound. See [companion note PC-ESP-01-A326](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A326/paper.md) for the unrestricted limit.
