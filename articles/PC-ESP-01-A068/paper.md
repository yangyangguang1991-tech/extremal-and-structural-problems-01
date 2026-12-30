# Occupation and squared traces at two fixed positions in dimension five

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A068

Fixing two positions of a four-particle stabilizer projection leaves a positive operator on two-forms. For five remaining directions we prove $4\operatorname{Tr}(B^2)+3\operatorname{Tr}B\le14$. We also control the cross terms that occur when a further position is excluded. A trace above two is allowed in the estimates. We do not claim that such a frame exists.

## Two fixed vectors

Take $d=2^n\ge8$ and $\Pi=d^{-2}\sum_P P^{\otimes4}|_{\Lambda^4\mathbb C^d}$ with one Hermitian representative per Pauli label. Let $\mathcal L=\operatorname{ran}\Pi$, $\kappa=4/d$ and $C_A=\kappa^{-1}|\Pi u_A\rangle\langle\Pi u_A|$ for a unit wedge $u_A$ of four orthonormal vectors. The inner product is linear in its second argument. Write $a_z$ for the adjoint of left exterior multiplication by $z$.

Choose orthogonal unit vectors $x,y$ and an orthogonal five-plane $W$ in their common complement. In an orthonormal basis of $W$ put
$$
 B=\sum_{i<j} C_{xyij}=T^\dagger T,\qquad
 T\xi=\kappa^{-1/2}P_{\Lambda^2 W}a_y a_x\xi\quad(\xi\in\mathcal L).
$$
Let $L_0=TT^\dagger$, $\beta=\operatorname{Tr}B$ and $\eta_j=T\xi_j$ for a complete orthonormal basis of $\mathcal L$. Then $L_0=\sum_j|\eta_j\rangle\langle\eta_j|$. Define $K_{ab}=\sum_j\langle a_{e_b}\eta_j,a_{e_a}\eta_j\rangle$. The quantity $z^\dagger K z$ is the occupation of $x,y,z$, summed over the fourth position in $W$.

