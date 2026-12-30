# Rank-eight stabilizer entropy with four equal leading or trailing amplitudes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A064

**Abstract.** For Schmidt rank eight we prove optimality of the sorted computational matching and classify equality if the first four or the last four positive amplitudes coincide. No upper bound on ratios is imposed. Both registers may have arbitrary additional qubits. Four middle entries alone would give a different hypothesis. We include the complete triangle argument of [companion note PC-ESP-01-A063](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A063/paper.md) so that the analysis does not require a numerical certificate.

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

## The two triangle bounds

Choose three positions $T$, either all tested for inclusion or all for exclusion. In this argument relabel them $1,2,3$ to put the nonnegative edge weights in decreasing order. Write

$$
 \begin{aligned}
 B&=U_T,\quad E_i=U_{T\setminus\{i\}},\quad D_i=E_i-B,\\
 W&=\sum_i s_i E_i,\quad s_1\ge s_2\ge s_3\ge0,\qquad
 J(s)=3\sum_i s_i^2+2\sum_{i<j}s_i s_j .
 \end{aligned}
$$

For $s_3\le1$ we claim

$$
 \operatorname{Tr}(C+W)^2\le28+12\sum_i s_i+J(s).
$$

For $s_3\ge1$ put $K=\sqrt{s_1s_2s_3}$. If $z_i\ge0$ and $z_i z_j\ge1$ for $i\ne j$, then

$$
 \operatorname{Tr}W^2-J(s)
 \le K^2(1-\operatorname{Tr}B^2)+2K\sum_i z_i s_i(1-\operatorname{Tr}BE_i).
$$

## Small weights

Compare $C+W$ with the list consisting of $M=2+\sum_i s_i$ once and each $2+s_i$ twice. The operator is bounded above by $MI$ and its trace by the sum of the list. For a positive semidefinite matrix $L$ let $F_L(t)=\operatorname{Tr}(L-tI)_+$. This equals the maximum of $\operatorname{Tr}H(L-tI)$ over $0\preceq H\preceq I$. Convexity in $t$ and linear interpolation on the comparison side leave only $t=2+s_i$ to check between $0$ and $M$.

Write $Z_S$ for the part of $C$ selecting exactly $S$ among the three positions. Put $c=s_3$. Define

$$
 h_0=1-c,\quad h_1=h_2=1,\quad h_3=t-1-c,\qquad
 h(S)=h_0+\sum_{i\in S}(h_i-h_0).
$$

All slopes and the intercept are nonnegative. The single-position bounds give $\sum_S h(S)Z_S\preceq tI$ since $2h_0+\sum_i(h_i-h_0)=t$. Subtract $h(S)$ from $1+\sum_{i:T\setminus\{i\}\subseteq S}s_i$ and take the positive part. In order of increasing size the remainders are $c$, zero, $r_i=(2+s_i-t)_+$ for the edge missing $i$, and $M-t-c$. With $\beta=\sum r_i$, the difference $M-t-c-\beta$ equals $s_3,s_2,s_2$ at the thresholds in increasing order. Thus

$$
 C+W\preceq tI+c Z_\varnothing+\sum_i r_i E_i+(M-t-c-\beta)B.
$$

The first remainder has trace at most $c$ by reversing all three marks. The variational formula now gives $F_{C+W}(t)\le M-t+2\beta$, exactly the value for the list. Integration against $2\,dt$ over $t\ge0$ proves the first claim, including repeated thresholds.

## Rotation of the five unmarked vectors

For the second claim set

$$
 \begin{aligned}
 e&=1-\operatorname{Tr}B^2,&d_0&=\operatorname{Tr}B-\operatorname{Tr}B^2,\\
 p_i'&=\operatorname{Tr}BD_i,& g_{ij}&=\operatorname{Tr}D_iD_j,\qquad
 t_i=\operatorname{Tr}D_i(I-E_i).
 \end{aligned}
$$

These are nonnegative. The events defining $D_i,D_j,B$ all select the remaining position, so $D_i+D_j+B\preceq I$ for $i\ne j$. Taking traces against $B,D_i,D_j$ gives

