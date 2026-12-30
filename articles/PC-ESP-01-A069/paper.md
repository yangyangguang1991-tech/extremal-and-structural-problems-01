# Two analytic ranges for two larger Schmidt amplitudes and one smaller amplitude

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A069

**Abstract.** For a pure state with positive Schmidt amplitudes $(H_1,H_2,h,h,h,h,h,L)$ in nonincreasing order put $R_*=\min(H_2/h,h/L)$. We prove global optimality of the sorted computational matching in arbitrary qubit registers for $R_*\le11/8$ or $R_*\ge5$. The proof uses two analytic estimates and exact power expansions of three polynomials of coordinate degree two. We classify all optimizing states. The remaining ratios are treated by a separate computer-assisted argument in [companion note PC-ESP-01-A071](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A071/paper.md).

## Route to the two ranges

The ordering of the three selection weights, the threshold estimate and the pair-sum polytope are shared with [companion note PC-ESP-01-A067](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A067/paper.md). Here the triple trace may exceed two under the available constraints. A sharper bound on its excess and a comparison for one large reciprocal avoid any assumption that the triple trace is at most two.

## The optimization and the benchmark

On a pure state of total dimension $D$ put $\pi=D^{-1}\sum_P\langle P\rangle^4$, using one Hermitian Pauli string per label. We minimize $-\log_2\pi$ over independent local unitaries on the two qubit registers. Their dimensions can differ. Let $\mu_0\ge\cdots\ge\mu_7>0$ be the positive Schmidt amplitudes, with all remaining entries zero. Write $p_i=\mu_i^2$, $\Delta=\prod_i\mu_i$ and $x_A=\prod_{i\in A}\mu_i$. We allow unnormalized amplitudes and divide degree-eight expressions by $(\sum_i p_i)^4$ at the end.

Identify $V=\{0,\ldots,7\}$ with $\mathbb F_2^3$. Of its seventy four-subsets, the fourteen with zero binary sum are affine planes. Denote this collection by $\mathcal A$. For the sorted representative with coefficients $\mu_i$ on $|i\rangle|i\rangle$ and all extra bits fixed at zero, the unnormalized purity is

$$
 \pi_0=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
      168\sum_{F\in\mathcal A}x_F^2+1344\Delta.
$$

[Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy) treats two three-qubit registers. The [E27 catalog](https://openquantumproblems.com/p/E27) lists an unrefereed [manuscript by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) claiming optimality through rank eight for arbitrary qubit registers. We allow arbitrary embeddings and do not rely on that claim. See [Sierant's Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3).

## Reduction to one frame

Write the state using orthonormal columns as $\sum_i\mu_i u_i\otimes\overline{v_i}$ with frames $U,V'$ in dimensions $d_A,d_B$. For $M=\operatorname{diag}(\mu_i)$ put

$$
 T_U=d_A^{-1}\sum_P (M^{1/2}U^\dagger P U M^{1/2})^{\otimes4},\qquad
 G(U)=\operatorname{Tr}T_U^2 .
$$

Define $T_{V'}$ likewise. Expanding a joint Pauli expectation gives a trace of the product of the two compressed matrices, up to a sign from transposition. The fourth power removes the sign. Thus the unnormalized purity is $\operatorname{Tr}(T_U T_{V'})\le\sqrt{G(U)G(V')}$, the rectangular form of [Sierant's Lemma 1](https://arxiv.org/pdf/2609.13106). For the identical frames the trace equals $G(U)$. If $G\le\pi_0$ on both sides, equality requires $T_U=T_{V'}$ and both squared norms equal to $\pi_0$.

In one dimension $d=2^n\ge8$, let $\Pi=d^{-2}\sum_P P^{\otimes4}$ restricted to $\Lambda^4\mathbb C^d$. This is an orthogonal projection since fourth powers remove Pauli multiplication phases. For increasing index sets let $u_A$ be the unit wedge of those columns. Put $q=4/d$, $N=UMU^\dagger$ and

$$
 \begin{aligned}
 C_A&=q^{-1}|\Pi u_A\rangle\langle\Pi u_A|,\quad b_A=\operatorname{Tr}C_A,\\
 C&=\sum_A C_A,\qquad X=\sum_A x_A C_A,\qquad Y=\sum_A x_A^2 C_A .
 \end{aligned}
$$

Matrices here act on the range of $\Pi$. Complete the frame and pad the spectrum with zeros. [Sierant's Proposition 2 and (B85)](https://arxiv.org/pdf/2609.13106#page=9) give

$$
 G(U)=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4
 +96\operatorname{Tr}X^2+72\operatorname{Tr}Y-\mathcal D(N),\qquad
 \mathcal D(N)\ge0 .
$$

Indeed the compressed fourth exterior power of $N$ is $qX$, and the trace for $N^2$ is $q\operatorname{Tr}Y$. The coefficients are $6d^2q^2$ and $18dq$. At a computational diagonal the defect vanishes. By the parallel-plane expansion in Sierant's (39), a nonplane gives zero, each plane gives a rank-one projection, and the two complementary planes of each direction give the same projection. Distinct directions give orthogonal projections. Extra planes outside the eight positions have weight zero. Thus $X_0$ has the seven eigenvalues $x_F+x_{F^c}$, one per complementary pair, apart from zeros. Subscript zero denotes the sorted representative. Consequently

$$
 b_A^0=\mathbf1_{\{A\in\mathcal A\}},\qquad
 \operatorname{Tr}X_0^2=\operatorname{Tr}Y_0+14\Delta .
$$

## Occupation inequalities

On the chosen eight columns, for every $i$,

$$
 \sum_{A\ni i}C_A\preceq I,\qquad
 \sum_{A\not\ni i}C_A\preceq I,\qquad C\preceq2I .
$$

For the first, complete to a basis. The number operator of one vector on the exterior power is the sum of its one-particle projections in the four slots. Between copies of $\Pi$ one can average over simultaneous Paulis, replacing each one-particle projection by $I/d$. The complete occupation compresses to $qI$ and dropping columns preserves the inequality. For the second, on the span $T$ of the other seven vectors [Sierant's Theorem 22](https://arxiv.org/pdf/2609.13106#page=34) gives $P\Pi P\preceq qP$ with $P$ projecting onto $\Lambda^4T$. Taking the squared norm of $P\Pi$ in the opposite order gives $\Pi P\Pi\preceq q\Pi$.

The scalar constraints on $b_A\ge0$ are

$$
 \begin{array}{lll}
 T_R&\sum_{A\supset R} b_A\le1& |R|=3,\\
 F_R&\sum_{A\subset R} b_A\le1& |R|=5,\\
 H_{R,i}&\sum_{i\in A\subset R} b_A\le2& |R|=6,\ i\in R .
 \end{array}
$$

These follow from [Sierant's (C40), Corollary 4 and Proposition 10](https://arxiv.org/pdf/2609.13106#page=34). For the triple, sum over an entire basis of fourth vectors before dropping the external terms. The five-dimensional estimate uses the volume form, while the last bound is the five-vertex inequality on complementary pairs in six dimensions. See also the [rank-seven note directed by Singh](https://research.shunyaekam.com/papers/schmidt-rank-seven/). The 280 inequalities are tight for $b^0$. Each triple determines one plane, and in a six-set the planes containing a specified point correspond by complementation to planes through the excluded pair avoiding that point, of which there are two. Summing the triple bounds gives $\delta=14-\operatorname{Tr}C\ge0$.

## Marked positions

At each marked position independently, let selection mean either inclusion in $A$ or exclusion from $A$. Write $U_T$ for the sum of $C_A$ satisfying all marks in $T$, with $U_\varnothing=C$. A nonempty mark set gives $U_T\preceq I$. For one, two and three marks in the same direction the trace bounds are $7,3,1$ respectively. For inclusions sum the triple rows through the prescribed points, dividing by the number of eligible triples per four-set. For exclusions sum over five-subsets of the $m=7,6,5$ remaining positions and divide by $m-4$. For a mixed pair use the six-sets containing the included point inside the remaining seven positions. Each qualifying four-set is counted three times, giving $6\cdot2/3=4$. All these bounds are attained in the computational basis. Four marks of the same kind have trace at most one by retaining any three.

Let the common amplitude be $h>0$. For each larger amplitude select inclusion and for each smaller one select exclusion. Write $a_i\ge1$ for the ratio of the larger to the smaller of the amplitude and $h$. Divide all $x_A$ by $g=h^4\prod_{\mu_i<h}(\mu_i/h)$, and $X,Y$ by $g,g^2$ respectively. The new weight is the product of the selected ratios, so the rescaled $X$ is

$$
 X=\sum_T\left(\prod_{i\in T}(a_i-1)\right)U_T .
$$

For $Y$ replace $a_i$ by $a_i^2$. Thus any comparison of all relevant marked traces with the sorted arrangement gives a trace gain of at least $\delta$ in $Y$, coming from the constant term.

## How the two-position estimates enter

The sign pattern of interest below is exclusion of the smaller amplitude and inclusion of the two larger ones. We give the operator and common-direction estimates of [companion note PC-ESP-01-A068](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A068/paper.md) here. Symbols in the auxiliary lemmas are local. In particular $K$ denotes a one-particle matrix, while $K_0$ will denote a product of three scalar differences.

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
We need $\delta_i+\delta_j\le6e$ for $\beta\le2$, and $\delta_i+\delta_j\le1-2t$ for $\beta=2+t>2$. In the second case we also keep an intermediate bound below. Indeed $g_{ij}\le\min(t_i,t_j)$, hence $\delta_i\le g_{ij}$. The sum $\delta_2+\delta_3$ is bounded by $g_{12}+g_{13}\le\operatorname{Tr}(D_1(I-B))$. Also $\delta_1\le\operatorname{Tr}(D_1^2)$ by the same inequality, while each other excess is at most $t_1$. Every pair is therefore bounded by $\operatorname{Tr}D_1\le1$ using the triple $x,y,\ell$. Summing the five triple bounds for $x,y,w$ gives $2\beta+\operatorname{Tr}D_1\le5$.

For now take any unit $z\in W$, write $m_0=\operatorname{Tr}B_{\bar z}$ and let $R=\sum_iD_{i,\bar z}$ retain terms omitting $z$. Four triple bounds for $x,y,w$ with $w$ perpendicular to $z$ give $\operatorname{Tr}D_{1,\bar z}\le4-\beta-m_0$. In the six-plane spanned by $x,y$ and these four $w$, Proposition 10, equation (C39), gives $\operatorname{Tr}D_{i,\bar z}\le2-m_0$ for $i=2,3$. Thus $\operatorname{Tr}R\le3(2-m_0)+2-\beta$. Occupation at $z$ implies $B+\sum_iD_i-I\preceq B_{\bar z}+R$. Taking the trace against $D_i$ bounds $\delta_i$ since the right side is positive. It follows that
$$
 \delta_i+\delta_j\le\operatorname{Tr}((D_i+D_j)(B_{\bar z}+R))
 \le d_0+\operatorname{Tr}R\le e+3(2-m_0) .
$$
Here $D_i+D_j\preceq I-B$ and $B_{\bar z}\preceq B$.

If $\beta\le2$ and $q\le1/10$, choose $z$ as in the common direction estimate. Then $e+3(2-m_0)\le e+9q$. The first two squared eigenvalues sum to at most $1+(1-q)^2$ and the tail contributes at most $q^2$. Thus $e\ge9q/5$. If $\beta\le2$ and $q\ge1/10$, the eigenvalues are weakly majorized by $(1,0.9,0.1,0,\ldots)$, so $e\ge0.18$ and the bound one suffices.

## Three marked positions with both signs

In this argument $h$ again denotes the common amplitude. Index the three marks with the unique sign first. Use one of the following choices in the order displayed.

- For $(H,h,h,h,h,h,L_1,L_2)$ use inclusion of the leading position and exclusion of the two trailing ones. Set $u=(H/h-1,h/L_1-1,h/L_2-1)$ and $g=h^2L_1L_2$.
- For $(H_1,H_2,h,h,h,h,h,L)$ use exclusion of the trailing position and inclusion of the first two. Set $u=(h/L-1,H_1/h-1,H_2/h-1)$ and $g=h^3L$.

The entries are in decreasing order within each spectrum, allowing ties. For $T=\{1,2,3\}$ write $Z_J$ for the sum of $C_A$ selecting exactly $J$ among the marks. In the rest of this argument use

$$
 \begin{aligned}
 S_i&=\sum_{J\ni i}Z_J,\quad B=Z_T,\quad D_i=Z_{T\setminus\{i\}},\quad U_i=B+D_i,\\
 N&=(3,4,4),\quad \beta=\operatorname{Tr}B,\quad
 l_i=7-\operatorname{Tr}S_i,\quad f_i=N_i-\operatorname{Tr}U_i,\\
 s_i&=u_j u_k\quad(\{i,j,k\}=T),\quad K_0=u_1u_2u_3,\\
 V_1&=\sum_i u_i S_i,\qquad P=\sum_i s_i U_i,\qquad X=C+V_1+P+K_0B .
 \end{aligned}
$$

Here $N_i$ are counts, separate from the marginal square root $N$. The single and pair bounds give $l_i,f_i\ge0$, $B+D_i+D_j\preceq I$ for $i\ne j$, and $\operatorname{Tr}(Z_\varnothing+Z_{\{i\}})\le N_i$ by reversing the other two marks. The five-set or triple bound gives $\operatorname{Tr}D_1\le1$. In the first pattern $\beta\le2$ by the six-dimensional bound with one fixed position. In the second, that bound gives $\operatorname{Tr}Z_\varnothing\le2$.

In the sorted arrangement on seven directions $C_0=2I$ and $S_{i,0}=I$. Two complementary pairs have a plane selecting all three marks. Indeed either the two excluded or the two included points determine three planes, one containing the third point. Each of the remaining five pairs has a plane selecting exactly two marks, with multiplicity $N_i-2$ for the edge missing $i$. Thus

$$
 J(s)=\operatorname{Tr}P_0^2=\sum_i N_i s_i^2+4\sum_{i<j}s_i s_j .
$$

Carry the marks, deficits and multiplicities along whenever ordering the weights. The following comparison will be used for $\beta\le2$ under one additional cross-term bound. In this case $\operatorname{Tr}(Y_0-Y)\ge\delta$ from the marked expansion.

## Smallest edge weight at most one

Order $s_1\ge s_2\ge s_3=c$, breaking ties to have $u_1\le u_2\le u_3$. Suppose $c\le1$. Put $d_B=2-\beta\ge0$ and $d'=(\operatorname{Tr}Z_\varnothing-2-d_B)_+$. Then $d'\le l_i\le\delta$. Indeed

$$
 \operatorname{Tr}S_i=\operatorname{Tr}(Z_{\{i\}}+U_j+U_k-B)
 \le11-\operatorname{Tr}Z_\varnothing-\beta,
$$

and $\operatorname{Tr}(C-S_i)\le7$. This allows $\operatorname{Tr}Z_\varnothing>2$ in the first pattern.

For $F_L(t)=\operatorname{Tr}(L-tI)_+$ use its variational form as the maximum of $\operatorname{Tr}H(L-tI)$ over positive contractions $H$. Compare $C+P$ with $C_0+P_0$. The latter has eigenvalues $M=2+\sum s_i$ twice and $2+s_i$ with multiplicities $N_i-2$, apart from zeros. The former is bounded by $MI$. The actual minus sorted difference of the two functions is at most $-\delta$ at zero and vanishes at $M$.

For $t=2+s_i$ put

$$
 h(J)=h_0+\sum_{j\in J}(h_j-h_0),\qquad
 (h_0,h_1,h_2,h_3)=(1-c,1,1,t-1-c).
$$

The slopes and intercept are nonnegative and $2h_0+\sum_i(h_i-h_0)=t$, hence $\sum_J h(J)Z_J\preceq tI$. Subtract $h(J)$ from the coefficient of $Z_J$ in $C+P$ and take the positive part. The remainder is $c$ at the empty set, zero at singletons, $r_i=(2+s_i-t)_+$ on the edge missing $i$ and $M-t-c$ on $T$. Thus with $R=M-t-c-\sum r_i$,

$$
 C+P\preceq tI+cZ_\varnothing+\sum_i r_i U_i+RB .
$$

At the three thresholds in increasing order $R=c,s_2,s_2$. The difference in positive-part traces is therefore at most

$$
 c(\operatorname{Tr}Z_\varnothing-2)-R d_B-\sum_i r_i f_i\le cd'.
$$

The first function is convex between thresholds and the second linear. Integrating the piecewise linear upper bound and multiplying by two gives

$$
 \operatorname{Tr}(C+P)^2-\operatorname{Tr}(C_0+P_0)^2
 \le-(2+c)\delta+cd'(2+2s_1+s_2)\le\sum_i u_i^2l_i.
$$

Indeed $\sum u_i^2+c-2s_1-s_2=(u_3-u_2-u_1/2)^2+3u_1^2/4$. Use $d'\le\delta$, $c\le1$ and $cd'\le l_i$. Repeated knots are allowed.

## The excess at each edge

Return to the original sign order. Use the nonnegative quantities

$$
 \begin{aligned}
 e&=2-\operatorname{Tr}B^2,\quad d_0=\beta-\operatorname{Tr}B^2,\quad p_i'=\operatorname{Tr}BD_i,\\
 g_{ij}&=\operatorname{Tr}D_iD_j,\quad t_i=\operatorname{Tr}D_i(I-U_i),\qquad
 \delta_i=\left(\sum_{j\ne i}g_{ij}-t_i\right)_+ .
 \end{aligned}
$$

Trace against $B,D_i,D_j$ in $B+D_i+D_j\preceq I$ to obtain

$$
 p_i'+p_j'\le d_0,\qquad g_{ij}\le\min(t_i,t_j),\qquad \delta_i\le g_{ij}\quad(i\ne j).
$$

Here $d_0\le e$ since we are treating $\beta\le2$. The additional estimate needed for this branch is $\delta_i+\delta_j\le6e$ for distinct $i,j$.

The two-fixed-vector argument above establishes this estimate for the second pattern, which is the one we use. The first pattern in the notation clarifies the different role of the empty selection.

## The remaining quadratic terms

Again order the weights. Suppose $s_3\ge1$. Put $r=(a,b,c)=s/K_0$, $\theta=1/s_3=ab$ and $\alpha=1-\theta^2$. Thus $b\le1$. We prove

$$
 \alpha(\operatorname{Tr}P^2-J(s))\le K_0^2 e+2K_0\sum_i s_i(e-p_i').
$$

Expansion gives

$$
 \operatorname{Tr}U_i^2=N_i-f_i-d_0+p_i'-t_i,\qquad
 \operatorname{Tr}U_i U_j=2-e+p_i'+p_j'+g_{ij}\quad (i\ne j).
$$

Let $F=2\sum_{i<j}r_ir_jg_{ij}-\sum_i r_i^2t_i$. Expand $2r_ir_j=r_i^2+r_j^2-(r_i-r_j)^2$ and use $\delta_1,\delta_1,\delta_2$ as lower bounds for $g_{12},g_{13},g_{23}$ in the subtracted terms. This gives

$$
 F\le [2bc-(a-b-c)^2]\delta_1+(2bc-c^2)\delta_2+c^2\delta_3 .
$$

If $\delta_i+\delta_j\le m$ for distinct indices, then

$$
 \begin{aligned}
 F&\le m U',\qquad U'=\max\{2bc-c^2,\,2bc-(a-b-c)^2/2\},\\
 U'&\le U=\min\{2bc,\max(b^2,a(b+c)-a^2/2)\}.
 \end{aligned}
$$

For positive $m$, the nonnegative triples $\delta_i/m$ with pair sums at most one lie in the convex hull of zero, the three unit vectors and the all-half vector. A zero coordinate leaves a triangle, while positivity requires all pair constraints tight at any vertex. The first coefficient is at most the sum of the last two, and the second is at least the third. Substitution and $2bc\le b^2+c^2$ give the claim, which also holds for $m=0$.

Use $m=6e$. At $e=0$ the desired estimate follows immediately. Otherwise put $v=d_0/e$ and $w_i=p_i'/e$. Dropping nonnegative $f_i$ terms, it suffices to show

$$
 \begin{aligned}
 \alpha F/e\le{}&1+2\sum_i r_i(1-w_i)\\
 &+\alpha\left[\sum_i r_i^2(v-w_i)+2\sum_{i<j}r_i r_j(1-w_i-w_j)\right].
 \end{aligned}
$$

The right side is affine on $0\le v\le1$, $w_i\ge0$, $w_i+w_j\le v$ for distinct indices. Its vertices to test are the origin and the five preceding vertices at $v=1$.

For $0\le x\le1$ we use

$$
 \begin{aligned}
 1+4x&\ge8x^2(1-x^4),\qquad 1+2x\ge5x^2(1-x^4),\\
 1+2\sqrt2 x&\ge(9-\sqrt2)x^2(1-x^4).
 \end{aligned}
$$

Indeed $5+14x-38x^2+38x^6$ is positive. On the intervals cut by $0,1/2,3/4,1$, its Bernstein coefficients of degree six multiplied by $15\cdot4^6$ are respectively

$$
 \begin{array}{rrrrrrr}
 307200&378880&411648&405504&360448&276480&190080\\
 190080&146880&103072&63216&34152&26140&54570\\
 54570&83000&147872&264576&453632&742400&1167360 .
 \end{array}
$$

For endpoints $l,r$ substitute $x=l+(r-l)y$ and replace $y^k$ by coefficients $\binom jk/\binom6k$ in the basis $\binom6j y^j(1-y)^{6-j}$. Divide the bound by five. For the first comparison use $x^2(1-x^4)\le x$, for the second multiply by $25/38$, and for the third use $\sqrt2\ge7/5$.

- At $w=0$ the right side of the required estimate is at least $1+6\sqrt{bc}+6\alpha bc$. At a unit vector it is at least $1+4\sqrt{bc}+4\alpha bc$. Both dominate $12\alpha bc$ by the first comparison with $x=\sqrt{bc}$ since $ab\ge bc$.
- At the all-half vertex the value is $1+a+b+c+\alpha(a^2+b^2+c^2)/2$. This is at least $1+2b+\alpha b^2\ge6\alpha b^2$ by the second comparison, since $ab\ge b^2$.
- At the same vertex set $z=a(b+c)/2\le ab$. Then $a^2\ge z$ and $6\alpha[a(b+c)-a^2/2]\le9\alpha z$. By arithmetic and geometric means, $a+b+c\ge2\sqrt{2z}$ and $(a^2+b^2+c^2)/2\ge\sqrt2 z$. Apply the third comparison at $\sqrt z$ with $\alpha\le1-z^2$.

This proves the quadratic estimate.

## Recombination when the triple has trace at most two

Use $\theta=1$ if $s_3\le1$ and $\theta=1/s_3$ otherwise. Apply the small-weight comparison with $\sqrt\theta\,u_i$. Its excess for $C+\theta P$ is at most $\theta\sum_i u_i^2l_i$. Restoring $P$ adds

$$
 2(1-\theta)(\operatorname{Tr}CP-\operatorname{Tr}C_0P_0)
       +(1-\theta^2)(\operatorname{Tr}P^2-J(s)).
$$

The first term is nonpositive by $C\preceq2I$. For the second, the quadratic estimate when needed uses precisely the losses from $(K_0 B)^2$ and its cross term with $P$. The cross term with $C$ has nonnegative loss since $\operatorname{Tr}CB\le4$. Finally $\operatorname{Tr}V_1^2\le7(\sum u_i)^2-\sum u_i^2l_i$ by $S_i\preceq I$. This covers the remaining excess. Cross terms involving $V_1$ have nonnegative loss by contraction and the trace bounds.

We have shown $\operatorname{Tr}X^2\le\operatorname{Tr}X_0^2$ in this branch. The single-frame loss is at least $72g^2\delta+\mathcal D(N)$. If one $u_i$ vanishes, the comparison holds even without the assumption on $\beta$. Only one edge can then be active and there is no triple term. Each square or cross term is bounded separately by contraction and trace, with $C\preceq2I$.

## When the triple has trace above two

Only the two-larger pattern needs this part. Assume $u_i>0$ and $\beta=2+t>2$. We use $x,y$ for the two larger positions, $\ell$ for the smaller one and $W$ for the five ordinary directions. A basis change in $W$ preserves every $Z_J$ by unitarity on its exterior powers. We first bound $t$.

We use the following odd-dimensional argument from [companion note PC-ESP-01-A070](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A070/paper.md). The proof is included because its improvement from a half to a third enters the parameter estimates.

## A Pfaffian formula

Put $Q^T=\epsilon_Q Q$ and $PQP=\chi(P,Q)Q$ for Pauli labels. In the vectorization basis $\operatorname{vec}(Q)/\sqrt d$ of the doubled register, $P\otimes P$ has eigenvalue $\epsilon_P\chi(P,Q)$. Character orthogonality therefore makes the four-copy average the projection onto the vectors $\operatorname{vec}(Q)\otimes\operatorname{vec}(Q)/d$. Only skew $Q$ contribute on the antisymmetric subspace. In a unit four-fold wedge the 24 terms group into three pairings of eight terms, with common factor $8/(d\sqrt{24})$ before the Pfaffian. Complex conjugation of $Q$ changes at most a sign. Thus
$$
 b_A=\frac{2}{3d}\sum_{\epsilon_Q=-1}|\operatorname{Pf}((U^T Q U)_{A,A})|^2,\qquad
 \operatorname{Pf}(M)=M_{12}M_{34}-M_{13}M_{24}+M_{14}M_{23}.
$$
Here $T$ on a matrix denotes ordinary transpose.

## Crossing an odd subspace

Let $d\ge8$, let $x,y$ be orthogonal unit vectors and let $W$ be an $m$-plane perpendicular to both with $m$ odd. In an orthonormal basis of $W$ write $\beta=\sum_{i<j}b_{xyij}$. We prove $2\beta\le m-1/3$.

Extend the frame to a unitary $U$, starting with $x,y,W$. For each skew Pauli set
$$
 A=U^TQU=\begin{pmatrix}0&a&v^T\\-a&0&w^T\\-v&-w&C\end{pmatrix},\qquad
 J=aC-vw^T+wv^T .
$$
The matrix $A$ is skew and unitary. The entries $J_{ij}$ are the principal Pfaffians through $x,y$. If $a\ne0$, the Schur complement of the first two positions is $J/a$. Its inverse is the bottom right block of $A^\dagger$, a contraction. Thus $\|Jz\|\ge |a|\|z\|$, also true for $a=0$. The compression of $J$ to $W$ is odd and skew. A unit kernel vector there shows that the squared Frobenius norm of the block from $W$ to the remaining coordinates is at least $|a|^2$.

The skew Paulis divided by $\sqrt d$ are an orthonormal basis of the skew matrix space. The skew part of $\bar x y^\dagger$ has squared Frobenius norm $1/2$ by orthogonality. Parseval gives $\sum_{\epsilon_Q=-1}|x^TQy|^2=d/2$. Thus the occupations crossing from $W$ to the remaining coordinates sum to at least $1/3$. For any orthogonal triple in a complete frame the occupation sum over the fourth position is one, by [Sierant, Theorem 17](https://arxiv.org/pdf/2609.13106#page=29). Summing the identities for $x,y,i$ over $i\in W$ counts internal pairs twice and crossing pairs once. This proves the bound.

In particular $0<t\le1/3$. Restore the order of the marks as exclusion of $\ell$, inclusion of $x$, inclusion of $y$. Put $F_1=1$, $F_2=F_3=1/2$ and $L_i=1+F_i$. We claim

$$
 f_i\ge tF_i,\qquad l_i\ge tL_i,\qquad \delta\ge2t .
$$

The bound $2\beta+\operatorname{Tr}D_1\le5$ gives $f_1\ge t$. From $x,y,W$ omit each ordinary position in turn. The six-position inequality at $x$, summed over omissions, gives $3\beta+2\operatorname{Tr}D_3\le10$. Using $y$ instead gives the other inequality, so $f_2,f_3\ge t/2$.

Since $\operatorname{Tr}Z_{\{1\}}\le1$ by the five-position row, $l_1\ge t+f_2+f_3$. Repeating the six-position argument on $x,\ell,W$ at $x$ gives $3\operatorname{Tr}Z_{\{2\}}+2\operatorname{Tr}D_3\le10$, hence $l_2\ge f_1+(t+f_3)/3$. Similarly $l_3\ge f_1+(t+f_2)/3$. Finally $C=Z_\varnothing+\sum_i S_i-\sum_i U_i+B$ and $\operatorname{Tr}Z_\varnothing\le2$ imply

$$
 \delta\ge\sum_i l_i-\sum_i f_i-t\ge f_1+(2t+f_2+f_3)/3\ge2t.
$$

## A sharper bound on simultaneous excesses

Write $E=e/t$. The two-position operator bound gives $B\preceq(1-t)I$ and

$$
 E\ge E_0=\max\{4-11t,3-3t\}\ge2.
$$

For the first affine bound, the decreasing rearrangement of $(1-t,1-t,3t,0,\ldots)$ majorizes the spectrum of $B$. Thus $\operatorname{Tr}B^2\le2(1-t)^2+9t^2$.

We improve the earlier pair bound to $\delta_i+\delta_j\le\min(13e/4,1-2t)$. Only $e<4(1-2t)/13$ needs further attention. Let $\kappa_0$ be the least eigenvalue of the one-particle matrix $K$ in the two-position estimate. Then $\kappa_0\ge2t$ by its trace and contraction property. Moreover

$$
 e\ge t+t^2+\operatorname{Tr}K(I-K)\ge\kappa_0(1-2t).
$$

This implies $\kappa_0<4/13<1/3$. The deficits of the other four eigenvalues from one sum to $\kappa_0-2t$, so

$$
 \begin{aligned}
 \operatorname{Tr}K(I-K)
 &\ge\kappa_0(1-\kappa_0)+(\kappa_0-2t)(1-\kappa_0+2t)\\
 &\ge2(1-\kappa_0)(\kappa_0-t)\ge4(\kappa_0-t)/3.
 \end{aligned}
$$

Choose the corresponding eigenvector as the ordinary direction $z$. Then $m_0=\operatorname{Tr}B_{\bar z}=2+t-\kappa_0$. The bound obtained above for arbitrary $z$ gives $\delta_i+\delta_j\le e+3(2-m_0)\le13e/4$.

## Normalization by the triple weight

Relabel the marks so that $r_i=s_i/K_0=1/u_i$ are $a\ge b\ge c>0$. Carry $F_i,L_i,N_i$ and the matrices along, and let $j_0$ be the index of the low mark. Define

$$
 \begin{aligned}
 h_1&=a+b+c,\quad R=ab+ac+bc,\quad Q=abc=1/K_0,\quad S=\sum_i r_i^2,\\
 v_i&=Q/r_i=u_i/K_0,\qquad q_i=p_i'/t,\qquad d_*=E+1.
 \end{aligned}
$$

Here $q_i\ge0$, $q_i+q_j\le d_*$ for distinct indices since $d_0=e+t$. The square-difference calculation for $F$ was independent of the sign of $2-\beta$. With $U,U'$ as there it gives

$$
 F/t\le U'\min(13E/4,1/t-2)\le U\min(13E/4,1/t-2).
$$

Define the comparison

$$
 G_*=\operatorname{Tr}X_0^2-\operatorname{Tr}X^2+\tfrac34\operatorname{Tr}(Y_0-Y).
$$

The exact loss for one frame is $96g^2G_*+\mathcal D(N)$. We shall use $\theta=0$ or $\theta=1$, taking one only when $ab\ge1$, so that $s_3\le1$. Put $\alpha=1-\theta^2$. Define

$$
 \begin{aligned}
 W_0={}&\tfrac{11}2Q^2-\tfrac34-\tfrac32h_1-5R-10Q\\
 &+\sum_i F_i\left[r_i^2+4Qr_i+2Rr_i+
       \tfrac34r_i^2(1+2(h_1-r_i)+4v_i)\right]\\
 &+\sum_i L_i\left[4Qv_i+v_i^2+\tfrac34(v_i^2+2Qv_i)\right]
       +2\sum_{i<j}\max(L_i,L_j)v_i v_j,\\
 T_\alpha(E,q)={}&E+2\sum_i r_i(E-q_i)\\
 &+\alpha\left[\sum_i r_i^2(E+1-q_i)+2\sum_{i<j}r_i r_j(E-q_i-q_j)\right].
 \end{aligned}
$$

The needed lower bound is

$$
 \frac{G_*}{tK_0^2}\ge W_0+T_\alpha(E,q)-\alpha F/t
       -\theta(2ab+bc+4cQ).
$$

## Deriving the coefficients

For $\theta=0$ expand $(C+P)^2$ directly with $C\preceq2I$ and the two trace identities for $U_i^2,U_iU_j$. After division by $K_0^2$ the terms from $\delta,f_i$ give at least

$$
 2Q^2\delta+\sum_i(r_i^2+4Qr_i)f_i .
$$

The other terms here give the bracket of $tT_1$ minus $F$. When $\theta=1$ repeat the threshold proof without imposing $\beta\le2$. Write $A=s_1$, $D=s_2$, $B'=s_3\le1$. The upper bounds on the actual minus sorted positive-part trace at $0,2+B',2+D,2+A,2+A+D+B'$ are respectively

$$
 \begin{gathered}
 -\delta-Af_1-Df_2-B'f_3,\qquad B't-(A-B')f_1-(D-B')f_2,\\
 Dt-(A-D)f_1,\qquad Dt,\qquad 0 .
 \end{gathered}
$$

Here $\operatorname{Tr}Z_\varnothing\le2$ and the full-set coefficient in the threshold majorant is $B',D,D$. Integrate the linear interpolant, multiply by two and reverse the sign. The lower bound for the squared-trace loss before division is

$$
 (2+B')\delta-(2B'+2AD+DB')t+
 \sum_i(s_i^2+4s_i-2B')f_i .
$$

Thus the addition to the displayed $\delta,f_i$ terms after division is

$$
 cQ(\delta-2t-2\sum_i f_i)-(2ab+bc)t.
$$

Combine the coefficients before substituting any lower bounds. They are nonnegative since $4Qr_i-2cQ\ge0$. With $\delta\ge2t$ and $\sum_iF_i=2$ the resulting additional contribution is $-4cQt-(2ab+bc)t$. In particular the factor multiplying $cQt$ is four.

The square of $K_0B$ and its cross term with $P$ supply the first two terms of $tT_\alpha$. The cross terms of $K_0B$ with $C,V_1$ cost at most $(4Q+2R)t$. The remaining three contributions from the square of $X$ give at least

$$
 4Q\sum_i v_i l_i,\qquad 2R\sum_i r_i f_i,\qquad
 \sum_{i,j}v_i v_j\max(l_i,l_j)
$$

from $C,V_1$, then $V_1,P$, then $V_1^2$. Use $S_i\preceq I$ and $\operatorname{Tr}S_iS_j\le7-\max(l_i,l_j)$. In particular $\sum_i v_i=R$. Finally the linear trace gives exactly

$$
 \begin{aligned}
 \frac{\operatorname{Tr}(Y_0-Y)}{K_0^2}
 ={}&Q^2\delta+\sum_i(v_i^2+2Qv_i)l_i\\
 &+\sum_i r_i^2[1+2(h_1-r_i)+4v_i]f_i-t(1+2h_1+4R+8Q).
 \end{aligned}
$$

Multiply this by $3/4$, insert the deficit bounds and divide the total by $t$ to obtain the stated estimate.

## Two possible vertex values

The cost subtracted for $q_i$ is $C_i=r_i[2+\alpha(2h_1-r_i)]$, decreasing in index. Testing the vertices of the pair-sum polytope leaves only $q=(d_*,0,0)$ and $q=(d_*/2,d_*/2,d_*/2)$ for the minimum. Respectively their values are

$$
 \begin{aligned}
 T_V(E)&=E[1+2(b+c)+\alpha(b+c)^2]-2a+\alpha[b^2+c^2-2a(b+c)],\\
 T_H(E)&=E[1+h_1+\alpha S/2]-h_1+\alpha(S/2-2R).
 \end{aligned}
$$

## A separate estimate for a large first reciprocal

Suppose $a\ge2(b+c)$, take $\theta=0$ and let $D=a^2-2a(b+c)\ge0$. From $g_{12},g_{13}\le t_1$ and $2bc\,g_{23}\le b^2 t_2+c^2 t_3$ we have $F\le-Dt_1$. Here index one refers to the reordered marks. Now

$$
 d_1=\operatorname{Tr}U_1(I-U_1)=d_0-p_1'+t_1
 \ge\{f_1\}(1-\{f_1\}),
$$

where braces denote fractional part. Indeed the trace is an integer minus $f_1$ and pushing eigenvalues of the contraction to the endpoints minimizes this loss. In the coefficient estimate retain $D(f_1-tF_1)$ before dividing by $t$, possible because the coefficient of $f_1$ is at least $a^2$. As $x+\{x\}(1-\{x\})$ is nondecreasing,

$$
 d_1+f_1-tF_1\ge tF_1(1-tF_1)\ge(t/2)(1-t/2).
$$

Together with this reserved term, $T_1-F/t$ is therefore bounded below by

$$
 T_1(E,q)-D(E+1-q_1)+\tfrac D2(1-t/2).
$$

The revised cost $C_1-D=2a+4a(b+c)$ dominates $C_2+C_3=2(b+c)+2a(b+c)+(b+c)^2+2bc$ since $a\ge2(b+c)$. Hence without further constraints on $q$ the first unit vertex is worst. At it the subtraction vanishes. We have proved

$$
 G_* /(tK_0^2)\ge W_0+T_V(E_0)+\tfrac D2(1-t/2)
 \qquad(\alpha=1).
$$

The same cost comparison without the decrease shows that $T_V(E_0)$ is also the smaller original value here. This observation allows a weaker endpoint check in this region.

## A symmetric lower polynomial

In $W_0$ replace every $F_i$ by $1/2$ and every $L_i$ by $3/2$ to obtain the lower bound

$$
 \begin{aligned}
 W_f={}&\tfrac{11}2Q^2-\tfrac34-\tfrac32h_1-5R-\tfrac{49}4Q+
 \tfrac78 S+\tfrac74 h_1R\\
 &+\tfrac54 Qh_1+\tfrac{33}4QR+\tfrac{21}8 R^2 .
 \end{aligned}
$$

The expansion uses $\sum v_i=R$, $\sum_{i<j}v_iv_j=Qh_1$ and $\sum r_i^2(h_1-r_i)=h_1R-3Q$. In particular the cross term between $C$ and $V_1$ supplies $6QR$ after division by $tK_0^2$.

## The range with at least one ratio close to one

Assume $a\ge8/3$. If $b\ge2/3$ then $ab\ge1$. Take $\theta=1$, use $E\ge2$ and put $z=b+c$. It suffices to check the two expressions

$$
 W_f-2ab-bc-4cQ+\begin{cases}2+4z-2a,\\2+h_1.\end{cases}
$$

After substituting $a=8/3+A$, $b=2/3+B$, every power coefficient in $A,B,c$ is at least $21/8$ for each of the two polynomials, counting the 27 index triples of degrees zero through two in each variable.

If $b\le2/3$, then $a\ge2z$. Use the preceding separate estimate with $E_0\ge2$ and $t\le1/3$. A lower bound is

$$
 W_f+2(1+z)^2+b^2+c^2-2a(1+z)+\tfrac5{12}(a^2-2az).
$$

In powers of $A=a-8/3,b,c$, the only negative coefficients are those of $b,c$, both $-107/18$. The constant is $119/108$ and the pure $b^2,c^2$ coefficients are $653/24$. Thus the polynomial dominates $1-6(b+c)+27(b^2+c^2)\ge1/3$.

For a short reproducible coefficient calculation, in each variable use values $x,y,z'$ at $0,1,2$ and replace them by $(x,(4y-3x-z')/2,(x-2y+z')/2)$. This is exact quadratic interpolation. The coordinate degrees of all terms are at most two. The included **outer.py** implements these three successive transforms over the rationals and also checks the uncollected expression for $W_f$.

## The range with all ratios at least five

Suppose $a\le1/4$. Use $\theta=0$. We have

$$
 \min(13E/4,1/t-2)\le 1+13(E-2).
$$

For $t\le1/8$ use $E\ge21/8$ and the first bound. Otherwise $1/t-3\le8(1-3t)\le8(E-2)$. Both slopes of $T_V,T_H$ in $E$ are at least $1+2b+c\ge26bc$. For the last inequality the worst $c$ is either zero or $b$, and $1+3b-26b^2$ is positive at both endpoints of $[0,1/4]$. Consequently we can subtract $2bc[1+13(E-2)]$ for $F/t$ and set $E=2$ in the resulting affine lower bounds. It suffices to prove positivity of $W_f+T_V(2)-2bc$ and $W_f+T_H(2)-2bc$.

Use $h_1 R\ge9Q$ from the arithmetic and geometric mean inequality. For the first vertex the expression is at least

$$
 \tfrac54-\tfrac72 a+(\tfrac52-2a)(b+c)-5R-2bc .
$$

Since $R\le3a(b+c)/2$, the coefficient of $b+c$ after substitution is nonnegative and the rest is at least $5/4-7/8-1/8=1/4$.

For the all-half vertex use $S\ge R$, $h_1\le3/4$, $2bc\le1/8$ and

$$
 \tfrac74 h_1R-\tfrac{49}4Q\ge\tfrac7{18}h_1R,\qquad h_1\ge4R .
$$

The latter follows from $h_1^2\ge3R$ and $R\le3/16$. The lower bound is then

$$
 \tfrac34-\tfrac{37}8R+\left(\tfrac{21}8+\tfrac{14}9\right)R^2
 \ge\tfrac{61}{2048},
$$

by monotonicity to $3/16$. Both vertex estimates are strict.

## Returning to the amplitudes

For $R_*>1$ we have $a=1/(R_*-1)$, giving the two stated ranges. When $R_*=1$ the zero-factor comparison applies. For $\beta>2$ with all factors positive, the strict estimate excludes equality. Otherwise any equality forces $\delta=\mathcal D(N)=0$. The following argument finishes the classification.

## From one-frame equality to a matching

The following argument classifies optimal physical states, allowing repeated amplitudes. It applies whenever $G(U)\le\pi_0$ in each original dimension and equality forces both $\delta=0$ and $\mathcal D(N)=0$.

The two-sided trace comparison then gives both one-frame equalities. [Sierant's (B85)](https://arxiv.org/pdf/2609.13106#page=28) contains $d^{-1}\Delta_d(N^2)$ as a nonnegative summand of the defect. By [his Theorem 14](https://arxiv.org/pdf/2609.13106#page=23), vanishing makes $N^2$ diagonal in a stabilizer basis. A Clifford takes the commuting Pauli generators to single-bit diagonal generators by binary elimination. This also works for the conjugate marginal since complex conjugation preserves the Clifford group. After these local operations both marginals are computationally diagonal. All equalities persist by invariance of the Pauli sum.

In either register let $S$ be the eight coordinate points supporting its marginal. The sum $\sum_A b_A$ depends only on the subspace since it equals $q^{-1}\operatorname{Tr}(\Pi P_{\Lambda^4\operatorname{span}S})$, where the span is of the corresponding basis vectors. In coordinates this counts planes inside $S$. There are fourteen by $\delta=0$, hence $14\cdot4=56$ covered triples, all distinct. Every triple closes under taking its binary sum. After translation to include zero, $S$ is a three-dimensional linear space. Bit flips, swaps and controlled additions implement invertible affine maps and send it to the low three bits in the original register.

Remove the fixed zero bits. They have purity one and purity multiplies on products. Now the frames $U,V'$ are unitary of order eight. The equality $T_U=T_{V'}$ still holds for the compressed state because the fixed bits contribute the scalar one to the normalized fourth tensor sum. Cancel the invertible amplitude factors. With $\mathcal P=\sum_P P^{\otimes4}$ on the full tensor space we have

$$
 (U^\dagger)^{\otimes4}\mathcal P U^{\otimes4}
 =((V')^\dagger)^{\otimes4}\mathcal P (V')^{\otimes4}.
$$

Thus $W=V'U^\dagger$ preserves $\mathcal P$ under its fourth tensor power. Expand $WPW^\dagger=\sum_Q c_Q Q$ with real coefficients in the normalized trace inner product. Orthogonality gives $\sum c_Q^2=1$ and pairing the fourth tensor power with $\mathcal P$ gives $\sum c_Q^4=1$. A single coefficient is therefore nonzero and equals $\pm1$. Since this holds for every $P$, $W$ is Clifford. Apply $\overline W^\dagger$ on the second register. The coefficient matrix becomes $UMU^\dagger$, the positive square root of the first diagonal marginal. We now have a computational matching in some order.

At most three exceptional positions are affinely independent over $\mathbb F_2$. Extend their prescribed matching to an affine bijection by completing a basis of differences. Applying it in both registers sorts the state. Conversely local Clifford transformations preserve the Pauli sum, so their orbit is the entire equality set up to global phase. This classification concerns states and permits continuous freedom in degenerate Schmidt decompositions.

## Exact examples and reproduction

For relative amplitudes the normalized optimal purities are

$$
 \begin{array}{lll}
 (18,12,10,10,10,10,10,1)&R_*=6/5&56328957305/97960862169\\
 (72,64,8,8,8,8,8,1)&R_*=8&7358843871903745/8497005096998401 .
 \end{array}
$$

Run **python -B outer.py** for the 81 coefficients and the rational endpoint checks. Run **node 203-check.cjs** for the mark counts, 350 row checks, 5,814 threshold integrals and a regression on the narrower ranges $R_*\le5/4$ and $R_*\ge8$. The regression also includes 48 equal-frame and 24 rectangular cases. Its narrower scalar estimates are dispensable for the theorem here. The auxiliary checks **node 202-check.cjs** and **node 204-check.cjs** test the two-position identities. Run in the code directory. The finite samples do not establish the operator bounds on arbitrary frames.
