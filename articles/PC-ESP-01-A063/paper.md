# Weighted triangles of fourth exterior-power occupations

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A063

**Abstract.** We bound the squared Hilbert–Schmidt norm for a weighted triangle of fourth exterior-power occupations. One bound includes the full eight-column occupation and applies when the smallest weight is at most one. The other permits three different compensating coefficients. Rotating the five remaining vectors controls the excess cross terms for both inclusion and exclusion. The application to four exceptional amplitudes is developed in [companion note PC-ESP-01-A064](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A064/paper.md).

## Fourth exterior powers

On a qubit register of dimension $d=2^n\ge8$ take an orthonormal frame of eight vectors. Write $u_A$ for the unit wedge with increasing indices in a four-subset $A$ of $\{0,\ldots,7\}$. On the fourth exterior power put

$$
 \Pi=d^{-2}\sum_P P^{\otimes4},\qquad q=4/d,\qquad
 C_A=q^{-1}|\Pi u_A\rangle\langle\Pi u_A|,\quad b_A=\operatorname{Tr}C_A,\qquad
 C=\sum_A C_A.
$$

The sum takes one Hermitian Pauli per label. Fourth tensor powers remove multiplication phases, so $\Pi$ is an orthogonal projection. Matrices are compared on its range. The normalization comes from [Sierant's Proposition 2](https://arxiv.org/pdf/2609.13106#page=9), in the optimization of order-two nonlocal stabilizer entropy. In a computational eight-frame on the first three bits, write $b_A^0$ for the indicator that the binary sum of the four labels vanishes. This is the normalized weight by his equation (39). The fourteen such sets are the planes of $\mathbb F_2^3$.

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

## Checks

In the code directory run **node 197-check.cjs**. The integer test checks all 20 triples of potentially active planes, identifies the five vertices, evaluates 43,305 threshold instances and makes 628,680 large-weight comparisons. It tests the formulas on a finite grid. The rotation, the operator inequalities and the continuous estimates are proved above.