Our inputs are [Piotr Sierant, Appendix C](https://arxiv.org/pdf/2609.13106#page=29). Theorem 17 gives unit total occupation for any fixed orthonormal triple in a complete frame and normalized one-position occupation equal to the identity. Restricting the sum gives $K\preceq I$ and $B\preceq I$. Thus $\operatorname{Tr}K=2\beta\le5$.

## An operator bound

Let $d\Gamma(R)(u\wedge v)=Ru\wedge v+u\wedge Rv$. The key inequality is
$$
 L_0+d\Gamma(I-K)\preceq(3-\beta)I .
$$
By [Theorem 20, equation (C10)](https://arxiv.org/pdf/2609.13106#page=30), the map $a_y a_x C$ with $C(r\otimes\xi)=r\wedge\xi$ has squared operator norm at most $\kappa$. Restrict to $r\in W$, project the output onto $\Lambda^3W$ and divide by $\sqrt\kappa$. Thus $F(r\otimes\xi_j)=r\wedge\eta_j$ satisfies $FF^\dagger\preceq I$.

Write $M_\eta$ for left multiplication by the two-form $\eta$. On taking the conjugate-linear Hodge star from three-forms to two-forms, complementary basis wedges give
$$
 *FF^\dagger *^{-1}=\sum_j M_{\eta_j}^\dagger M_{\eta_j}
 =\beta I-d\Gamma(K)+L_0 .
$$
For the first equality, conjugation by the star takes exterior multiplication by two basis vectors to contraction by the pair, up to a common sign which cancels in the product. For the second, expand $M_\eta=\sum_{a<b}\eta_{ab}a_{e_a}^\dagger a_{e_b}^\dagger$ and use $a_{e_a}a_{e_b}^\dagger=\delta_{ab}-a_{e_b}^\dagger a_{e_a}$. The term with two pairings gives $\|\eta\|^2 I$. The terms with one pairing sum to $-d\Gamma(K_\eta)$ with $K_\eta$ the single-form contribution to $K$. The remaining term is $M_\eta M_\eta^\dagger=|\eta\rangle\langle\eta|$ on two-forms. Now $d\Gamma(I)=2I$ proves the inequality.

Taking the trace against $L_0$ uses $\operatorname{Tr}(L_0d\Gamma(R))=\operatorname{Tr}(KR)$, obtained by expanding on basis wedges. Consequently
$$
 \|B\|\le\min(1,3-\beta),\quad
 \operatorname{Tr}(B^2)\le(3-\beta)\beta-\operatorname{Tr}(K(I-K)).
$$
Write $e=2-\operatorname{Tr}(B^2)$. If $\beta=2+t$ with $0\le t\le1/2$, the eigenvalues of $K$ lie in $[0,1]$ with sum $4+2t$. Moving mass to the endpoints gives $\operatorname{Tr}(K^2)\le4+4t^2$. Hence
$$
 e\ge3t(1-t)\ge3t/2,\qquad
 4\operatorname{Tr}(B^2)+3\beta\le14-9t+12t^2 .
$$
For $\beta\le2$ the left side is at most $7\beta$. Equality at 14 requires a rank-two projection. It occurs for two computational labels and five of the other six points of an affine three-space. The remaining six points pair off by addition of the difference of the two labels. Exactly two pairs survive and their planes have different directions, so their projected wedges are orthogonal by Sierant's equation (39).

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

## Excluding a common direction

For a unit $z\in W$ let $B_{\bar z}$ retain only pairs in the four-plane perpendicular to $z$ in $W$. Choose the first two $\xi_i$ to be eigenvectors for the two largest eigenvalues of $B$. Apply the lemma to $\phi_i=*\eta_i$. Their Gram matrix is diagonal and their Hodge duals are $\eta_i$. For any two column vectors $v_i$, the sum $\sum_i a_{\bar v_i}\phi_i$ is, up to a common sign, $*\sum_i\bar v_i\wedge\eta_i$. The contraction property of $F$ gives the block bound. The other bound follows from the two positive summands of $K$ and coordinate conjugation. Thus for $q=2-\lambda_1-\lambda_2\le1/8$ some $z$ satisfies
$$
 2-\operatorname{Tr}B_{\bar z}\le (1+c)q\le3q .
$$
The two eigenvectors alone contribute at least $2-q-cq$ to the trace.

## Adding an eighth position

Take a unit vector $\ell$ perpendicular to $x,y,W$. For four-subsets of these eight basis vectors impose three conditions in order, namely exclusion of $\ell$, inclusion of $x$ and inclusion of $y$. Let $D_i$ sum the $C_A$ satisfying exactly the conditions other than $i$. All three conditions give $B$. For distinct $i,j$ we have $B+D_i+D_j\preceq I$. Inclusion follows from one-position occupation. Exclusion follows from Sierant's Theorem 22 on the seven-plane perpendicular to $\ell$ within this frame, using equality of the nonzero spectra of two opposite projection products.

Write
$$
 d_0=\operatorname{Tr}(B-B^2),\quad
 g_{ij}=\operatorname{Tr}(D_iD_j),\quad t_i=\operatorname{Tr}(D_i(I-B-D_i)),\quad
 \delta_i=\left(\sum_{j\ne i}g_{ij}-t_i\right)_+ .
$$
We prove for every pair
$$
 \delta_i+\delta_j\le
 \begin{cases}
 6e & \beta\le2,\\
 \min\{13e/2,1-2t,14(e-3t/2)\} & \beta=2+t,\ 0<t\le1/2 .
 \end{cases}
$$
Indeed $g_{ij}\le\min(t_i,t_j)$, hence $\delta_i\le g_{ij}$. The sum $\delta_2+\delta_3$ is bounded by $g_{12}+g_{13}\le\operatorname{Tr}(D_1(I-B))$. Also $\delta_1\le\operatorname{Tr}(D_1^2)$ by the same inequality, while each other excess is at most $t_1$. Every pair is therefore bounded by $\operatorname{Tr}D_1\le1$ using the triple $x,y,\ell$. Summing the five triple bounds for $x,y,w$ gives $2\beta+\operatorname{Tr}D_1\le5$.

For $q\le1/10$ choose $z$ as above, write $m_0=\operatorname{Tr}B_{\bar z}$ and let $R=\sum_iD_{i,\bar z}$ retain terms omitting $z$. Four triple bounds for $x,y,w$ with $w$ perpendicular to $z$ give $\operatorname{Tr}D_{1,\bar z}\le4-\beta-m_0$. In the six-plane spanned by $x,y$ and these four $w$, Proposition 10, equation (C39), gives $\operatorname{Tr}D_{i,\bar z}\le2-m_0$ for $i=2,3$. Thus $\operatorname{Tr}R\le3(2-m_0)+2-\beta$. Occupation at $z$ implies $B+\sum_iD_i-I\preceq B_{\bar z}+R$. Taking the trace against $D_i$ bounds $\delta_i$ since the right side is positive. It follows that
$$
 \delta_i+\delta_j\le\operatorname{Tr}((D_i+D_j)(B_{\bar z}+R))
 \le d_0+\operatorname{Tr}R\le e+9q .
$$
Here $D_i+D_j\preceq I-B$ and $B_{\bar z}\preceq B$.

If $\beta\le2$ and $q\le1/10$, the first two squared eigenvalues sum to at most $1+(1-q)^2$ and the tail contributes at most $q^2$. Thus $e\ge9q/5$. If $q\ge1/10$, the eigenvalues are weakly majorized by $(1,0.9,0.1,0,\ldots)$, so $e\ge0.18$ and the bound one suffices.

Suppose $\beta=2+t>2$. The operator bound gives $q\ge2t$. For $q\le1/10$, the tail has sum $q+t$, so $e\ge2q-q^2-(q+t)^2\ge67q/40$ and $e+9q\le13e/2$. For $q\ge1/10$, use $(1,0.9,0.1+t,0,\ldots)$ to obtain $e\ge0.18-0.2t-t^2$. For $0\le t\le1/10$, concavity and the two endpoints imply $13e/2\ge1-2t$. For larger $t$ use $e\ge3t/2$. Finally, if $t\le1/16$, then $e\ge3t(1-t)$ implies $15e\ge42t$, so $13e/2\le14(e-3t/2)$. For $t\ge1/16$ the same quadratic bound gives $14(e-3t/2)\ge21t(1-2t)\ge1-2t$.

## Reproduction

The Gaussian-integer test compares the Hodge identity entry by entry and samples the scalar estimates. The rational test checks the strict inequalities used in the dimension-five lemma. These checks are independent of the external operator theorems.