$$
 d_0\le e,\qquad p_i'+p_j'\le d_0,\qquad g_{ij}\le\min(t_i,t_j).
$$

No commutation is assumed. For fixed $S$ the unmarked wedge has a fixed degree. A unitary change of the other five vectors acts by a unitary on its coefficients, preserving $Z_S$. For $B$ the five projected columns $q^{-1/2}\Pi u_A$ use one of those vectors in the inclusion convention, or omit one in the exclusion convention. The latter coefficient action in a signed cofactor basis is $(\det V)\overline V$ for $V\in U(5)$. In either convention a prescribed unit vector can be made the first coefficient column up to phase.

Take a top right singular vector of the matrix of these five projected columns. After the rotation the column selecting an additional position $*$ has squared norm $\lambda=\|B\|_{\rm op}$. Call its outer product $B_*$. Then $\operatorname{Tr}BB_*=\lambda^2$. Write $D_i^*$ for the part of $D_i$ selecting $*$. The triple consisting of this point and the edge gives $\operatorname{Tr}D_i^*\le1-\lambda$. The opposite single-position test at $*$ gives

$$
 \sum_i (D_i-D_i^*)+B-B_*\preceq I .
$$

Put $E=\sum_iD_i$, $R=\sum_iD_i^*$ and

$$
 \eta_i=\left(\sum_{j\ne i}g_{ij}-t_i\right)_+
       =\big(\operatorname{Tr}D_i(E+B-I)\big)_+.
$$

Each $\eta_i\le g_{ij}$ for $j\ne i$. Since $E+B-I\preceq R+B_*$ and the latter is positive semidefinite,

$$
 \begin{aligned}
 \eta_i+\eta_j&\le\operatorname{Tr}(D_i+D_j)(R+B_*)\\
 &\le\operatorname{Tr}(I-B)(R+B_*)\\
 &\le(3+\lambda)(1-\lambda)\le\tfrac72 e.
 \end{aligned}
$$

Indeed $e\ge1-\lambda$ by $\operatorname{Tr}B\le1$. For $\lambda\ge1/2$ the sum of squares of all other eigenvalues is at most $(1-\lambda)^2$, giving $e\ge2\lambda(1-\lambda)$ and $3+\lambda\le7\lambda$. This accounts for the rank-one term retained after rotation.

## The scalar bound for large weights

Take $r=(a,b,c)=s/K$. Now $a\ge b\ge c>0$ and $ab=1/s_3\le1$, so $b\le1$. Direct expansion gives

$$
 \operatorname{Tr}E_i^2\le3-d_0+p_i'-t_i,\qquad
 \operatorname{Tr}E_iE_j=1-e+p_i'+p_j'+g_{ij}\quad(i\ne j).
$$

On dividing the desired estimate by $K^2$ it suffices to prove

$$
 \begin{aligned}
 F&=2\sum_{i<j}r_i r_j g_{ij}-\sum_i r_i^2t_i\\
 &\le e+2\sum_i z_i r_i(e-p_i')+\sum_i r_i^2(d_0-p_i')
                  +2\sum_{i<j}r_ir_j(e-p_i'-p_j').
 \end{aligned}
$$

Use $2r_ir_j=r_i^2+r_j^2-(r_i-r_j)^2$. In the three terms with negative squares use the lower bounds $\eta_1,\eta_1,\eta_2$ for $g_{12},g_{13},g_{23}$. It follows that

$$
 F\le [2bc-(a-b-c)^2]\eta_1+(2bc-c^2)\eta_2+c^2\eta_3.
$$

If $e=0$ this suffices. Otherwise $2\eta/(7e)$ lies in the polytope of nonnegative triples with pair sums at most one. The vertices are zero, the three unit vectors and the all-half vector. Indeed a zero coordinate leaves a triangle, and with all coordinates positive all three pair constraints must bind at a vertex. The last two coefficients of $\eta$ sum to $2bc$, at least the first. Their maximum is $2bc-c^2\le b^2$. Consequently

$$
 \frac{2F}{7e}\le\max\{2bc-c^2,\,2bc-(a-b-c)^2/2\}
 \le\min\{2bc,\max(b^2,a(b+c)-a^2/2)\}.
