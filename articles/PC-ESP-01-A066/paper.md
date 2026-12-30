# A common direction for exterior products in dimension five

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A066

For a six-dimensional subspace with one distinguished vector, two nearly saturated exterior occupations force a common direction in the other five dimensions. We give an explicit loss factor $2+\sqrt3/2$ on the interval $0\le q\le1/8$. This estimate addresses one step in the study of [nonlocal stabilizer entropy](https://openquantumproblems.com/p/E27). It does not assert optimality of the computational basis for arbitrary spectra.

## Statement and inputs

Take $d=2^n\ge8$. Let $\Pi$ be the restriction to $\Lambda^4\mathbb C^d$ of $d^{-2}\sum_P P^{\otimes4}$, with one Hermitian representative per Pauli label. This is a projection since fourth powers remove the phases. Write $\mathcal L=\operatorname{ran}\Pi$ and $\kappa=4/d$. For any ordered orthonormal four-tuple $A$ write $u_A$ for its unit exterior product and $C_A=\kappa^{-1}|\Pi u_A\rangle\langle\Pi u_A|$.

Choose a unit vector $h$ perpendicular to a five-plane $W$. In an orthonormal basis of $W$ put $B=\sum_{i<j<k}C_{hijk}$. For a unit $z\in W$ define $B_z$ by retaining the summands containing $z$ in a basis beginning with $z$. These are compressions of orthogonal projections, scaled by $\kappa^{-1}$, and hence independent of the free basis choices. If $\lambda_1,\lambda_2$ are the two largest eigenvalues of $B$, put $q=2-\lambda_1-\lambda_2$. We prove
$$
 0\le q\le1/8\quad\Longrightarrow\quad
 \min_{\|z\|=1,\ z\in W}(2-\operatorname{Tr}B_z)\le(2+\sqrt3/2)q .
$$
In particular, if $B$ is a rank-two projection both associated three-forms occupy a common direction. Neither form has to be assumed decomposable.

We use [Piotr Sierant, Appendix C](https://arxiv.org/pdf/2609.13106#page=29). Theorem 17 gives the scaled unitarity of one-particle annihilation, Corollary 4 bounds the sum over a five-plane and Proposition 10, equation (C39), bounds occupation of one fixed position in six dimensions. In our normalization these imply $B\preceq I$, $\operatorname{Tr}B\le2$ and $\operatorname{Tr}(B-B_z)\le1$. The last bound follows on $\mathbb Ch\oplus(W\ominus\mathbb Cz)$ by retaining only terms containing $h$.

## A quantitative lemma in dimension five

Work over a complex Hilbert space $W$ of dimension five. The inner product is linear in its second argument. Let $a_z$ be the adjoint of left exterior multiplication by $z$. Take orthogonal three-forms $\phi_1,\phi_2$ with squared norms $\lambda_i\le1$. Set $q=2-\lambda_1-\lambda_2$. In an orthonormal basis $e_a$ put $\psi_i=*\phi_i$, using the conjugate-linear Hodge star. Let $F_i,A_i$ have columns $a_{e_a}\phi_i,a_{e_a}\psi_i$, respectively. Suppose
$$
 [F_i^\dagger F_j]_{i,j=1}^2\preceq I_{10},\qquad
 \rho=A_1^\dagger A_1+A_2^\dagger A_2\preceq I_5.
$$
Then for $0\le q\le 1/8$ we have
$$
 m=\lambda_{\min}(\rho)\le c q,\qquad c=1+\sqrt{3}/2 .
$$
In particular, for some unit $z$ the sum of the squared norms $\|a_z\psi_i\|^2$ is at most $cq$. In coordinates take $z=\sum_a\overline{t_a}e_a$ for a unit minimum eigenvector $t$ of $\rho$. The conjugation is needed because contraction is conjugate linear in $z$.

### The kernel estimate

Exterior multiplication and contraction anticommute up to the inner product. Using complementary basis wedges gives
$$
 F_i^\dagger F_j=\langle\phi_i,\phi_j\rangle I-A_j^\dagger A_i.
$$
Indeed the $(a,b)$ entry before applying anticommutation is $\langle e_b\wedge\psi_j,e_a\wedge\psi_i\rangle$. The interchange of $i,j$ in the last matrix matters. The formula, the block bound and $\rho$ are preserved under a unitary change of the two forms, now denoted by subscripts $v,w$. They need no longer be orthogonal. Write $x=1-\|\phi_v\|^2$ and $1-\|\phi_w\|^2=q-x$. Thus $0\le x\le q$.

The skew matrix $A_v$ has squared singular values $a,a,b,b,0$ with $a\ge b\ge0$ and $a+b=1-x$. For completeness, if $A^T=-A$ and $A^\dagger A u=\sigma^2u$ with $\|u\|=1$ and $\sigma>0$, then $v'=\overline{Au}/\sigma$ is orthogonal to $u$ and $Av'=-\sigma\bar u$. This gives a skew block under unitary congruence. Iteration on its orthogonal complement proves the assertion.

We claim
$$
 mb\le x(1+q-x-b).
$$
There is nothing to show if $b=0$. Otherwise let $t$ span the kernel of $A_v$ with norm one. Since $t^T A_w t=0$, the vector $A_wt$ is perpendicular to $\bar t$, which spans the kernel of $A_v^\dagger$. Hence $y=A_v^\dagger A_wt$ is perpendicular to $t$ and $\|y\|^2\ge b\|A_wt\|^2\ge bm$. If $y=0$ the claim follows. Otherwise set $s=y/\|y\|$. Compress $I-[F_i^\dagger F_j]$ to $t$ in the first block and $s$ in the second. Its diagonal entries are $x$ and $q-x+\|A_ws\|^2$. The off-diagonal entry has modulus $\|y\|$ since the scalar cross term vanishes. Use $\|A_ws\|^2\le1-b$ and the nonnegative determinant.

### Six directions and a concavity bound

Take the equal-weight average over $v$ with coefficient vectors $(1,0),(0,1),(1,\pm1)/\sqrt2,(1,\pm i)/\sqrt2$. Put $p=ab$ and $L=\operatorname{diag}(\lambda_1,\lambda_2)$. Then
$$
 \mathbb E x=q/2,\qquad 12\mathbb E p=(\operatorname{Tr}L)^2+\operatorname{Tr}(L^2)-\operatorname{Tr}(\rho^2).
$$
In fact, direct summation for a coefficient vector $u$ gives $6\mathbb E\bar u_i u_j\bar u_k u_l=\delta_{ij}\delta_{kl}+\delta_{il}\delta_{jk}$. Apply this identity to $\|\phi_v\|^4$ and to $\operatorname{Tr}((A_v^\dagger A_v)^2)$. Six times the first average is $(\operatorname{Tr}L)^2+\operatorname{Tr}(L^2)$. Six times the second is $\operatorname{Tr}(\rho^2)+\operatorname{Tr}((\sum_i A_iA_i^\dagger)^2)=2\operatorname{Tr}(\rho^2)$ by skew symmetry. Subtraction uses $4p=2\|\phi_v\|^4-\operatorname{Tr}((A_v^\dagger A_v)^2)$.

Assume $m>cq$. The trace of $\rho$ is $4-2q$. Its decreasing eigenvalues are majorized by $(1,1,1,1-(2+c)q,cq)$, since the first three partial sums use the bound one and the fourth uses $m$. The vector is decreasing for $q\le1/8$. Taking sums of squares and using $\operatorname{Tr}(L^2)\ge(2-q)^2/2$ yields
$$
 \mathbb E p\ge\frac{2+(2c-2)q-(2c^2+4c+5/2)q^2}{12}.
$$
For $q=0$ the kernel estimate forces $b=0$, a contradiction. Otherwise retain the full numerator of that estimate. It gives
$$
 b\le B(x)=\frac{(1+q-x)x}{cq+x}=\frac{(1+(1+c)q)x}{cq+x}-x .
$$
On $[0,q]$ the function $B$ is concave and increasing. Indeed $B'(q)=c(1+(1+c)q)/((1+c)^2q)-1>0$. Furthermore $B(x)\le B(q)=1/(1+c)<(1-q)/2$. Thus $p\le f(x)=B(x)(1-x-B(x))$ and
$$
 f''(x)=(1-x-2B)B''-2B'-2(B')^2\le0 .
$$
With $u=1/(2c+1)=(3-\sqrt3)/6$, Jensen's inequality gives
$$
 \mathbb E p\le f(q/2)=1/6-u^2q-(u+u^2)q^2/4 .
$$
The lower bound minus this upper bound is $q(A-Dq)$ with $A=(c-1)/6+u^2$ and $D=(2c^2+4c+5/2)/12-(u+u^2)/4$. The elementary bounds $1.73<\sqrt3<1.74$ give $A>0.18$ and $D<1.42$. Since $1.42/8<0.18$, this is positive. The contradiction proves the lemma.

## Passage to the physical subspace

Choose orthonormal eigenvectors $\xi_i\in\mathcal L$ for the two largest eigenvalues of $B$ and let $\phi_i=\kappa^{-1/2}P_{\Lambda^3 W}a_h\xi_i$. Their Gram matrix is $L$. By Theorem 17 the vectors $\kappa^{-1/2}a_{e_a}\xi_i$ for both $i$ and all five $a$ form an orthonormal family. Projecting to $h\wedge\Lambda^2W$ gives $-h\wedge a_{e_a}\phi_i$. This proves the first block bound.

For $z=\sum_a\bar t_a e_a$ of norm one, complementary wedges give
$$
 t^\dagger\rho t=\sum_i(\|\phi_i\|^2-\|a_z\phi_i\|^2)
 \le\operatorname{Tr}(B-B_z)\le1 .
$$
This proves the second bound. At a minimum eigenvector of $\rho$ the contribution to $\operatorname{Tr}B_z$ from the two chosen states is $2-q-m$. The lemma now proves the assertion.

## Reproduction

The accompanying Gaussian-integer check tests the index order, conjugation and six-direction average on basis forms and complex examples. Its scalar samples concern the weaker constant $3$ for $q\le1/10$. The sharper bound follows from the concavity computation above. A separate rational check records the strict numerical comparisons. Neither finite test replaces the physical input theorems.
