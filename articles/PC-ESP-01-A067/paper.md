# One larger and two smaller Schmidt amplitudes at rank eight

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A067

**Abstract.** For the rank-eight amplitude list $(H,h,h,h,h,h,L_1,L_2)$ with $H\ge h\ge L_1\ge L_2>0$, the sorted matching maximizes order-two stabilizer purity even with arbitrary local rotations into larger registers. We classify equality and obtain a loss bound on both supports. We include the common-direction argument from [companion note PC-ESP-01-A066](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A066/paper.md). The pattern with two larger entries needs a different estimate at the triple and is considered in [companion note PC-ESP-01-A069](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A069/paper.md).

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

## One fixed vector and five free directions

In this lemma $h$ denotes a unit vector, and $q$ an eigenvalue deficit. Take $d=2^n\ge8$. Let $\Pi$ be the restriction to $\Lambda^4\mathbb C^d$ of $d^{-2}\sum_P P^{\otimes4}$, with one Hermitian representative per Pauli label. This is a projection since fourth powers remove the phases. Write $\mathcal L=\operatorname{ran}\Pi$ and $\kappa=4/d$. For any ordered orthonormal four-tuple $A$ write $u_A$ for its unit exterior product and $C_A=\kappa^{-1}|\Pi u_A\rangle\langle\Pi u_A|$.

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

For the first sign pattern we now prove that estimate. We have $\delta_2+\delta_3\le g_{12}+g_{13}\le\operatorname{Tr}D_1(I-B)$. Also $\delta_1\le\operatorname{Tr}D_1^2$ by this last bound, while the others are individually at most $t_1$. Hence any pair sums to at most $\operatorname{Tr}D_1\le1$.

We need only consider $e<1/6$. Write $q'=2-\lambda_1(B)-\lambda_2(B)$ for the deficit of the two largest eigenvalues. For $q'\ge1/10$ the spectrum would be weakly majorized by $(1,9/10,1/10,0,\ldots)$, giving $e\ge0.18$. Therefore $q'<1/10$ and the same argument with $(1,1-q',q',0,\ldots)$ gives $e\ge2q'-2(q')^2\ge9q'/5$.

Apply the one-fixed-vector lemma to the leading position and the five ordinary ones. Rotate the ordinary basis to obtain $z$ with $2-\operatorname{Tr}B_z\le3q'$. Each $Z_J$ is invariant because the ordinary vectors enter through all basis wedges of a fixed degree. Retain terms containing $z$ in $D_{i,z}$ and put $R_z=\sum_iD_{i,z}$. The six-set bound at $z$ gives $\operatorname{Tr}(D_{1,z}+B_z)\le2$. Sum the four triple rows through the leading point, $z$ and another ordinary position to get $\operatorname{Tr}(D_{2,z}+D_{3,z}+2B_z)\le4$. Thus $\operatorname{Tr}R_z\le9q'$.

Exclusion of $z$ gives $B+\sum D_i-I\preceq B_z+R_z$. Since $\delta_i$ is the positive part of the trace against $D_i$ on the left, we obtain

$$
 \delta_i+\delta_j\le\operatorname{Tr}(D_i+D_j)(B_z+R_z)
 \le d_0+9q'\le6e .
$$

We used $D_i+D_j\preceq I-B$ and $B_z\preceq B$.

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

For the spectrum of the theorem $\beta\le2$ on both sides. The geometric mean bound and then the arithmetic mean give, for normalized amplitudes,

$$
 \pi_0-\pi\ge36h^4 L_1^2L_2^2(\delta_{\rm left}+\delta_{\rm right}).
$$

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

## Examples and verification

The rows give relative amplitudes, smallest edge weight and optimal purity after normalization.

$$
 \begin{array}{lll}
 (20,8,8,8,8,8,5,2)&9/10&20210489335/44960303143\\
 (36,12,12,12,12,12,4,1)&4&6919701889537/17082424681921
 \end{array}
$$

Run **node 200-check.cjs** for the exterior-form identities and **node 201-check.cjs** for the mark counts, scaled Bernstein coefficients, 42,504 knot tests and 30,342 vertex checks. The latter also uses the included frame module for 48 equal-frame and 24 rectangular examples. These finite diagnostics complement the analytic estimates. The first program checks the weaker constant three used here by sampling the scalar bounds. All commands start in the code directory.