$$

The last step uses $2bc\le b^2+c^2$. Normalize the proposed right side by $e$. It is affine in $(d_0/e,p'/e)$ on the pyramid with apex zero and base at $d_0/e=1$ given by the same polytope. It suffices to check its vertices.

- At $p'=0$ the bound is at least $1+6bc\ge7bc$.
- At a unit vector for $p'/e$, the remaining two weights dominate $b,c$ in order. The corresponding two $z$ values have product at least one. Thus we have at least $1+4\sqrt{bc}+(b+c)^2\ge7bc$.
- At the all-half vector the expression is $1+\sum_i z_i r_i+(a^2+b^2+c^2)/2$. Write $u=b+c$. The sum is at least $u+\min(a,u)$. If any $z$ is below one, say $x$, both others are at least $1/x$, so the sum is at least $ax+u/x$. For $a\le u$ this is at least $a+u$, and otherwise it is at least $2u$.

In the last case the expression dominates $1+2b+b^2\ge7b^2/2$. For the other branch, if $a\ge u$ it dominates $1+2u+3u^2/4\ge7u^2/4$ as $u\le2$. If $a\le u$, put $t=u/2\le1$. Subtracting $7(2au-a^2)/4$ leaves at least

$$
 1+a+2t+\tfrac94a^2+t^2-7at
 =\left(\tfrac32a-\tfrac{7t-1}3\right)^2+\tfrac89(1-t)(1+5t).
$$

This proves the large-weight estimate.

## The four-point calculation

Suppose the smallest four amplitudes have common value $h$, or that the largest four do. Use inclusion on $F=\{0,1,2,3\}$ in the first case, exclusion on $F=\{4,5,6,7\}$ in the second. Allow marks with ratio one. Put $u_i=a_i-1$ and $u_J=\prod_{i\in J}u_i$. The set $F$ is a plane. In the sorted arrangement the seven directions are complementary pairs of planes. Away from $\{F,F^c\}$, each plane selects two marks. On the seven-dimensional active space $C_0=2I$ and each singleton sum is $I$. Every edge gives a rank-three projection, equal for complementary edges. Two incident edges have overlap trace one. Every triple and the full mark set give the same rank-one projection contained in every edge projection. These statements follow by intersecting the planes with $F$, where the three partitions into two pairs occur twice each.

In particular, writing $\tau=\operatorname{Tr}U_F$ and $L_4=\prod_{i\in F}u_i(2+u_i)$,

$$
 \operatorname{Tr}(Y_0-Y)\ge\delta+L_4(1-\tau).
$$

To compare squared traces, set

$$
 A_1=\sum_{i\in F}u_i U_{\{i\}},\qquad
 P=\sum_{e\subset F,\,|e|=2}u_e U_e,\qquad
 V_3=\sum_{J\subseteq F,\,|J|\ge3}u_J U_J .
$$

Then $X=C+A_1+P+V_3$. Split the six edges into three complementary pairs, with total weights $s_1\ge s_2\ge s_3$. Thus $\operatorname{Tr}P_0^2=J(s)$. Independently choose an edge $e_i$ from each pair with probability $u_{e_i}/s_i$, choosing arbitrarily when the sum is zero. Then $W=\sum_i s_i U_{e_i}$ has mean $P$. Convexity of the squared Hilbert–Schmidt norm gives

$$
 \operatorname{Tr}(H+P)^2\le\mathbb E\operatorname{Tr}(H+W)^2
$$

for every fixed Hermitian $H$. All chosen edges meet pairwise. Four of the eight possible choices are stars and four are triangles.

For a star, write $W=\sum_A w_A C_A$ where $w_A$ adds the weights of edges selected by $A$. Only four-sets selecting the center are needed. On each unit eigenvector of $W$ their $C_A$ have expectations summing to at most one. Scalar Cauchy–Schwarz and then summation over eigenvectors give $\operatorname{Tr}W^2\le\sum_A w_A^2 b_A$. A single edge contributes with multiplicity at most three and two edges together with multiplicity at most one. Hence $\operatorname{Tr}W^2\le J(s)$.

If $s_3\le1$, use $H=C$. The triangle estimate applies directly. For a star use $C\preceq2I$, $\operatorname{Tr}C\le14$ and $\operatorname{Tr}W\le3\sum s_i$. In both cases

$$
 \operatorname{Tr}(C+P)^2\le28+12\sum s_i+J(s)=\operatorname{Tr}(C_0+P_0)^2.
$$

The terms involving singletons are bounded using their contraction property and the trace bound on the other factor. Triple and four-point terms paired with an edge or one another have overlap trace at most one, and with $C$ at most two. The sorted arrangement attains all these bounds, so $\operatorname{Tr}X^2\le\operatorname{Tr}X_0^2$.

## Charging each triangle once

Suppose $s_3\ge1$. Take $H=0$. For a triangle $T$ of positive probability $p=\prod_i p_i'$ with $p_i'=u_{e_i}/s_i$, each vertex occurs twice in the product of edge weights. Thus

$$
 p K^2=u_T^2,\qquad z_i=p_i'/\sqrt p,\qquad z_i z_j=1/p_k'\ge1
 \quad(\{i,j,k\}=\{1,2,3\}).
$$

Since $pK z_i s_i=u_T u_{e_i}$, the second triangle estimate gives

$$
 \begin{aligned}
 p\big(\operatorname{Tr}W^2-J(s)\big)
 &\le u_T^2(1-\operatorname{Tr}U_T^2)\\
 &\quad+2u_T\sum_{e\subset T,\,|e|=2}u_e(1-\operatorname{Tr}U_T U_e).
 \end{aligned}
$$

A zero-probability triangle has $u_T=0$. Summing bounds $\operatorname{Tr}P^2-J(s)$ since the stars have no positive excess. Each term on the right is an available loss in the square of $P+V_3$. Every triple square occurs once and every ordered choice of a triple and an edge inside it occurs once. All other terms involving $V_3$ have nonnegative loss by the trace and contraction bounds. This proves the squared-trace comparison for $P+V_3$. Finally $C+A_1$ is bounded above by $(2+\sum u_i)I$ with trace at most seven times this scalar. The sorted operator equals that scalar on the active space. Using also the trace comparison for $P+V_3$ proves the required inequality for $X$.

For normalized amplitudes the geometric mean estimate followed by the arithmetic mean gives

$$
 \pi_0-\pi\ge36 g^2\sum_{j=L,R}\big(\delta_j+L_4(1-\tau_j)\big).
$$

In particular both $\delta$ and the nonnegative defect must vanish on each side of any optimizer.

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

If all four exceptions are strict, $L_4>0$. Apply the loss bound again to the matching just obtained. Now $\tau=1$, so the exceptional locations form a plane, using the complement in the exclusion case. Every ordered bijection of two four-point planes is affine since the fourth image is determined by the first three. Extend it by mapping one point outside the plane to any point outside the target plane.

At most three exceptional positions are affinely independent over $\mathbb F_2$. Extend their prescribed matching to an affine bijection by completing a basis of differences. Applying it in both registers sorts the state. Conversely local Clifford transformations preserve the Pauli sum, so their orbit is the entire equality set up to global phase. This classification concerns states and permits continuous freedom in degenerate Schmidt decompositions.

## Exact examples and regression tests

Normalize each row by its Euclidean norm. The right column gives the maximum purity.

$$
 \begin{array}{ll}
 (19,16,12,8,2,2,2,2)&355721974945/500246412961\\
 (20,20,20,20,9,7,3,1)&3020532869/3978455625
 \end{array}
$$

In the code directory run **node 197-check.cjs**. The integer test checks all 20 triples of potentially active planes, identifies the five vertices, evaluates 43,305 threshold instances and makes 628,680 large-weight comparisons. It tests the formulas on a finite grid. The rotation, the operator inequalities and the continuous estimates are proved above.

Run **node 198-check.cjs** in the same directory. It checks 19,040 choices, equally split between stars and triangles, including the marginal probabilities and compensation identities. It also uses **186-frames.cjs** to compare 48 equal-frame and 24 rectangular examples for twelve spectra. The physical tests sample the formulas. They do not optimize over the unitary group.
